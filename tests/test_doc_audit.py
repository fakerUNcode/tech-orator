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
