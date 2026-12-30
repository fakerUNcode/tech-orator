"""Regression tests for doc_audit.py and install_git_guardrails.py."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import doc_audit  # noqa: E402
import install_git_guardrails  # noqa: E402


class TestAuditMarkdown(unittest.TestCase):
    def _write_tmp(self, content: str, suffix: str = ".md") -> Path:
        tmp = tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=suffix, delete=False)
        tmp.write(content)
        tmp.close()
        self.addCleanup(lambda p=Path(tmp.name): p.unlink(missing_ok=True))
        return Path(tmp.name)

    def test_four_backtick_fence_skips_inner_triple_fence(self) -> None:
        md = (
            "## 术语对照\n"
            "| 缩写 | 英文全称 | 中文译名 |\n"
            "| :--- | :--- | :--- |\n"
            "| CSI | Channel State Information | 信道状态信息 |\n"
            "---\n\n"
            "````markdown\n"
            "```text\n"
            "CSI without expansion inside nested fence\n"
            "```\n"
            "````\n"
        )
        report, code = doc_audit.audit_markdown(self._write_tmp(md), [], strict_jargon=False)
        self.assertEqual(code, 0)
        self.assertEqual(report["abbreviation_issues_count"], 0)

    def test_wrapped_paragraph_does_not_reflag_expanded_term(self) -> None:
        md = (
            "## 术语对照\n"
            "| 缩写 | 英文全称 | 中文译名 |\n"
            "| :--- | :--- | :--- |\n"
            "| CSI | Channel State Information | 信道状态信息 |\n"
            "---\n\n"
            "这里首次介绍 CSI（Channel State Information，信道状态信息），\n"
            "并在同一自然段的第二行继续讨论 CSI 的物理意义。\n"
        )
        report, code = doc_audit.audit_markdown(self._write_tmp(md), [], strict_jargon=False)
        self.assertEqual(code, 0)
        self.assertEqual(report["abbreviation_issues_count"], 0)

    def test_strict_portability_catches_nested_table_and_toc(self) -> None:
        md = (
            "[TOC]\n\n"
            "> | col |\n"
            "> | --- |\n"
            "> | val |\n"
        )
        report, code = doc_audit.audit_markdown(
            self._write_tmp(md), [], strict_jargon=False, strict_portability=True
        )
        self.assertEqual(code, 1)
        rules = {w["rule"] for w in report["portability_warnings"]}
        self.assertIn("typora_proprietary_toc", rules)
        self.assertIn("blockquote_nested_table", rules)

    def test_first_occurrence_expansion_allows_subsequent_bare_terms(self) -> None:
        md = (
            "# 示例\n\n"
            "第一段介绍 CSI（信道状态信息），再介绍信道质量指标。\n\n"
            "第二段直接写 CSI。\n\n"
            "- 列表项直接写 CSI 与 BSR。\n\n"
            "| 列 | 说明 |\n"
            "| --- | --- |\n"
            "| 1 | 表格行里直接写 CSI 和 缓存状态报告（BSR） |\n\n"
            "## 附录：术语速查\n"
            "| 缩写 | 英文全称 | 中文译名 |\n"
            "| --- | --- | --- |\n"
            "| CSI | Channel State Information | 信道状态信息 |\n"
            "| BSR | Buffer Status Report | 缓存状态报告 |\n"
        )
        # Note: BSR appears unexpanded in the list item BEFORE its prefix expansion in the table row.
        report, code = doc_audit.audit_markdown(self._write_tmp(md), [], strict_jargon=False)
        self.assertEqual(code, 1)
        self.assertEqual(report["abbreviation_issues_count"], 1)
        self.assertEqual(report["abbreviation_issues"][0]["term"], "BSR")

        md_ok = md.replace(
            "- 列表项直接写 CSI 与 BSR。\n\n",
            "- 列表项直接写 CSI 与 缓存状态报告（BSR）。\n\n",
        ).replace("缓存状态报告（BSR） |", "BSR |")
        report_ok, code_ok = doc_audit.audit_markdown(self._write_tmp(md_ok), [], strict_jargon=False)
        self.assertEqual(code_ok, 0)
        self.assertEqual(report_ok["abbreviation_issues_count"], 0)
        self.assertEqual(report_ok["redundant_expansion_warnings_count"], 0)

    def test_unexpanded_first_occurrence_reported_only_once(self) -> None:
        md = (
            "# 示例\n\n"
            "第一行直接出现 CSI。\n\n"
            "第二行再次出现 CSI。\n\n"
            "第三行还是 CSI。\n\n"
            "## 附录：术语速查\n"
            "| 缩写 | 英文全称 | 中文译名 |\n"
            "| --- | --- | --- |\n"
            "| CSI | Channel State Information | 信道状态信息 |\n"
        )
        report, code = doc_audit.audit_markdown(self._write_tmp(md), [], strict_jargon=False)
        self.assertEqual(code, 1)
        self.assertEqual(report["abbreviation_issues_count"], 1)
        self.assertEqual(report["abbreviation_issues"][0]["term"], "CSI")
        self.assertEqual(report["abbreviation_issues"][0]["line"], 3)

    def test_glossary_position_appendix_vs_top(self) -> None:
        filler = "\n".join(f"第 {i} 行说明性文字。" for i in range(45))
        md_appendix = (
            "# 长教程\n\n"
            "首次介绍 CSI（信道状态信息）。\n\n"
            f"{filler}\n\n"
            "## 附录：术语速查\n"
            "| 缩写 | 英文全称 | 中文译名 |\n"
            "| --- | --- | --- |\n"
            "| CSI | Channel State Information | 信道状态信息 |\n"
        )
        report_app, code_app = doc_audit.audit_markdown(self._write_tmp(md_appendix), [], strict_jargon=False)
        self.assertEqual(code_app, 0)
        self.assertEqual(report_app["glossary_position"], "appendix")
        self.assertIn("CSI", report_app["terms_checked"])

        md_top = (
            "## 术语对照\n"
            "| 缩写 | 英文全称 | 中文译名 |\n"
            "| --- | --- | --- |\n"
            "| CSI | Channel State Information | 信道状态信息 |\n"
            "---\n\n"
            "首次介绍 CSI（信道状态信息）。\n"
        )
        report_top, code_top = doc_audit.audit_markdown(self._write_tmp(md_top), [], strict_jargon=False)
        self.assertEqual(code_top, 0)
        self.assertEqual(report_top["glossary_position"], "top")

    def test_non_glossary_heading_mentioning_term_not_treated_as_glossary(self) -> None:
        md = (
            "## 核心设计哲学（v5：首出展开 + 术语后置）\n\n"
            "这里提到未展开的 CSI。\n"
        )
        report, code = doc_audit.audit_markdown(self._write_tmp(md), ["CSI"], strict_jargon=False)
        self.assertEqual(code, 1)
        self.assertEqual(report["glossary_position"], "none")
        self.assertEqual(report["abbreviation_issues_count"], 1)

    def test_redundant_expansion_warning_on_three_or_more(self) -> None:
        md = (
            "# 复读测试\n\n"
            "第一次写 CSI（信道状态信息）。\n\n"
            "第二次又写 CSI（信道状态信息）。\n\n"
            "第三次还写 CSI（信道状态信息）。\n\n"
            "## 附录：术语速查\n"
            "| 缩写 | 英文全称 | 中文译名 |\n"
            "| --- | --- | --- |\n"
            "| CSI | Channel State Information | 信道状态信息 |\n"
        )
        report, code = doc_audit.audit_markdown(self._write_tmp(md), [], strict_jargon=False)
        self.assertEqual(code, 0)
        self.assertEqual(report["redundant_expansion_warnings_count"], 1)
        self.assertEqual(report["redundant_expansion_warnings"][0]["term"], "CSI")
        self.assertEqual(report["redundant_expansion_warnings"][0]["count"], 3)

    def test_readability_checks_nested_parens_and_long_sentence(self) -> None:
        long_seg = "这是一句用来测试超长句拦截逻辑的说明文字" * 9
        md = (
            "# 可读性测试\n\n"
            "这里有个主语（解释 A（解释 B））。\n\n"
            f"{long_seg}。\n\n"
            "这里有正常链接 [说明（备注）](https://example.com) 和 `foo((bar))`。\n\n"
            "| 列 |\n"
            "| --- |\n"
            "| 表格里允许（解释 A（解释 B）） |\n"
        )
        report_warn, code_warn = doc_audit.audit_markdown(
            self._write_tmp(md), [], strict_jargon=False, strict_readability=False
        )
        self.assertEqual(code_warn, 0)
        rules = [w["rule"] for w in report_warn["readability_warnings"]]
        self.assertEqual(rules.count("nested_parentheses"), 1)
        self.assertEqual(rules.count("long_sentence"), 1)

        report_strict, code_strict = doc_audit.audit_markdown(
            self._write_tmp(md), [], strict_jargon=False, strict_readability=True
        )
        self.assertEqual(code_strict, 1)
        self.assertFalse(report_strict["passed"])

    def test_doc_type_tutorial_vs_report_depth_checks(self) -> None:
        tutorial_md = (
            "# 为什么会误判？\n\n"
            "10 秒直觉版：好比看昨天的天气预报决定今天穿几件衣服。\n\n"
            "如果不留安全余量，就会淋雨。\n\n"
            "$$\n"
            "y = x - 1\n"
            "$$\n\n"
            "假设 x = 5，代入后得到 y = 4。\n"
        )
        rep_tut, code_tut = doc_audit.audit_markdown(
            self._write_tmp(tutorial_md),
            [],
            strict_jargon=False,
            check_depth=True,
            doc_type="tutorial",
        )
        self.assertEqual(code_tut, 0)
        self.assertTrue(rep_tut["passed"])
        self.assertNotIn("has_concise_code_index", rep_tut["depth_checks"])

        rep_as_report, code_as_report = doc_audit.audit_markdown(
            self._write_tmp(tutorial_md),
            [],
            strict_jargon=False,
            check_depth=True,
            doc_type="report",
        )
        self.assertEqual(code_as_report, 1)
        self.assertFalse(rep_as_report["depth_checks"]["has_concise_code_index"])
        self.assertFalse(rep_as_report["depth_checks"]["has_boundary_and_attribution"])

        report_md = (
            "## 结论摘要\n\n"
            "核心问题与痛点：旧方法会导致误判。\n"
            "本阶段采用保守余量方法，代价是占用额外资源，适用边界如下。\n\n"
            "## 源码导航索引\n\n"
            "对应源码文件：`module.py`。\n"
        )
        rep_ok, code_ok = doc_audit.audit_markdown(
            self._write_tmp(report_md),
            [],
            strict_jargon=False,
            check_depth=True,
            doc_type="report",
        )
        self.assertEqual(code_ok, 0)
        self.assertTrue(rep_ok["passed"])

    def test_concept_routing_signals_detected(self) -> None:
        md = (
            "# 概念分流测试\n\n"
            "这里提到命名实体识别（NER），它用来挑出人名与机构名，可按需查阅，不影响主线学习。\n\n"
            "主线算法 RRF（倒数秩融合）只按排名倒数合并分数，出处见 Cormack et al., SIGIR 2009。\n\n"
            "后文还会用到 MRR 指标，现在不用背公式，第 5 章会用例子带你算。\n"
        )
        rep, code = doc_audit.audit_markdown(self._write_tmp(md), [], strict_jargon=False)
        self.assertEqual(code, 0)
        routing = rep["concept_routing_signals"]
        self.assertTrue(routing["has_inline_citations_or_refs"])
        self.assertTrue(routing["has_optional_side_term_markers"])
        self.assertTrue(routing["has_painless_forward_transitions"])

        plain_md = "# 无路标测试\n\n这是一个普通段落。\n"
        rep_plain, code_plain = doc_audit.audit_markdown(self._write_tmp(plain_md), [], strict_jargon=False)
        self.assertEqual(code_plain, 0)
        routing_plain = rep_plain["concept_routing_signals"]
        self.assertFalse(routing_plain["has_inline_citations_or_refs"])
        self.assertFalse(routing_plain["has_optional_side_term_markers"])
        self.assertFalse(routing_plain["has_painless_forward_transitions"])

    def test_visual_checks_valid_local_svg_passes_strict_visuals(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            assets = root / "assets"
            assets.mkdir()
            (assets / "fig.svg").write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 200"><rect width="400" height="200" fill="#fff"/></svg>',
                encoding="utf-8",
            )
            md_path = root / "note.md"
            md_path.write_text(
                "# 图文示例\n\n"
                "![打砖块场景示意图](assets/fig.svg)\n\n"
                "```mermaid\nflowchart LR\n  A --> B\n```\n",
                encoding="utf-8",
            )
            rep, code = doc_audit.audit_markdown(md_path, [], strict_jargon=False, strict_visuals=True)
            self.assertEqual(code, 0)
            self.assertTrue(rep["passed"])
            vc = rep["visual_checks"]
            self.assertEqual(vc["embedded_images_count"], 1)
            self.assertEqual(vc["mermaid_blocks_count"], 1)
            self.assertTrue(vc["all_local_images_valid"])
            self.assertEqual(vc["missing_local_images"], [])
            self.assertEqual(vc["invalid_local_svgs"], [])

    def test_visual_checks_missing_image_and_invalid_svg_fail(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            assets = root / "assets"
            assets.mkdir()
            (assets / "novb.svg").write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100"></svg>',
                encoding="utf-8",
            )
            (assets / "broken.svg").write_text("<svg><unclosed>", encoding="utf-8")
            md_path = root / "bad.md"
            md_path.write_text(
                "# 坏图测试\n\n"
                "![缺失](assets/missing.png)\n\n"
                "![缺 viewBox](assets/novb.svg)\n\n"
                "![坏 XML](assets/broken.svg)\n",
                encoding="utf-8",
            )
            rep, code = doc_audit.audit_markdown(md_path, [], strict_jargon=False, strict_visuals=False)
            self.assertEqual(code, 1)
            self.assertFalse(rep["passed"])
            vc = rep["visual_checks"]
            self.assertFalse(vc["all_local_images_valid"])
            self.assertEqual(len(vc["missing_local_images"]), 1)
            self.assertEqual(len(vc["invalid_local_svgs"]), 2)

    def test_strict_visuals_requires_embedded_image(self) -> None:
        md = (
            "# 纯文字与流程图\n\n"
            "正文示例。\n\n"
            "```mermaid\nflowchart LR\n  A --> B\n```\n"
        )
        md_path = self._write_tmp(md)
        rep_default, code_default = doc_audit.audit_markdown(md_path, [], strict_jargon=False)
        self.assertEqual(code_default, 0)
        self.assertTrue(rep_default["passed"])

        rep_strict, code_strict = doc_audit.audit_markdown(
            md_path, [], strict_jargon=False, strict_visuals=True
        )
        self.assertEqual(code_strict, 1)
        self.assertFalse(rep_strict["passed"])
        self.assertEqual(rep_strict["visual_checks"]["embedded_images_count"], 0)
        self.assertEqual(rep_strict["visual_checks"]["mermaid_blocks_count"], 1)


class TestAuditCode(unittest.TestCase):
    def _write_tmp(self, content: str) -> Path:
        tmp = tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".py", delete=False)
        tmp.write(content)
        tmp.close()
        self.addCleanup(lambda p=Path(tmp.name): p.unlink(missing_ok=True))
        return Path(tmp.name)

    def test_string_literals_cannot_spoof_tripartite_comments(self) -> None:
        py = (
            '"""Module docstring."""\n'
            'FAKE = "【语法】 【释义】 【原理】 # =========="\n'
            "x = 1\n"
        )
        report, code = doc_audit.audit_code(self._write_tmp(py))
        self.assertEqual(code, 1)
        self.assertFalse(report["checks"]["has_tripartite_markers"])
        self.assertFalse(report["checks"]["has_modular_headers"])

    def test_real_comments_pass_audit_code(self) -> None:
        py = (
            '"""Module docstring."""\n'
            "# ==========================================\n"
            "# 模块一：示例\n"
            "# ==========================================\n"
            "# 【语法】整数赋值\n"
            "# 【释义】设置参数\n"
            "# 【原理】确保边界安全\n"
            "x = 1\n"
        )
        report, code = doc_audit.audit_code(self._write_tmp(py))
        self.assertEqual(code, 0)
        self.assertTrue(report["passed"])


class TestAuditHtml(unittest.TestCase):
    def _write_tmp(self, content: str) -> Path:
        tmp = tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".html", delete=False)
        tmp.write(content)
        tmp.close()
        self.addCleanup(lambda p=Path(tmp.name): p.unlink(missing_ok=True))
        return Path(tmp.name)

    def _base_html(self, extra_style: str = "", extra_head: str = "", extra_body: str = "") -> str:
        return f"""<!doctype html>
<html>
<head>
  <meta name="color-scheme" content="light dark">
  {extra_head}
  <style>
    :root {{ --text: #111; font-variant-numeric: tabular-nums; }}
    @media (prefers-color-scheme: dark) {{ :root {{ --text: #eee; }} }}
    [data-theme="dark"] {{ --text: #eee; }}
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none; }} }}
    @keyframes fadeSlide {{ from {{ opacity: 0; transform: translateY(4px); }} to {{ opacity: 1; transform: none; }} }}
    {extra_style}
  </style>
</head>
<body>
  <button id='runBtn' onclick="handleRun()">Run</button>
  {extra_body}
  <script>
    const mq = window.matchMedia('(prefers-color-scheme: dark)');
    const handleRun = () => {{
      const btn = document.getElementById('runBtn');
      return Boolean(btn && mq);
    }};
  </script>
</body>
</html>
"""

    def test_pure_matte_design_md_passes_without_backdrop_filter(self) -> None:
        report, code = doc_audit.audit_html(self._write_tmp(self._base_html()))
        self.assertEqual(code, 0)
        self.assertTrue(report["passed"])
        self.assertEqual(report["missing_ids"], [])
        self.assertEqual(report["missing_handlers"], [])

    def test_layout_thrashing_keyframe_fails(self) -> None:
        bad_css = "@keyframes expandBox { from { width: 10px; } to { width: 100px; } }"
        report, code = doc_audit.audit_html(self._write_tmp(self._base_html(extra_style=bad_css)))
        self.assertEqual(code, 1)
        self.assertFalse(report["performance_checks"]["no_layout_thrashing_keyframes"])

    def test_external_blocking_cdn_fails(self) -> None:
        bad_head = '<script src="https://example.com/lib.js"></script>'
        report, code = doc_audit.audit_html(self._write_tmp(self._base_html(extra_head=bad_head)))
        self.assertEqual(code, 1)
        self.assertFalse(report["performance_checks"]["no_external_blocking_cdn"])

    def test_excessive_backdrop_blur_fails(self) -> None:
        many_blurs = "\n".join(f".c{i} {{ backdrop-filter: blur(8px); }}" for i in range(13))
        report, code = doc_audit.audit_html(self._write_tmp(self._base_html(extra_style=many_blurs)))
        self.assertEqual(code, 1)
        self.assertFalse(report["performance_checks"]["bounded_backdrop_blur"])


class TestInstallGitGuardrails(unittest.TestCase):
    def test_pre_commit_hook_handles_spaced_filenames(self) -> None:
        self.assertIn("while IFS= read -r f", install_git_guardrails.PRE_COMMIT_HOOK)
        self.assertNotIn("\r\n", install_git_guardrails.PRE_COMMIT_HOOK)


if __name__ == "__main__":
    unittest.main()
