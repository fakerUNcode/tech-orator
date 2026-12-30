"""
Zero-dependency CLI auditor for reader-first technical documentation (v5),
annotated Python source code, and performance-first DESIGN.md HTML demos.
Subcommands:
  - audit-md  : Check first-occurrence abbreviation expansion, repetition & readability warnings,
                appendix glossary placement, portability, jargon, and doc-type tailored depth.
  - audit-code: Check Python syntax, module docstring, modular headers, and tri-partite comments.
  - audit-html: Check adaptive light/dark theme support, performance-first guardrails, DOM/handler integrity, and JS syntax.
"""

import argparse
import ast
import io
import json
import os
import py_compile
import re
import shutil
import subprocess
import sys
import tempfile
import tokenize
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote


HIGH_RISK_JARGON = [
    "单一模式阈值",
    "集合基数",
    "裂项相消",
    "指数移动平均",
    "双阈值迟滞",
    "不灵敏缓冲带",
    "预测模式",
    "在线更新",
    "二元判决",
    "离散查表索引",
    "量化残余偏差",
    "滞后错位",
    "桥接合并",
]

EXPLANATION_CUES = (
    "（",
    "(",
    "即",
    "就是",
    "是指",
    "指",
    "类似",
    "比如",
    "例如",
    "大白话",
    "用来",
    "意思",
    "：",
    ":",
)


GLOSSARY_HEADING_RE = re.compile(
    r"^##\s+(?:附录[：:]\s*)?(?:[一二三四五六七八九十\d]+[、.\s]+)?(?:集中专业|常用|常见|核心)?术语(?:与缩写)?(?:对照|速查|汇总|索引|表|$)"
)


def extract_glossary_terms(lines: list[str]) -> list[str]:
    """Extract abbreviations/terms from a Markdown glossary table (e.g., ## 附录：术语速查 or ## 术语对照)."""
    terms: list[str] = []
    in_glossary = False
    for line in lines:
        s = line.strip()
        if GLOSSARY_HEADING_RE.match(s):
            in_glossary = True
            continue
        if in_glossary and (s.startswith("---") or re.match(r"^##\s+", s)):
            break
        if in_glossary and s.startswith("|") and not re.match(r"^\|[\s:|-]+\|$", s):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if not cells or "缩写" in cells[0]:
                continue
            raw = re.sub(r"\*+", "", cells[0]).strip()
            for part in re.split(r"\s*/\s*", raw):
                part = part.strip()
                if part and len(part) >= 2:
                    terms.append(part)
    # Sort longest-first to avoid substring collisions (e.g., 5G NR before 5G)
    return sorted(set(terms), key=len, reverse=True)


def audit_markdown(
    md_path: Path,
    extra_terms: list[str],
    strict_jargon: bool,
    check_depth: bool = False,
    strict_portability: bool = False,
    doc_type: str = "auto",
    strict_readability: bool = False,
    strict_visuals: bool = False,
) -> tuple[dict, int]:
    """Audit a Markdown file for v5.2 first-occurrence expansion, readability, portability, visuals, and doc-type depth."""
    if not md_path.exists():
        raise FileNotFoundError(f"Markdown file not found: {md_path}")
    if doc_type not in {"auto", "tutorial", "report"}:
        raise ValueError(f"Unsupported doc_type: {doc_type}")

    raw_text = md_path.read_text(encoding="utf-8")
    lines = raw_text.splitlines()
    terms = sorted(set(extract_glossary_terms(lines) + extra_terms), key=len, reverse=True)

    code_fence: str | None = None
    in_math = False
    in_glossary = False
    glossary_line: int | None = None
    seen_terms: set[str] = set()
    expansion_counts: dict[str, int] = {}
    abbr_issues: list[dict] = []
    redundant_expansion_warnings: list[dict] = []
    readability_warnings: list[dict] = []
    jargon_warnings: list[dict] = []
    portability_warnings: list[dict] = []
    embedded_images_count = 0
    mermaid_blocks_count = 0
    missing_local_images: list[dict] = []
    invalid_local_svgs: list[dict] = []

    for idx, line in enumerate(lines, 1):
        s = line.strip()
        if code_fence is None:
            m_fence = re.match(r"^(`{3,}|~{3,})", s)
            if m_fence:
                code_fence = m_fence.group(1)
                if re.match(r"^(`{3,}|~{3,})\s*mermaid\b", s, re.IGNORECASE):
                    mermaid_blocks_count += 1
                continue
        else:
            fence_char = code_fence[0]
            if re.match(rf"^{re.escape(fence_char)}{{{len(code_fence)},}}\s*$", s):
                code_fence = None
            continue

        if s == "$$":
            in_math = not in_math
            continue
        if not in_math and s.startswith("$$") and "$$" not in s[2:]:
            in_math = True
            continue
        if in_math:
            if s.endswith("$$"):
                in_math = False
            continue

        # Visual grounding checks: track embedded images (outside inline code) and verify local assets / SVG viewBox.
        line_no_inline_code = re.sub(r"`[^`]+`", "", line)
        for img_match in re.finditer(
            r'!\[[^\]]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)', line_no_inline_code
        ):
            embedded_images_count += 1
            raw_target = img_match.group(1).strip()
            if re.match(r"^(?:https?://|data:)", raw_target, re.IGNORECASE):
                continue
            target_clean = unquote(raw_target.split("#", 1)[0].split("?", 1)[0])
            if not target_clean:
                continue
            img_path = (md_path.parent / target_clean).resolve()
            if not img_path.exists():
                missing_local_images.append(
                    {
                        "line": idx,
                        "path": raw_target,
                        "message": "Referenced local image file does not exist.",
                    }
                )
            elif img_path.suffix.lower() == ".svg":
                try:
                    svg_root = ET.fromstring(img_path.read_text(encoding="utf-8"))
                except Exception as exc:
                    invalid_local_svgs.append(
                        {
                            "line": idx,
                            "path": raw_target,
                            "message": f"Invalid SVG XML: {exc}",
                        }
                    )
                else:
                    tag_local = svg_root.tag.split("}", 1)[-1].lower()
                    if tag_local != "svg":
                        invalid_local_svgs.append(
                            {
                                "line": idx,
                                "path": raw_target,
                                "message": f"SVG root element must be <svg>, got <{tag_local}>.",
                            }
                        )
                    elif "viewBox" not in svg_root.attrib:
                        invalid_local_svgs.append(
                            {
                                "line": idx,
                                "path": raw_target,
                                "message": "Local SVG must declare a viewBox attribute for responsive rendering.",
                            }
                        )

        # Portability checks: discourage fragile container nesting and editor-proprietary Markdown extensions.
        if re.match(r"^(?:[ \t]*>[ \t]*)+[ \t]*\|?[\s:-]+\|[\s|:-]*$", line):
            portability_warnings.append(
                {
                    "line": idx,
                    "rule": "blockquote_nested_table",
                    "message": "Avoid nesting GFM tables inside blockquotes; close the blockquote and place the table at top level.",
                    "snippet": s[:140],
                }
            )
        if re.match(r"^(?:[ \t]*>[ \t]*)+\$\$", line):
            portability_warnings.append(
                {
                    "line": idx,
                    "rule": "blockquote_nested_display_math",
                    "message": "Avoid nesting display math $$ inside blockquotes; place $$ blocks at top level for cross-editor compatibility.",
                    "snippet": s[:140],
                }
            )
        if re.match(r"^\[TOC\]$", s, re.IGNORECASE):
            portability_warnings.append(
                {
                    "line": idx,
                    "rule": "typora_proprietary_toc",
                    "message": "Avoid Typora-specific [TOC] directive; use standard Markdown headings/links.",
                    "snippet": s[:140],
                }
            )
        stripped_code_math = re.sub(r"\$\$[^$]+\$\$|\$[^$]+\$|`[^`]+`", "", line)
        if re.search(r"(?<![=])==(?!=)[^=\n]+==(?!=)", stripped_code_math):
            portability_warnings.append(
                {
                    "line": idx,
                    "rule": "non_portable_highlight",
                    "message": "Avoid non-standard ==highlight== syntax; prefer standard **bold** or prose emphasis.",
                    "snippet": s[:140],
                }
            )
        if re.search(r"\\\(|\\\[", stripped_code_math):
            portability_warnings.append(
                {
                    "line": idx,
                    "rule": "non_portable_math_delimiter",
                    "message": "Prefer standard $...$ and standalone $$...$$ math delimiters over \\(...\\) or \\[...\\] for widest compatibility.",
                    "snippet": s[:140],
                }
            )
        if re.search(r"(?<![\^])\^[A-Za-z0-9+-]{1,10}\^(?![\^])|(?<![~])~[A-Za-z0-9+-]{1,10}~(?![~])", stripped_code_math):
            portability_warnings.append(
                {
                    "line": idx,
                    "rule": "typora_proprietary_script",
                    "message": "Avoid Typora-specific ^sup^ or ~sub~ syntax; use LaTeX $...$ math or standard HTML <sup>/<sub>.",
                    "snippet": s[:140],
                }
            )
        if GLOSSARY_HEADING_RE.match(s):
            in_glossary = True
            glossary_line = idx
            continue
        if in_glossary and (s.startswith("---") or re.match(r"^##\s+", s)):
            in_glossary = False
            if not re.match(r"^##\s+", s):
                continue
        if in_glossary:
            continue
        if (
            not s
            or s.startswith("#")
            or s.startswith("---")
            or s.startswith("<img")
            or s.startswith("|---")
            or re.match(r"^\|[\s:|-]+\|$", s)
            or s.startswith("| 缩写")
            or s.startswith("| 符号")
            or s.startswith("| 概念")
        ):
            continue

        cleaned = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", line)
        cleaned = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cleaned)
        cleaned = re.sub(r"\$[^$]+\$", "", cleaned)
        cleaned = re.sub(r"`[^`]+`", "", cleaned)

        # Readability checks on normal prose lines (skip table rows).
        if not s.startswith("|"):
            if re.search(r"[（(][^（）()\n]*[（(][^（）()\n]+[）)][^（）()\n]*[）)]", cleaned):
                readability_warnings.append(
                    {
                        "line": idx,
                        "rule": "nested_parentheses",
                        "message": "Avoid nested parentheses; split secondary explanations into a separate sentence or bullet.",
                        "snippet": s[:140],
                    }
                )
            for seg in re.split(r"[。！？!?；;]", cleaned):
                compact_len = len(re.sub(r"\s+", "", seg))
                if compact_len > 160:
                    readability_warnings.append(
                        {
                            "line": idx,
                            "rule": "long_sentence",
                            "length": compact_len,
                            "message": "Sentence exceeds 160 non-whitespace characters; break into shorter single-idea sentences.",
                            "snippet": seg.strip()[:140],
                        }
                    )

        # First-occurrence-only abbreviation expansion + anti-repetition tracking across the entire document.
        matched_spans: list[tuple[int, int]] = []
        for t in terms:
            pat = r"(?<![A-Za-z0-9-])" + re.escape(t) + r"(?![A-Za-z0-9-])"
            for m in re.finditer(pat, cleaned):
                if any(a <= m.start() and m.end() <= b for a, b in matched_spans):
                    continue
                matched_spans.append((m.start(), m.end()))
                before = cleaned[: m.start()]
                after = cleaned[m.end() :]
                is_suffix_expanded = bool(re.match(r"^(\*\*)?\s*[（(][^）)\n]{2,}[）)]", after))
                is_prefix_expanded = bool(
                    re.search(r"[\u4e00-\u9fff]{2,}\s*(\*\*)?\s*[（(]\s*(\*\*)?$", before)
                    and re.match(r"^(\*\*)?\s*[）)]", after)
                )
                if is_suffix_expanded or is_prefix_expanded:
                    expansion_counts[t] = expansion_counts.get(t, 0) + 1
                    if expansion_counts[t] >= 3:
                        redundant_expansion_warnings.append(
                            {
                                "line": idx,
                                "term": t,
                                "count": expansion_counts[t],
                                "message": "Abbreviation expanded 3+ times; expand on first occurrence only to avoid mechanical repetition.",
                            }
                        )
                    seen_terms.add(t)
                elif t not in seen_terms:
                    if t == "AI" and re.search(r"Real-Time AI|NextG", cleaned):
                        continue
                    abbr_issues.append(
                        {
                            "line": idx,
                            "term": t,
                            "snippet": line.strip()[:140],
                        }
                    )
                    seen_terms.add(t)

        if re.match(r"^\*\*.*\*\*$", s):
            continue

        for jargon in HIGH_RISK_JARGON:
            pos = cleaned.find(jargon)
            if pos == -1:
                continue
            before_win = cleaned[max(0, pos - 35) : pos]
            after_win = cleaned[pos + len(jargon) : pos + len(jargon) + 45]
            if not (
                any(cue in after_win for cue in EXPLANATION_CUES)
                or any(cue in before_win for cue in ("即", "（", "(", "称为", "叫做"))
            ):
                jargon_warnings.append(
                    {
                        "line": idx,
                        "jargon": jargon,
                        "snippet": line.strip()[:140],
                    }
                )

    if glossary_line is None:
        glossary_position = "none"
    elif glossary_line <= max(40, int(len(lines) * 0.35)):
        glossary_position = "top"
    else:
        glossary_position = "appendix"

    has_display_math = "$$" in raw_text
    signals = {
        "has_problem_hook_or_theme": bool(
            re.search(
                r"我们在解决什么|全局主线|课题总目标|用什么方法|核心问题|本阶段定位|为什么|痛点|背景|结论摘要|执行摘要",
                raw_text,
            )
        ),
        "has_intuition_or_diagram": bool(
            re.search(r"直觉|类比|打个比方|好比|就像|流程图|示意图|```mermaid|→|-->", raw_text)
        ),
        "has_principle_or_method": bool(
            re.search(
                r"四问讲透|零基础拆解|算法思想|科学原理|方法|物理含义|核心机制|核心思路|设计思想",
                raw_text,
            )
        ),
        "has_counterfactual_why": bool(
            re.search(r"为什么|如果不|如果直接|反面|设想|倘若|会怎样|否则|代价|导致", raw_text)
        ),
        "has_concrete_numeric_walkthrough": (not has_display_math) or bool(
            re.search(r"数值速览|手算|代入|假设.*=|举个例子|例如.*=|场景\s*[AB12]", raw_text)
        ),
        "has_boundary_and_attribution": bool(
            re.search(
                r"科学因果|因果解释|反推机理|适用边界|代价|负结果|诚实边界|证据边界|局限|边界",
                raw_text,
            )
        ),
        "has_concise_code_index": bool(
            re.search(r"源码导航|关联源码|代码定位|逐行.*注释|对应源码文件", raw_text)
        ),
    }

    concept_routing_signals = {
        "has_inline_citations_or_refs": bool(
            re.search(
                r"出处|论文|et al\.|等人|SIGIR|ICLR|EMNLP|ACL|IEEE|源码见|见\s*`[^`]+\.py`|\]\([^)]*\.py\)",
                raw_text,
            )
        ),
        "has_optional_side_term_markers": bool(
            re.search(r"可按需查阅|可查阅了解|不影响主线|不影响理解主线|可先跳过|选读", raw_text)
        ),
        "has_painless_forward_transitions": bool(
            re.search(
                r"现在不用背|先留个?印象|不用记公式|后面.*会展开|详见\s*\[?Chapter|见\s*\[?Chapter|第\s*\d+\s*章会",
                raw_text,
            )
        ),
    }

    if doc_type == "tutorial":
        depth_checks = {
            "has_problem_hook_or_theme": signals["has_problem_hook_or_theme"],
            "has_intuition_or_diagram": signals["has_intuition_or_diagram"],
            "has_counterfactual_why": signals["has_counterfactual_why"],
            "has_concrete_numeric_walkthrough": signals["has_concrete_numeric_walkthrough"],
        }
    elif doc_type == "report":
        depth_checks = {
            "has_problem_hook_or_theme": signals["has_problem_hook_or_theme"],
            "has_principle_or_method": signals["has_principle_or_method"],
            "has_counterfactual_why": signals["has_counterfactual_why"],
            "has_boundary_and_attribution": signals["has_boundary_and_attribution"],
            "has_concise_code_index": signals["has_concise_code_index"],
        }
    else:
        depth_checks = {
            "has_problem_hook_or_theme": signals["has_problem_hook_or_theme"],
            "has_principle_or_method": signals["has_principle_or_method"],
            "has_counterfactual_why": signals["has_counterfactual_why"],
            "has_concrete_numeric_walkthrough": signals["has_concrete_numeric_walkthrough"],
            "has_boundary_or_intuition": (
                signals["has_boundary_and_attribution"] or signals["has_intuition_or_diagram"]
            ),
        }

    all_local_images_valid = len(missing_local_images) == 0 and len(invalid_local_svgs) == 0
    visual_checks = {
        "embedded_images_count": embedded_images_count,
        "mermaid_blocks_count": mermaid_blocks_count,
        "missing_local_images": missing_local_images,
        "invalid_local_svgs": invalid_local_svgs,
        "all_local_images_valid": all_local_images_valid,
    }

    passed = (
        len(abbr_issues) == 0
        and all_local_images_valid
        and (not strict_visuals or embedded_images_count >= 1)
        and (not strict_jargon or len(jargon_warnings) == 0)
        and (not strict_portability or len(portability_warnings) == 0)
        and (not strict_readability or len(readability_warnings) == 0)
        and (not check_depth or all(depth_checks.values()))
    )
    report = {
        "file": str(md_path),
        "doc_type": doc_type,
        "glossary_position": glossary_position,
        "terms_checked": terms,
        "abbreviation_issues_count": len(abbr_issues),
        "abbreviation_issues": abbr_issues,
        "redundant_expansion_warnings_count": len(redundant_expansion_warnings),
        "redundant_expansion_warnings": redundant_expansion_warnings,
        "readability_warnings_count": len(readability_warnings),
        "readability_warnings": readability_warnings,
        "jargon_warnings_count": len(jargon_warnings),
        "jargon_warnings": jargon_warnings,
        "portability_warnings_count": len(portability_warnings),
        "portability_warnings": portability_warnings,
        "visual_checks": visual_checks,
        "depth_check_enabled": check_depth,
        "depth_checks": depth_checks,
        "concept_routing_signals": concept_routing_signals,
        "passed": passed,
    }
    return report, (0 if passed else 1)


def audit_code(py_path: Path, min_comment_ratio: float = 0.15) -> tuple[dict, int]:
    """Audit a Python file for syntax validity, modular headers, and tri-partite comments."""
    if not py_path.exists():
        raise FileNotFoundError(f"Python file not found: {py_path}")

    source = py_path.read_text(encoding="utf-8")
    syntax_ok = True
    syntax_err = ""
    try:
        tree = ast.parse(source, filename=str(py_path))
        py_compile.compile(str(py_path), doraise=True)
    except Exception as exc:
        syntax_ok = False
        syntax_err = str(exc)
        tree = None

    has_module_docstring = bool(tree is not None and ast.get_docstring(tree))
    lines = source.splitlines()
    non_empty = [ln for ln in lines if ln.strip()]

    # Extract actual comment tokens so string literals/docstrings cannot spoof comment checks.
    comment_tokens: list[str] = []
    if syntax_ok:
        try:
            for tok in tokenize.generate_tokens(io.StringIO(source).readline):
                if tok.type == tokenize.COMMENT:
                    comment_tokens.append(tok.string)
        except tokenize.TokenError:
            comment_tokens = [ln.strip() for ln in non_empty if ln.strip().startswith("#")]
    else:
        comment_tokens = [ln.strip() for ln in non_empty if ln.strip().startswith("#")]

    comments_text = "\n".join(comment_tokens)
    comment_lines = [ln for ln in non_empty if ln.strip().startswith("#")]
    comment_ratio = len(comment_lines) / max(1, len(non_empty))

    has_modular_headers = bool(
        re.search(r"#\s*={10,}|#\s*-{10,}|模块[一二三四五六七八九十0-9]", comments_text)
    )
    has_tripartite_markers = all(
        tag in comments_text for tag in ("【语法】", "【释义】", "【原理】")
    )

    checks = {
        "syntax_ok": syntax_ok,
        "has_module_docstring": has_module_docstring,
        "has_modular_headers": has_modular_headers,
        "has_tripartite_markers": has_tripartite_markers,
        "meets_comment_ratio": comment_ratio >= min_comment_ratio,
    }
    passed = all(checks.values())
    report = {
        "file": str(py_path),
        "syntax_error": syntax_err,
        "non_empty_lines": len(non_empty),
        "comment_lines": len(comment_lines),
        "comment_ratio": round(comment_ratio, 4),
        "min_comment_ratio": min_comment_ratio,
        "checks": checks,
        "passed": passed,
    }
    return report, (0 if passed else 1)


def audit_html(html_path: Path) -> tuple[dict, int]:
    """Audit an interactive HTML demo for adaptive theming, DOM/handler integrity, and JS syntax."""
    if not html_path.exists():
        raise FileNotFoundError(f"HTML file not found: {html_path}")

    html = html_path.read_text(encoding="utf-8")
    scripts = re.findall(r"<script(?:\s+[^>]*)?>(.*?)</script>", html, flags=re.S)
    inline_js = "\n".join(s for s in scripts if s.strip())

    node_status = "skipped (node not found)"
    node_error = ""
    node_bin = shutil.which("node")
    if node_bin and inline_js.strip():
        fd, tmp_js = tempfile.mkstemp(suffix=".js")
        os.close(fd)
        try:
            Path(tmp_js).write_text(inline_js, encoding="utf-8")
            proc = subprocess.run([node_bin, "--check", tmp_js], capture_output=True, text=True)
            if proc.returncode == 0:
                node_status = "passed"
            else:
                node_status = "failed"
                node_error = proc.stderr.strip()
        finally:
            if os.path.exists(tmp_js):
                os.remove(tmp_js)

    ids_in_html = set(re.findall(r"""id\s*=\s*['"]([^'"]+)['"]""", html))
    ids_in_js = set(re.findall(r"""getElementById\(\s*['"]([A-Za-z0-9_-]+)['"]\s*\)""", inline_js))
    missing_ids = sorted(ids_in_js - ids_in_html)

    handlers_in_html = set(
        re.findall(r"""on(?:click|input|change|submit)\s*=\s*['"]([A-Za-z0-9_]+)\(""", html)
    )
    funcs_in_js = set(re.findall(r"(?:async\s+)?function\s+([A-Za-z0-9_]+)\s*\(", inline_js))
    funcs_in_js |= set(
        re.findall(
            r"(?:const|let|var)\s+([A-Za-z0-9_]+)\s*=\s*(?:async\s*)?(?:\([^)]*\)|[A-Za-z0-9_]+)\s*=>",
            inline_js,
        )
    )
    funcs_in_js |= set(re.findall(r"window\.([A-Za-z0-9_]+)\s*=", inline_js))
    missing_handlers = sorted(handlers_in_html - funcs_in_js)

    theme_checks = {
        "has_color_scheme_meta": bool(re.search(r"""name\s*=\s*['"]color-scheme['"]""", html)),
        "has_prefers_dark_media": "@media (prefers-color-scheme: dark)" in html,
        "has_data_theme_dark": bool(re.search(r"""data-theme\s*=\s*['"]dark['"]""", html)),
        "has_match_media_listener": "matchMedia" in inline_js,
    }

    styles_text = "\n".join(re.findall(r"<style(?:\s+[^>]*)?>(.*?)</style>", html, flags=re.S))
    keyframes_blocks = re.findall(r"@keyframes\s+[^{]+\{(.*?)\}\s*\}", styles_text, flags=re.S)
    keyframes_text = "\n".join(keyframes_blocks)
    layout_anim_match = bool(
        re.search(
            r"(?:^|[;{\s])(?:width|height|top|left|right|bottom|margin(?:-\w+)?|padding(?:-\w+)?|box-shadow)\s*:",
            keyframes_text,
            flags=re.I,
        )
    )
    backdrop_blur_count = len(re.findall(r"backdrop-filter\s*:", styles_text, flags=re.I))

    performance_checks = {
        "has_reduced_motion": "prefers-reduced-motion" in html,
        "no_layout_thrashing_keyframes": not layout_anim_match,
        "bounded_backdrop_blur": backdrop_blur_count <= 12,
        "no_external_blocking_cdn": not bool(
            re.search(
                r"""<(?:script[^>]+src|link[^>]+rel\s*=\s*['"]stylesheet['"][^>]+href)\s*=\s*['"]https?://""",
                html,
                flags=re.I,
            )
        ),
    }

    quality_checks = {
        "no_tailwind_cdn": "cdn.tailwindcss.com" not in html,
        "has_tabular_nums": "tabular-nums" in html,
        "svg_has_viewbox": ("<svg" not in html) or ("viewBox=" in html),
        "no_hardcoded_dark_hex_in_js": not bool(
            re.search(r"#(?:0b1120|131c31|1e293b|e2e8f0|94a3b8)\b", inline_js, re.I)
        ),
    }

    passed = (
        node_status != "failed"
        and len(missing_ids) == 0
        and len(missing_handlers) == 0
        and all(theme_checks.values())
        and all(performance_checks.values())
        and all(quality_checks.values())
    )
    report = {
        "file": str(html_path),
        "node_check": node_status,
        "node_error": node_error,
        "missing_ids": missing_ids,
        "missing_handlers": missing_handlers,
        "theme_checks": theme_checks,
        "performance_checks": performance_checks,
        "backdrop_blur_count": backdrop_blur_count,
        "quality_checks": quality_checks,
        "passed": passed,
    }
    return report, (0 if passed else 1)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audit beginner-friendly Markdown docs, annotated Python code, and adaptive HTML demos."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_md = sub.add_parser("audit-md", help="Audit a Markdown document")
    p_md.add_argument("file", help="Path to Markdown file")
    p_md.add_argument("--terms", help="Optional JSON file with extra abbreviation list")
    p_md.add_argument("--strict-jargon", action="store_true", help="Fail if jargon warnings exist")
    p_md.add_argument(
        "--strict-portability",
        action="store_true",
        help="Fail if blockquote-nested tables/display-math or editor-proprietary Markdown syntax exists",
    )
    p_md.add_argument(
        "--strict-readability",
        action="store_true",
        help="Fail if nested parentheses or sentences exceeding 160 non-whitespace characters exist",
    )
    p_md.add_argument(
        "--strict-visuals",
        action="store_true",
        help="Fail if the document has zero embedded image references (visual grounding check)",
    )
    p_md.add_argument(
        "--doc-type",
        choices=["auto", "tutorial", "report"],
        default="auto",
        help="Select depth checklist tailored to beginner tutorials vs. experiment/academic reports",
    )
    p_md.add_argument(
        "--check-depth",
        action="store_true",
        help="Verify doc-type-specific structure (hook/summary, intuition/method, counterfactual why, walkthrough/attribution)",
    )
    p_md.add_argument("--output", required=True, help="Output JSON report path")

    p_code = sub.add_parser("audit-code", help="Audit an annotated Python source file")
    p_code.add_argument("file", help="Path to Python source file")
    p_code.add_argument("--min-comment-ratio", type=float, default=0.15, help="Minimum comment line ratio")
    p_code.add_argument("--output", required=True, help="Output JSON report path")

    p_html = sub.add_parser("audit-html", help="Audit an interactive HTML demo")
    p_html.add_argument("file", help="Path to HTML file")
    p_html.add_argument("--output", required=True, help="Output JSON report path")

    args = parser.parse_args()
    try:
        if args.command == "audit-md":
            extra: list[str] = []
            if args.terms:
                data = json.loads(Path(args.terms).read_text(encoding="utf-8"))
                if not isinstance(data, list):
                    raise ValueError("--terms JSON must be a list of strings")
                extra = [str(x) for x in data]
            report, code = audit_markdown(
                Path(args.file),
                extra,
                args.strict_jargon,
                check_depth=args.check_depth,
                strict_portability=args.strict_portability,
                doc_type=args.doc_type,
                strict_readability=args.strict_readability,
                strict_visuals=args.strict_visuals,
            )
        elif args.command == "audit-code":
            report, code = audit_code(Path(args.file), min_comment_ratio=args.min_comment_ratio)
        else:
            report, code = audit_html(Path(args.file))

        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        print(
            f"Audit finished (passed={report['passed']}). Report written to: {out_path}"
        )
        return code
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
