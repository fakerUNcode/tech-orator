---
name: tech-orator
description: >-
  Comprehensive engineering and documentation skill: write and audit
  beginner-friendly technical documentation, research tutorials, experiment
  stage reports, mechanism-first PPT decks, modular+line-by-line annotated code,
  and tactile interactive HTML demos (user-chosen VoltAgent/awesome-design-md
  DESIGN.md systems, Gaussian blur floating controls + matte surfaces, no
  Liquid Glass, plus intelligent 2-4 skill orchestration across 10 visual craft
  skills: hallmark, taste-skill, ui-ux-pro-max, scroll-world, frontend-slides,
  jakub-skill, diagram-design, archify, ai-website-cloner, and Google
  stitch-skills); enforce theme-first exposition (what problem we solve & how),
  separation of abstract algorithm docs from in-source code explanations,
  universally portable Markdown (no blockquote-nested tables or Typora-specific
  syntax), zero-regression coding, global Git governance (pre-commit -> PR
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
6. **DESIGN.md-Driven Visual Craft & 10-Skill Intelligent Orchestration（基于 `VoltAgent/awesome-design-md` 由用户选定设计风格 + 十维视觉技能智能组合编排 + 高斯模糊悬浮控件 + 禁用液态玻璃）**: Before building any PPT deck, visual figure suite, landing page, architecture map, prototype, or interactive HTML demo, **ALWAYS ask the user which design system / palette from `VoltAgent/awesome-design-md` (or reference URL via `ai-website-cloner`) they prefer**—never hardcode a fixed default color scheme! Then consult [references/visual_skills_orchestrator.md](references/visual_skills_orchestrator.md) (or run `scripts/select_visual_skills.py`) to **intelligently select 2–4 synergistic skills** from the 10-skill visual suite (`hallmark`, `taste-skill`, `ui-ux-pro-max`, `scroll-world`, `frontend-slides`, `jakub-skill`, `diagram-design`, `archify`, `ai-website-cloner`, `stitch-skills`) using dual-mode execution (native delegation when installed locally, built-in distilled craft fallback otherwise). Codify the chosen design system in a project-root `DESIGN.md` following [references/design_md_standard.md](references/design_md_standard.md) (YAML tokens + 9 canonical sections) alongside [references/adaptive_html_pattern.md](references/adaptive_html_pattern.md): **strictly ban Liquid Glass（严禁再使用液态玻璃）**; retain **localized Gaussian blur (`backdrop-filter: blur(...)`)** on floating controls/rails paired with crisp matte/hairline surfaces, positive/negative recessed depth, light/dark dual themes, and zero-bug state-machine engineering.
7. **Automated & Runtime Pre-Delivery Gate（自动化与真机运行时质检门禁）**: Run `scripts/doc_audit.py` on Markdown (`--strict-jargon --check-depth`), HTML demos (`audit-html`), and annotated source code (`audit-code`), AND verify live interactive HTML in `chrome-devtools` MCP when available.
8. **Mechanism-First PPT Philosophy（算法机制导向 PPT 编写哲学）**: Follow [references/mechanism_first_ppt_philosophy.md](references/mechanism_first_ppt_philosophy.md)—showcase only core problem, core mechanism, and primary evidence with zero system bloat.
9. **Zero-Regression Coding, Git Governance, China Mirror-First & Non-C-Drive Storage Rule（零回归编程、Git 治理、境内镜像优先与非系统盘存储准则）**: Follow [references/engineering_and_git_guardrails.md](references/engineering_and_git_guardrails.md)—regression-first verification, anonymous `*@users.noreply.github.com` commits, secret blocking, protected `main` via `pre-commit -> GitHub PR (Squash & Merge)`, China mainland mirror-first package downloads, non-C-drive dev tool/cache placement (`D:\office-tools\dev tool`), and **mandatory user confirmation before downloading tools/models or generating large files**.
10. **Universal Portable Markdown & Anti-Fragile-Nesting Rule（通用兼容 Markdown 与禁止非常规嵌套准则）**: Every generated Markdown document MUST use **maximally portable CommonMark + GFM + standard KaTeX/LaTeX syntax** so it renders cleanly across GitHub, VS Code, Obsidian, Typora, ColaMD, Pandoc, and other mainstream editors:
    - **Avoid blockquote-nested tables & fragile block nesting（禁止引用嵌套表格等非常规表达）**: Do **NOT** put GFM tables (`> | ... |`), display math blocks (`> $$...$$`), or complex multi-block structures inside blockquotes (`>`). Close the blockquote first, add a blank line, and place standard top-level GFM tables and standalone `$$...$$` display math blocks directly below it.
    - **Portable math & inline syntax only（仅用普适公式与标准格式，拒绝软件私有写法）**: Use standard inline math `$...$` (no space immediately inside `$`, no `\(...\)` or `\[...\]` unless required by a target platform) and standalone-line `$$` fenced display blocks (never `> $$` or bare `\begin{equation}` without `$$`). Do **NOT** use Typora-proprietary or editor-specific extensions such as `[TOC]`, `==highlight==`, `^sup^`, `~sub~`, or custom callout directives; use standard `**bold**`, `*italic*`, `` `code` ``, fenced ` ```lang `, standard GFM tables, and standard HTML `<sup>`/`<sub>` when superscript/subscript is needed outside LaTeX math.

## Dependencies

- **Python 3.8+** standard library only (`argparse`, `ast`, `json`, `re`, `subprocess`, `sys`, `tempfile`, `pathlib`).
- **Node.js** (`node --check`, optional): used automatically by `audit-html` to syntax-check inline `<script>` blocks.
- **Referenced & Orchestrated Skills (MUST reuse / route when applicable)**:
  - `frontend-design`: Use alongside [references/adaptive_html_pattern.md](references/adaptive_html_pattern.md) for interactive HTML demos.
  - **Visual Craft 10-Skill Suite** ([references/visual_skills_orchestrator.md](references/visual_skills_orchestrator.md)): Dynamically route 2–4 complementary skills per scenario across `hallmark`, `taste-skill`, `ui-ux-pro-max`, `scroll-world`, `frontend-slides`, `jakub-skill`, `diagram-design`, `archify`, `ai-website-cloner`, and `stitch-skills` (delegating to installed external `SKILL.md` / Stitch MCP when present, or using built-in distilled craft checklists seamlessly).
  - `chrome-devtools` (MCP): Use for live runtime verification of interactive HTML demos and URL computed-style reconnaissance (`ai-website-cloner`).
  - `generative_ui`: Use instead of standalone `.html` files only when the user specifically requests a compact (`<= 450px`) inline chat widget.

## Quick Start

1. Annotate source code following [references/code_annotation_standard.md](references/code_annotation_standard.md) and audit:
   ```bash
   python scripts/doc_audit.py audit-code path/to/module.py --output audit_code.json
   ```
2. Draft or revise Markdown following the Theme-First Exposition workflow and [references/writing_templates.md](references/writing_templates.md), then audit:
   ```bash
   python scripts/doc_audit.py audit-md path/to/doc.md --strict-jargon --check-depth --output audit_md.json
   ```
3. Route the optimal 2–4 visual craft skill combo for any HTML demo, Web PPT, editorial diagram, interactive architecture map, 3D scroll landing page, or prototype, then build and audit:
   ```bash
   python scripts/select_visual_skills.py --task "your visual task description"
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

### 6. Route Visual Craft Skills, Build `DESIGN.md`-Driven Deliverables & Run Pre-Delivery Gates
- Ask the user which `VoltAgent/awesome-design-md` style/palette (or reference URL) to adopt, then consult [references/visual_skills_orchestrator.md](references/visual_skills_orchestrator.md) or run `python scripts/select_visual_skills.py --task "<desc>"` to select the optimal 2–4 skill combination for the scenario (e.g., `frontend-slides` + `diagram-design` + `taste-skill` + `jakub-skill` for Web PPTs; `archify` + `diagram-design` + `jakub-skill` for interactive logic maps; `scroll-world` + `taste-skill` + `hallmark` + `jakub-skill` for 3D scrollytelling landing pages).
- Codify tokens in project-root `DESIGN.md` and enforce `tech-orator` guardrails above all external skill defaults (no Liquid Glass; localized Gaussian blur floating controls + matte hairline surfaces; light/dark dual themes; mechanism-first PPT discipline).
- Run `doc_audit.py` (`audit-md --strict-jargon --check-depth`, `audit-code`, `audit-html`) and fix all issues until `passed: true`.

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
Audits a standalone HTML demo for Gaussian blur + recessed tactile depth & dual-theme tokens, offline quality, SVG `viewBox`, DOM/handler integrity, and `node --check` JS syntax.
- `--output <path>` (**required**): Output JSON report path.

### `select_visual_skills.py`
Intelligent scenario router and local installation detector for the 10 integrated visual craft skills (`scripts/select_visual_skills.py`):
- `--task "<description>"`: Match free-form Chinese/English prompt (including ASR aliases) to the optimal 2–4 skill combo and 4-stage pipeline.
- `--scenario <id>`: Query a specific preset (`interactive-demo`, `html-slides`, `editorial-diagram`, `interactive-architecture`, `scroll-3d-landing`, `url-color-clone`, `rapid-prototype`, `full-design-system`, `de-slop-polish`, `doc-plus-visuals`).
- `--url <https://...>`: Inject `ai-website-cloner` computed-style extraction into Stage A.
- `--check-installed` / `--list`: Inspect which upstream skills exist locally (`installed` vs `builtin-fallback`) or list all 10 skills & presets.
- `--update` / `--dry-run`: Safely `git pull --ff-only` all clean git-backed local skill repositories (skipping repos with uncommitted edits).
- `--json` / `--output <path>`: Emit structured JSON output.

## Troubleshooting

- **False positive on an abbreviation inside a paper title or code**: Wrap literal identifiers/commands in backticks `` `...` `` or math in `$...$`; `audit-md` skips fenced code blocks, display math `$$...$$`, inline code, and inline math.
- **Document feels bloated with code details or starts abruptly**: Move all syntax/variable/line-level explanation into the source file using [references/code_annotation_standard.md](references/code_annotation_standard.md), rewrite the opening around "What are we solving & how?", and keep only abstract algorithm flow + a short source index in Markdown.
- **SVG text overlapping when bars are narrow**: Move value labels above bars with alternating offsets or tooltips and enforce minimum bar spacing inside `viewBox`.
