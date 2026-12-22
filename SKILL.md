---
name: tech-orator
description: >-
  Comprehensive engineering and documentation skill: write and audit
  beginner-friendly technical documentation, research tutorials, experiment
  stage reports, mechanism-first PPT decks, modular+line-by-line annotated code,
  and tactile interactive HTML demos (user-chosen VoltAgent/awesome-design-md
  DESIGN.md systems, performance-first UI rendering with optional Liquid Glass
  or Gaussian blur + matte surfaces); enforce theme-first exposition (what
  problem we solve & how),
  separation of abstract algorithm docs from in-source code explanations,
  universally portable Markdown (no blockquote-nested tables or Typora-specific
  syntax), formal academic reporting without invented buzzwords (academic
  reports only, not learning docs), zero-regression coding, global Git
  governance (pre-commit -> PR
  Squash & Merge), China mirror-first downloading, and non-C-drive dev storage
  with mandatory ask-before-download/large-file guardrails.
---

# Tech Orator

## Overview

`tech-orator` enforces a **Theme-First, Mechanism-Driven, Code-In-Source** technical writing and engineering workflow. It prevents four common failures:
1. **Prose failure（术语与表达失效）**: dropping unexplained abbreviations, mode names, or math operators that force readers to guess or flip back and forth.
2. **Aimless structure & missing narrative thread（主线缺失与突兀切入失效）**: jumping straight into a random detail or module without first anchoring the reader in **"what overarching problem are we solving, where does this stage sit, and what abstract method solves it?"**
3. **Code-dumping in docs instead of annotating code（文档与代码职责倒置失效）**: stuffing dense function signatures, line-number tables, and raw code walks into Markdown prose—making the report dry and unreadable—while leaving the actual source files sparsely commented.
4. **Demo UI failure（交互演示失效）**: producing flat, generic SaaS-card AI templates with cramped SVG labels, broken state synchronization, unguarded slider constraints, or dark-only hardcoding.

Core philosophy (v4):
1. **Theme-First Narrative Spine（全文主线贯穿：我们在解决什么？用什么方法解决？）**: Every document and every section MUST stay anchored to the overarching research/engineering goal. Open by stating **(a) Global Goal（全局总目标）→ (b) Bottleneck Inherited from Previous Stage（上阶段遗留的核心难题）→ (c) This Stage's Core Question & Abstract Solution（本阶段要解决什么、用什么思想解决）**, connect every section with explicit causal transitions, and close by answering the opening question and bridging to the next stage.
2. **Exposition & Abstract Algorithm First in Docs（文档以演说、知识与抽象算法思想为主）**: Write Markdown reports like a master lecturer explaining **scientific principles, physical/statistical intuition, abstract algorithmic ideas, mathematical trade-offs, and causal interpretation of experimental evidence**. Do **NOT** bloat Markdown reports with sprawling code walkthroughs, raw function/variable contract dumps, or line-by-line code recitals—keep only a concise **Module-Level Code Navigation Index** pointing to the heavily annotated source files.
3. **Shift Code Explanation Into Source Files（代码解释转嫁到编程部分：模块化 + 逐行语法/释义/原理注释）**: Follow [references/code_annotation_standard.md](references/code_annotation_standard.md) to place all code-level explanations directly inside the source files—combining **module/section architectural headers** with **line-by-line tri-partite comments (【语法】Syntax + 【释义】Plain Meaning + 【原理】Algorithm/Physical Rationale)**, verified via AST equivalence for zero regression.
4. **Anti-Mechanical-Annotation & Zero-Assumption Expansion（拒绝机械注释，做到真正的“一听就懂”）**: Include a centralized glossary table at the top, AND expand the first occurrence of every domain abbreviation in **every** subsequent paragraph, list item, and table row as `ABBR（English Full Name，中文译名）`. **CRITICAL v4 RULE**: Parenthetical translations are only a minimum hygiene floor—**NEVER** substitute mechanical label translation or shallow 1-line slogans (e.g., `"risk deduction: larger uncertainty cuts deeper"`) for real explanation! Every unfamiliar Chinese technical term, mode name, math operator, or composite expression (like $\hat{\mu}_c - k_\sigma \cdot \hat{\sigma}_c$) MUST be taught vividly so a total beginner understands *what it is, why it exists, and what breaks without it*.
5. **Four-Question Vivid Formula Teaching & Closed-Loop Principles（四问讲透公式法 + 科学原理闭环 + 易混边界辨析）**: Never leave any proposed method (like `Proposed`), formula term, loss function, or statistical test half-explained. For EVERY non-trivial formula or mechanism, explicitly answer all **Four Questions**:
   - **Q1 — 它是什么与零幽灵符号（What & Zero Ghost Symbols）**: Define every single symbol and constant in the equation with plain meaning and physical units (never leave intermediate terms like $c_{\text{obs,safe}}$ or $k_\sigma$ undefined).
   - **Q2 — 为什么这么设计 & 反面推演（Why & Counterfactual）**: Explain why this exact structure/sign/bound is used AND show concretely what breaks if you remove it or push parameters to extremes (e.g., $k_\sigma = 0$ vs $k_\sigma = 2.0$, or `-` vs `+`).
   - **Q3 — 解决什么具体问题（What Problem It Solves）**: Tie it directly to the physical or statistical failure mode it prevents.
   - **Q4 — 对比数值手算 + 生动类比（Contrasting Numerical Walkthrough & Vivid Analogy）**: Plug in at least **2 contrasting scenarios** (e.g., calm vs stormy channel) with complete step-by-step arithmetic and an everyday analogy so a beginner can verify the behavior by hand.
6. **DESIGN.md-Driven Visual Craft & Performance-First Prerequisite（基于 `VoltAgent/awesome-design-md` 的 `DESIGN.md` 设计驱动 + 性能优先前提）**: Before building any PPT deck, visual figure suite, or interactive HTML demo, **ALWAYS ask the user which design system / palette from `VoltAgent/awesome-design-md` (or hybrid aesthetic) they prefer**—never hardcode a fixed default color scheme! Codify the chosen design system in a project-root `DESIGN.md` following [references/design_md_standard.md](references/design_md_standard.md) (YAML tokens + 9 canonical sections) alongside [references/adaptive_html_pattern.md](references/adaptive_html_pattern.md). Material expression (Gaussian blur floating controls, matte/hairline surfaces, or **Liquid Glass** when fitting the chosen aesthetic) is unrestricted **under one mandatory prerequisite: performance MUST be thoroughly optimized** (GPU-composited `transform`/`opacity` animations, bounded `backdrop-filter` / filter layer count to maintain smooth 60fps, zero layout thrashing, `content-visibility: auto` on heavy sections, offline self-contained assets with zero blocking CDNs, and `prefers-reduced-motion` fallback).
7. **Automated & Runtime Pre-Delivery Gate（自动化与真机运行时质检门禁）**: Run `scripts/doc_audit.py` on Markdown (`--strict-jargon --strict-portability --check-depth`), HTML demos (`audit-html`), and annotated source code (`audit-code`), AND verify live interactive HTML in `chrome-devtools` MCP when available.
8. **Mechanism-First PPT Philosophy（算法机制导向 PPT 编写哲学）**: Follow [references/mechanism_first_ppt_philosophy.md](references/mechanism_first_ppt_philosophy.md)—showcase only core problem, core mechanism, and primary evidence with zero system bloat.
9. **Zero-Regression Coding, Git Governance, China Mirror-First & Non-C-Drive Storage Rule（零回归编程、Git 治理、境内镜像优先与非系统盘存储准则）**: Follow [references/engineering_and_git_guardrails.md](references/engineering_and_git_guardrails.md)—regression-first verification, anonymous `*@users.noreply.github.com` commits, secret blocking, protected `main` via `pre-commit -> GitHub PR (Squash & Merge)`, China mainland mirror-first package downloads, non-C-drive dev tool/cache placement (`D:\office-tools\dev tool`), and **mandatory user confirmation before downloading tools/models or generating large files**.
10. **Universal Portable Markdown & Anti-Fragile-Nesting Rule（通用兼容 Markdown 与禁止非常规嵌套准则）**: Every generated Markdown document MUST use **maximally portable CommonMark + GFM + standard KaTeX/LaTeX syntax** so it renders cleanly across GitHub, VS Code, Obsidian, Typora, ColaMD, Pandoc, and other mainstream editors:
    - **Avoid blockquote-nested tables & fragile block nesting（禁止引用嵌套表格等非常规表达）**: Do **NOT** put GFM tables (`> | ... |`), display math blocks (`> $$...$$`), or complex multi-block structures inside blockquotes (`>`). Close the blockquote first, add a blank line, and place standard top-level GFM tables and standalone `$$...$$` display math blocks directly below it.
    - **Portable math & inline syntax only（仅用普适公式与标准格式，拒绝软件私有写法）**: Use standard inline math `$...$` (no space immediately inside `$`, no `\(...\)` or `\[...\]` unless required by a target platform) and standalone-line `$$` fenced display blocks (never `> $$` or bare `\begin{equation}` without `$$`). Do **NOT** use Typora-proprietary or editor-specific extensions such as `[TOC]`, `==highlight==`, `^sup^`, `~sub~`, or custom callout directives; use standard `**bold**`, `*italic*`, `` `code` ``, fenced ` ```lang `, standard GFM tables, and standard HTML `<sup>`/`<sub>` when superscript/subscript is needed outside LaTeX math.
11. **Formal Academic Reporting & Anti-Buzzword Rule — Academic Reports Only, NOT Learning Docs（正规学术汇报与禁造词准则：仅限学术汇报，不约束学习文档）**:
    - **Strict Scope Boundary（明确适用边界）**: This rule applies **EXCLUSIVELY** to formal academic reports and presentations facing advisors, group meetings, or reviewers—such as monthly reports (月报), biweekly reports (双周汇报), formal research summaries, advisor briefings, academic/group-meeting PPT decks & speaker scripts, and formal next-step research plan reports. It does **NOT** apply to beginner tutorials, self-study guides, learning notes, concept explainers, or interactive teaching demos (those learning materials may continue using vivid analogies, intuitive pedagogical nicknames, and beginner-friendly framing freely).
    - **No Invented "Fancy" Buzzwords or AI-Flavored Packaging（严禁杜撰“高大上”自编词汇与 AI 包装套话）**: In formal academic reports, NEVER coin pretentious, marketing-style self-invented names, flashy framework labels, or hollow AI-style clichés (e.g., `"风险预算编排"`, `"确定性硬掩码"`, `"赋能"`, `"抓手"`, `"多维闭环"`, `"体系化突破"`).
    - **Plain, Rigorous Academic Prose & Explicit Standard vs. Method Separation（正规朴实学术文风 + 严格区分协议标准与自身方法）**: Use recognized domain/protocol standard terminology (e.g., 3GPP, O-RAN, IEEE, ML standard terms) strictly by their established names. When describing your own algorithm mechanisms, engineering constraints, or design choices, state directly in plain, objective academic prose *what problem is addressed, what inputs/outputs are used, how it works, and what its measured boundaries are*—without dressing ordinary mechanisms up as invented jargon.

## Dependencies

- **Python 3.8+** standard library only (`argparse`, `ast`, `json`, `re`, `subprocess`, `sys`, `tempfile`, `pathlib`).
- **Node.js** (`node --check`, optional): used automatically by `audit-html` to syntax-check inline `<script>` blocks.
- **Referenced Skills (MUST reuse when applicable)**:
  - `frontend-design`: Use alongside [references/adaptive_html_pattern.md](references/adaptive_html_pattern.md) and project `DESIGN.md` for interactive HTML demos.
  - `diagram-design` & `archify` (optional research/industrial diagramming tools): Use strictly for technical schematics, data charts, and codebase/system architecture diagrams, **inheriting colors/typography exclusively from project `DESIGN.md`** (never overriding `DESIGN.md` aesthetics).
  - `chrome-devtools` (MCP): Use for live runtime verification and performance profiling of interactive HTML demos.
  - `generative_ui`: Use instead of standalone `.html` files only when the user specifically requests a compact (`<= 450px`) inline chat widget.

## Quick Start

1. Annotate source code following [references/code_annotation_standard.md](references/code_annotation_standard.md) and audit:
   ```bash
   python scripts/doc_audit.py audit-code path/to/module.py --output audit_code.json
   ```
2. Draft or revise Markdown following the Theme-First Exposition workflow and [references/writing_templates.md](references/writing_templates.md), then audit:
   ```bash
   python scripts/doc_audit.py audit-md path/to/doc.md --strict-jargon --strict-portability --check-depth --output audit_md.json
   ```
3. Build any companion interactive HTML demo following `DESIGN.md` + [references/adaptive_html_pattern.md](references/adaptive_html_pattern.md) + `frontend-design` (with performance optimization verified), then audit:
   ```bash
   python scripts/doc_audit.py audit-html path/to/demo.html --output audit_html.json
   ```

## Workflow

### 1. Anchor the Overarching Theme First (What Problem & What Method?)
- Never jump cold into a subsystem detail. Open every document with **Template 5 (Theme-First Narrative Anchor)**: Global Mission → Previous-Stage Gap → This Stage's Core Problem & Abstract Method. Ensure every subsequent section opens with a causal link back to this central question.

### 2. Establish Centralized Glossary & Zero-Assumption Inline Expansion
- Place a `## 术语对照` (or `## 集中专业术语与缩写对照表`) table near the top, terminated by `---`.
- In **every** subsequent paragraph, bullet, and table row, expand the first occurrence of every glossary abbreviation as `缩写（英文全称，中文译名）`, and immediately explain unfamiliar Chinese technical terms or math operators in plain language.

### 3. Deliver Lecture-Style Exposition & Four-Question Formula Teaching
- Use **Template 4** whenever introducing a proposed scheme (e.g., `Proposed`) or baseline family so its identity, motivation, delta, and boundary are unmistakable.
- Apply **Template 1 (Four-Question Vivid Formula Teaching)**, **Template 2 (Confusion-Prevention Boundary Table)**, and **Template 3 (Decision / Mechanism Table)** to illuminate every formula, parameter, and statistical test vividly—with zero undefined symbols, explicit counterfactual "what breaks without it" reasoning, and 2-case contrasting hand calculations.
- Keep Markdown syntax **100% universally portable**: never nest tables (`> | ... |`) or display math (`> $$...$$`) inside blockquotes, and never rely on Typora-proprietary syntax (`[TOC]`, `==highlight==`, `^sup^`, `~sub~`). Place tables and `$$...$$` display equations as standalone top-level blocks with blank lines around them.
- Keep prose focused on **knowledge and abstract algorithms**—do NOT dump function-by-function code specs or raw variable traces into Markdown.

### 4. Attribute Experimental Evidence to Abstract Mechanisms & Honest Boundaries
- Use **Template 6 (Causal Metric-to-Mechanism Attribution Table)** to connect every key metric gain, cost, and negative result directly to the underlying **algorithmic mechanism and physical law**, and close with a crisp bridge to the next stage plus a compact **Module-Level Code Navigation Index**.

### 5. Put Code Explanations Where They Belong: Modular + Line-by-Line Source Comments
- Follow [references/code_annotation_standard.md](references/code_annotation_standard.md) inside the actual `.py` / source files: file-level problem & algorithm overview + modular section headers + line-by-line `【语法】/【释义】/【原理】` comments, verified with `py_compile` + AST equivalence (zero logic change).

### 6. Build Performance-First, `DESIGN.md`-Driven Demos & Run Pre-Delivery Gates
- Ask the user which `VoltAgent/awesome-design-md` style/palette to adopt, codify it in `DESIGN.md`, and follow [references/adaptive_html_pattern.md](references/adaptive_html_pattern.md) for any HTML demo (Gaussian blur, matte surfaces, or Liquid Glass as specified by `DESIGN.md`, with performance strictly optimized: GPU-composited animations, bounded blur/filter layers, zero layout thrashing, and `prefers-reduced-motion` support).
- Run `doc_audit.py` (`audit-md --strict-jargon --strict-portability --check-depth`, `audit-code`, `audit-html`) and fix all issues until `passed: true`.

## CLI Reference

### `audit-md`
Audits a Markdown document for inline abbreviation expansion, unexplained jargon, and (with `--check-depth`) Theme-First exposition completeness:
- `--output <path>` (**required**): Output JSON report path.
- `--terms <path>` (optional): JSON list of extra abbreviations to enforce.
- `--strict-jargon` (optional): Fail if unexplained high-risk Chinese jargon warnings exist.
- `--strict-portability` (optional): Fail if non-portable Markdown patterns exist (blockquote-nested tables `> | ... |`, blockquote-nested `$$`, Typora-proprietary `[TOC]` / `==...==` / `^sup^` / `~sub~`, or non-standard `\(...\)` / `\[...\]`).
- `--check-depth` (optional): Verify (1) overarching problem & method theme spine, (2) scientific principle / abstract algorithm / formula dissection, (3) counterfactual "why & what breaks" rationale, (4) concrete numerical walkthroughs alongside display math, (5) causal attribution & trade-off/failure boundaries, and (6) concise module-level source navigation index.

### `audit-code`
Audits a Python source file for syntax validity (`py_compile`), module-level architectural docstring, modular section headers, and line-by-line tri-partite explanatory comment coverage (`--min-comment-ratio`, default `0.15`).
- `--output <path>` (**required**): Output JSON report path.

### `audit-html`
Audits a standalone HTML demo for dual-theme tokens, performance-first guardrails (GPU-composited `@keyframes`, bounded `backdrop-filter`, offline self-contained assets, `prefers-reduced-motion`), SVG `viewBox`, DOM/handler integrity, and `node --check` JS syntax.
- `--output <path>` (**required**): Output JSON report path.

## Troubleshooting

- **False positive on an abbreviation inside a paper title or code**: Wrap literal identifiers/commands in backticks `` `...` `` or math in `$...$`; `audit-md` skips fenced code blocks, display math `$$...$$`, inline code, and inline math.
- **Document feels bloated with code details or starts abruptly**: Move all syntax/variable/line-level explanation into the source file using [references/code_annotation_standard.md](references/code_annotation_standard.md), rewrite the opening around "What are we solving & how?", and keep only abstract algorithm flow + a short source index in Markdown.
- **SVG text overlapping when bars are narrow**: Move value labels above bars with alternating offsets or tooltips and enforce minimum bar spacing inside `viewBox`.
