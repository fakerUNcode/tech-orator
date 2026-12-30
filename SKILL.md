---
name: tech-orator
description: >-
  Comprehensive engineering and documentation skill: write and audit
  reader-first technical tutorials, experiment stage reports, mechanism-first
  PPT decks, modular+line-by-line annotated code, and tactile interactive HTML
  demos (default Gemini x Linear Hairline Editorial DESIGN.md system with
  warm off-white canvas, sky-blue glow, 1px hairlines, LXGW WenKai prose,
  localized Gaussian-blur floating pill dock, zero Liquid Glass by default, and
  performance-first UI rendering — discussing alternative
  VoltAgent/awesome-design-md paradigms only when a project has special needs); enforce reader-first progressive exposition (3-step opening
  hook, document-type split for tutorial vs report, three-tier concept routing
  with plain intuition, optional side-term labels, citations, and painless
  forward transitions, end-of-doc appendix glossary, visual grounding via local
  SVG/PNG scene, architecture, and chart figures without mental simulation,
  short sentences, tiered formula teaching), separation of abstract algorithm
  docs from in-source code explanations, group-meeting PPT abstraction vs.
  companion study guide
  separation, mandatory document persistence for agent Q&A/tasks, categorized
  document placement with mandatory pre-write checks, universally portable
  Markdown (no blockquote-nested tables or Typora-specific syntax), formal
  academic reporting without invented buzzwords (academic reports only, not
  learning docs), zero-regression coding, global Git governance (pre-commit ->
  PR Squash & Merge), China mirror-first downloading, and non-C-drive dev
  storage with mandatory ask-before-download/large-file guardrails.
---

# Tech Orator

## Overview

`tech-orator` enforces a **Reader-First, Mechanism-Driven, Code-In-Source** technical writing and engineering workflow. It prevents four common failures:
1. **Checklist bloat & reader fatigue（模板堆砌与阅读打断失效）**: dumping giant glossary walls before page 1, repeating full English expansions on every paragraph, stacking duplicate boilerplate templates, or burying beginners under 150-char nested-parenthesis sentences.
2. **Aimless structure & abrupt entry（主线缺失与突兀切入失效）**: jumping cold into a random detail without first hooking the reader with a concrete problem and a 10-second intuition/flow sketch.
3. **Code-dumping in docs instead of annotating code（文档与代码职责倒置失效）**: stuffing dense function signatures and raw code walks into Markdown prose while leaving source files sparsely commented.
4. **Demo UI failure（交互演示失效）**: producing flat, generic SaaS-card AI templates with cramped SVG labels, broken state synchronization, unguarded slider constraints, or dark-only hardcoding.

Core philosophy (v5.2):
1. **Problem-Hook Narrative & Zero Redundancy（三步钩子开篇 + 零车轱辘重复）**: Open directly with a **Three-Step Hook** (concrete failure scene -> 1 sentence on what this doc solves -> 1 sentence on core approach), link sections causally, and **explain each pain point or method delta once**—never repeat the same message across "Global Anchor -> Method Card -> Delta Table -> Section Intro".
2. **Document-Type Split: `tutorial` vs. `report`（按文档类型分流，拒绝一套模板打天下）**:
   - **`tutorial`（初学者教程 / 自学笔记 / 配套扫盲文档）**: Problem-driven opening hook, progressive examples, 10-second intuition + ASCII/Mermaid flow diagram before formulas, vivid analogies allowed; **omit** formal cycle banners, "zero-threshold promise" boilerplate, evidence-boundary declarations, top glossary walls, and repetitive identity cards.
   - **`report`（阶段实验报告 / 正式学术汇报）**: Executive summary first (problem, delta, key numbers, honest boundary), single-pass method comparison, causal metric attribution, plain objective academic prose (zero invented buzzwords); **omit** repetitive beginner hand-holding and redundant restatements.
3. **Shift Code Explanation Into Source Files（代码解释转嫁到源码）**: Follow [references/code_annotation_standard.md](references/code_annotation_standard.md) to place code-level explanations directly inside source files—combining **module/section architectural headers** with **line-by-line tri-partite comments (【语法】Syntax + 【释义】Plain Meaning + 【原理】Algorithm/Physical Rationale)**, verified via AST equivalence for zero regression.
4. **Three-Tier Concept Routing, First-Occurrence Expansion & Short-Sentence Readability（概念三级分流 + 首出展开 + 无痛过渡 + 术语表后置）**:
   - **Translation alone is NOT comprehension（字面翻译不等于看懂）**: Writing `命名实体识别（NER）` does **not** teach a beginner what it does. Every technical term or abbreviation introduced in prose MUST be routed into one of three tiers:
     - **Tier 1 — Optional Side Terms（旁支/非主线词）**: Concepts incidental to the main line (e.g., `NER`, `OCR`, `VLM`, `EMD`). Give a 5–15 word plain-language gloss and **explicitly mark it as optional** (e.g., `可按需查阅，不影响主线学习`) so beginners never stall or panic over peripheral jargon.
     - **Tier 2 — Main-Spine Core Terms（主线核心词）**: Concepts required to follow this document (e.g., `RAG`, `HNSW`, `BM25`, `RRF`, `MI`, `SSB`). Never stop at bare translation: pair first occurrence with **1 plain-language intuition sentence** plus an **explicit reference/citation** (section link, source file path, archived result file, or paper/protocol citation).
     - **Tier 3 — Forward-Referenced Upcoming Terms（后续预告词）**: Concepts taught deeply in later chapters or stages. Give a **painless transition**—1 plain sentence explaining its role right now, reassure the reader no formula memorization is needed yet, and provide a direct link to the chapter where it unfolds.
   - **Expand once on first occurrence only**: Expand each abbreviation **once** when it first appears in body prose, and use the bare abbreviation or short Chinese name afterward—**never** mechanically repeat full English expansions in every paragraph, bullet, or table row.
   - **Appendix glossary at the end**: Place `## 附录：术语速查` at the end of the document instead of blocking the first screen with a 25-row dictionary wall.
   - **Short sentences & 10-second intuition**: One idea per sentence (avoid >160-char run-on sentences and nested parentheses like `（...（...）...）`); precede every complex mechanism with a 2–3 sentence **10-second intuition** and a visual illustration, architecture diagram, or compact Mermaid flow diagram.
   - **Visual Grounding — No Mental Simulation（图文并茂，拒绝对画面与架构空想）**: Whenever prose describes a concrete spatial, physical, or game scene (e.g., Breakout paddle & bouncing ball, robotic hand motion, image patching), a multi-stage system/algorithm architecture, or a key quantitative comparison/trade-off chart, **embed a real visual figure** instead of forcing readers to imagine it from text alone. Default to standalone local vector **SVG** (`assets/*.svg`) with explicit `viewBox`, opaque light card background (`#FFFFFF`/`#F8FAFC`) + subtle border for dual-theme legibility, and zero overlapping labels; use **Mermaid** for compact 3–5 step logical flows, and **PNG/WebP** for screenshots or photorealistic imagery. Reference figures via portable relative links (`![图注](assets/fig.svg)`) in a sibling `assets/` (or `figures/`) directory.
5. **Tiered Formula Teaching（分层公式教学：核心主公式四问法 vs 辅助公式轻讲）**:
   - **Core Formulas (only the 1–2 load-bearing equations per doc)**: Apply the full **Four-Question** breakdown—(Q1) zero ghost symbols + units, (Q2) why this design & counterfactual extremes, (Q3) specific failure mode solved, (Q4) vivid analogy + 2-case contrasting numerical hand calculation table.
   - **Secondary / Bridge Formulas**: Explain concisely in 2–3 plain sentences + 1 mini concrete number. Do **not** force a 40-line Four-Question block onto auxiliary equations.
6. **DESIGN.md-Driven Visual Craft & Performance-First Prerequisite（默认采用 Gemini × Linear 发丝线编辑范式 + 性能优先前提）**: Default to **`Gemini × Linear Hairline Editorial`** from [references/design_md_standard.md](references/design_md_standard.md) (warm off-white `#FAF9F6` canvas, cool-warm `#F0F4F9` shell, soft sky-blue glow `#D3E3FD`/`#A8C7FA`, Gemini blue `#1A73E8`/`#8AB4F8`, Linear `1px` `#E3E5E8` hairlines, `LXGW WenKai Screen` prose, localized Gaussian-blur floating pill dock, `booktabs` tables, and **strictly zero Liquid Glass by default**). Codify it directly in project-root `DESIGN.md` alongside [references/adaptive_html_pattern.md](references/adaptive_html_pattern.md). **Only discuss alternative `VoltAgent/awesome-design-md` paradigms (or Liquid Glass) when a project has explicit other requirements or the user requests a different style.** **Performance optimization is mandatory**: GPU-composited `transform`/`opacity` animations only, bounded `backdrop-filter` count (`<= 4` floating chrome surfaces) to sustain smooth 60fps, zero layout thrashing, `content-visibility: auto` on heavy sections, offline self-contained assets with zero blocking CDNs, and `prefers-reduced-motion` fallback.
7. **Automated & Runtime Pre-Delivery Gate（自动化与真机运行时质检门禁）**: Run `scripts/doc_audit.py` on Markdown (`--doc-type tutorial|report --strict-jargon --strict-portability --check-depth`, plus `--strict-readability` and `--strict-visuals` for illustrated guides), HTML demos (`audit-html`), and annotated source code (`audit-code`), AND verify live interactive HTML in `chrome-devtools` MCP when available.
8. **Mechanism-First & Abstract-Only Group-Meeting PPT Philosophy（算法机制导向与抽象分层组会 PPT 编写哲学）**: Follow [references/mechanism_first_ppt_philosophy.md](references/mechanism_first_ppt_philosophy.md)—group-meeting / academic PPTs MUST showcase ONLY **abstract algorithms, architecture/flow diagrams, research direction/goals, and core result charts/tables** with zero system bloat and zero overly granular implementation clutter. All detailed step-by-step explanations, parameter derivations, boundary clarifications, code traces, and Q&A preparation MUST be placed in a **companion study guide（配套扫盲文档）** so the presenter thoroughly understands their own research.
9. **Zero-Regression Coding, Git Governance, China Mirror-First & Non-C-Drive Storage Rule（零回归编程、Git 治理、境内镜像优先与非系统盘存储准则）**: Follow [references/engineering_and_git_guardrails.md](references/engineering_and_git_guardrails.md)—regression-first verification, anonymous `*@users.noreply.github.com` commits, secret blocking, protected `main` via `pre-commit -> GitHub PR (Squash & Merge)`, China mainland mirror-first package downloads, non-C-drive dev tool/cache placement (`D:\office-tools\dev tool`), and **mandatory user confirmation before downloading tools/models or generating large files**.
10. **Universal Portable Markdown & Anti-Fragile-Nesting Rule（通用兼容 Markdown 与禁止非常规嵌套准则）**: Every generated Markdown document MUST use **maximally portable CommonMark + GFM + standard KaTeX/LaTeX syntax** so it renders cleanly across GitHub, VS Code, Obsidian, Typora, ColaMD, Pandoc, and other mainstream editors:
    - **Avoid blockquote-nested tables & fragile block nesting（禁止引用嵌套表格等非常规表达）**: Do **NOT** put GFM tables (`> | ... |`), display math blocks (`> $$...$$`), or complex multi-block structures inside blockquotes (`>`). Close the blockquote first, add a blank line, and place standard top-level GFM tables and standalone `$$...$$` display math blocks directly below it.
    - **Portable math & inline syntax only（仅用普适公式与标准格式，拒绝软件私有写法）**: Use standard inline math `$...$` (no space immediately inside `$`, no `\(...\)` or `\[...\]` unless required by a target platform) and standalone-line `$$` fenced display blocks (never `> $$` or bare `\begin{equation}` without `$$`). Do **NOT** use Typora-proprietary or editor-specific extensions such as `[TOC]`, `==highlight==`, `^sup^`, `~sub~`, or custom callout directives; use standard `**bold**`, `*italic*`, `` `code` ``, fenced ` ```lang `, standard GFM tables, and standard HTML `<sup>`/`<sub>` when superscript/subscript is needed outside LaTeX math.
11. **Formal Academic Reporting & Anti-Buzzword Rule — Academic Reports Only, NOT Learning Docs（正规学术汇报与禁造词准则：仅限学术汇报，不约束学习文档）**:
    - **Strict Scope Boundary（明确适用边界）**: This rule applies **EXCLUSIVELY** to formal academic reports and presentations facing advisors, group meetings, or reviewers—such as monthly reports (月报), biweekly reports (双周汇报), formal research summaries, advisor briefings, academic/group-meeting PPT decks & speaker scripts, and formal next-step research plan reports. It does **NOT** apply to beginner tutorials, self-study guides, learning notes, concept explainers, or interactive teaching demos (those learning materials may continue using vivid analogies, intuitive pedagogical nicknames, and beginner-friendly framing freely).
    - **No Invented "Fancy" Buzzwords or AI-Flavored Packaging（严禁杜撰“高大上”自编词汇与 AI 包装套话）**: In formal academic reports, NEVER coin pretentious, marketing-style self-invented names, flashy framework labels, or hollow AI-style clichés (e.g., `"风险预算编排"`, `"确定性硬掩码"`, `"赋能"`, `"抓手"`, `"多维闭环"`, `"体系化突破"`).
    - **Plain, Rigorous Academic Prose & Explicit Standard vs. Method Separation（正规朴实学术文风 + 严格区分协议标准与自身方法）**: Use recognized domain/protocol standard terminology (e.g., 3GPP, O-RAN, IEEE, ML standard terms) strictly by their established names. When describing your own algorithm mechanisms, engineering constraints, or design choices, state directly in plain, objective academic prose *what problem is addressed, what inputs/outputs are used, how it works, and what its measured boundaries are*—without dressing ordinary mechanisms up as invented jargon.
12. **Mandatory Document Persistence & Categorized Placement Gate（智能体问答/任务文档沉淀与分类落位铁律）**:
    - **Persist every substantive agent Q&A and task**: Follow Section 5 of [references/engineering_and_git_guardrails.md](references/engineering_and_git_guardrails.md). Except for trivial one-line confirmations, every substantive analysis, debugging session, literature lookup, design discussion, code review, or meeting retrospective MUST either produce a standalone Markdown document or be consolidated into an existing relevant document—never leave durable findings only in chat.
    - **Categorize documents as strictly as source code — zero littering**: Organize all documents into semantic category folders following repository conventions. NEVER drop documents randomly into repo roots, Desktop, temp dirs, or mismatched folders. If no existing folder fits, **create a new categorized directory** and update the parent `README.md` index.
    - **Mandatory two-question pre-write placement check**: Before saving any document, always verify explicitly: (a) **能不能放在这**（Does this directory's role strictly match, or should the content merge into an existing doc?）and (b) **要不要新建目录**（If no existing directory fits cleanly, create a new semantic folder first）.

## Dependencies

- **Python 3.8+** standard library only (`argparse`, `ast`, `io`, `json`, `re`, `subprocess`, `sys`, `tempfile`, `tokenize`, `pathlib`).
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
2. Draft or revise Markdown following [references/writing_templates.md](references/writing_templates.md) (`tutorial` or `report`), then audit:
   ```bash
   python scripts/doc_audit.py audit-md path/to/doc.md --doc-type tutorial --strict-jargon --strict-portability --strict-visuals --check-depth --output audit_md.json
   ```
3. Build any companion interactive HTML demo following `DESIGN.md` + [references/adaptive_html_pattern.md](references/adaptive_html_pattern.md) + `frontend-design` (with performance optimization verified), then audit:
   ```bash
   python scripts/doc_audit.py audit-html path/to/demo.html --output audit_html.json
   ```

## Workflow

### 0. Pre-Write Placement & Consolidation Check（落盘前分类与汇总必检）
- Before creating or updating any deliverable (including insights from agent Q&A or analysis tasks), decide whether to **consolidate into an existing document** or **create a new Markdown document**.
- Explicitly answer the two-question gate before saving:
  1. **能不能放在这？** — Verify the target directory's semantic role matches the document (never drop docs in repo roots, Desktop, temp dirs, or unrelated folders).
  2. **要不要新建目录？** — If no existing directory cleanly fits, create a new category folder matching repository naming conventions and update the parent `README.md` navigation index.

### 1. Pick the Right Mode (`tutorial` vs. `report`) & Open with a Hook
- For **`tutorial`** (learning notes, concept explainers, companion study guides): open with the **Three-Step Hook** (concrete failure scene -> 1 sentence problem -> 1 sentence core approach). Skip formal cycle banners, "zero-threshold promise" boilerplate, evidence-boundary declarations, and top glossary walls.
- For **`report`** (stage experiment reports, advisor briefings): open with a concise **Executive Summary** (problem, single-pass delta, key measured numbers, honest boundary) using plain, formal academic prose with zero invented buzzwords.

### 2. Route Terms by Importance (Three-Tier Concept Routing) & Put the Glossary at the End
- Never stop at bare literal translation (like `命名实体识别（NER）`). Route every unfamiliar term into **optional side term** (short plain gloss + `可按需查阅，不影响主线学习`), **main-spine core term** (plain intuition + explicit citation/source/section reference), or **forward-referenced upcoming term** (1-line painless role + "no need to memorize yet" + link to upcoming chapter).
- Expand each abbreviation **once** on its first appearance in body prose, then use bare abbreviations or short Chinese names afterward.
- Place the full lookup table in `## 附录：术语速查` at the end of the document.
- Keep sentences short and readable (one idea per sentence, no nested parentheses).

### 3. Lead with Intuition, Concrete Illustrations & Tiered Formula Teaching
- Before any complex mechanism, spatial/game/physical scene, or formula, give a 2–3 sentence **10-second intuition** plus a real **local SVG/PNG illustration or architecture diagram** (stored in sibling `assets/`)—never make readers imagine a visual scene from prose alone. Use compact Mermaid/ASCII only for lightweight logical loops.
- Apply full **Four-Question** teaching + 2-case contrasting hand calculation **only to the 1–2 core formulas**; explain secondary/bridge equations in 2–3 plain sentences + 1 concrete number.
- Keep Markdown syntax **100% universally portable**: never nest tables (`> | ... |`) or display math (`> $$...$$`) inside blockquotes, and never rely on Typora-proprietary syntax (`[TOC]`, `==highlight==`, `^sup^`, `~sub~`).
- Keep prose focused on concepts, intuition, and decisions—do NOT dump function-by-function code specs into Markdown.

### 4. Close Cleanly According to Doc Type
- For **`report`**: add a compact **Causal Metric-to-Mechanism Attribution Table**, honest trade-offs/boundaries, and a short **Module-Level Code Navigation Index**, followed by `## 附录：术语速查`.
- For **`tutorial`**: add a crisp summary / next-step prompt (code index only if tied to a repo), followed by `## 附录：术语速查`.

### 5. Put Code Explanations Where They Belong: Modular + Line-by-Line Source Comments
- Follow [references/code_annotation_standard.md](references/code_annotation_standard.md) inside the actual `.py` / source files: file-level problem & algorithm overview + modular section headers + line-by-line `【语法】/【释义】/【原理】` comments, verified with `py_compile` + AST equivalence (zero logic change).

### 6. Build Performance-First, `DESIGN.md`-Driven Demos & Run Pre-Delivery Gates
- Default directly to **Gemini × Linear Hairline Editorial** (`references/design_md_standard.md`, zero Liquid Glass by default), codify it in project-root `DESIGN.md`, and follow [references/adaptive_html_pattern.md](references/adaptive_html_pattern.md) for any HTML demo (only discuss alternative `VoltAgent/awesome-design-md` paradigms when the project has other specific needs; performance optimization is mandatory: GPU-composited animations, bounded blur layers, zero layout thrashing, and `prefers-reduced-motion` support).
- Run `doc_audit.py` (`audit-md --doc-type tutorial|report --strict-jargon --strict-portability --check-depth`, `audit-code`, `audit-html`) and fix all issues until `passed: true`.

## CLI Reference

### `audit-md`
Audits a Markdown document for first-occurrence abbreviation expansion, redundant repetition warnings, readability (nested parentheses & >160-char sentences), appendix glossary positioning, unexplained jargon, portability, and doc-type-tailored depth:
- `--output <path>` (**required**): Output JSON report path.
- `--doc-type {auto,tutorial,report}` (optional, default `auto`): Select depth checklist tailored to beginner tutorials vs. experiment/academic reports.
- `--terms <path>` (optional): JSON list of extra abbreviations to enforce.
- `--strict-jargon` (optional): Fail if unexplained high-risk Chinese jargon warnings exist.
- `--strict-portability` (optional): Fail if non-portable Markdown patterns exist (blockquote-nested tables `> | ... |`, blockquote-nested `$$`, Typora-proprietary `[TOC]` / `==...==` / `^sup^` / `~sub~`, or non-standard `\(...\)` / `\[...\]`).
- `--strict-readability` (optional): Fail if readability warnings exist (nested parentheses or sentences exceeding 160 non-whitespace characters).
- `--strict-visuals` (optional): Fail if the document embeds zero image references (`![alt](path)`). Note: broken local image links and invalid local SVGs (bad XML or missing `viewBox`) **always** fail `audit-md`.
- `--check-depth` (optional): Verify doc-type-specific structure (`tutorial`: problem hook, intuition/diagram, counterfactual why, numeric walkthrough for display math; `report`: problem/summary, method, counterfactual why, boundary/attribution, concise code index).

### `audit-code`
Audits a Python source file for syntax validity (`py_compile`), module-level architectural docstring, modular section headers (in real `#` comments via `tokenize`), and line-by-line tri-partite explanatory comment coverage (`--min-comment-ratio`, default `0.15`).
- `--output <path>` (**required**): Output JSON report path.

### `audit-html`
Audits a standalone HTML demo for dual-theme tokens, performance-first guardrails (GPU-composited `@keyframes`, bounded `backdrop-filter`, offline self-contained assets, `prefers-reduced-motion`), SVG `viewBox`, DOM/handler integrity, and `node --check` JS syntax.
- `--output <path>` (**required**): Output JSON report path.

## Troubleshooting

- **False positive on an abbreviation inside a paper title or code**: Wrap literal identifiers/commands in backticks `` `...` `` or math in `$...$`; `audit-md` skips fenced code blocks, display math `$$...$$`, inline code, and inline math.
- **Redundant expansion warning (`redundant_expansion_warnings`)**: Remove repeated parenthetical expansions after the first occurrence; keep only bare abbreviations or short Chinese names in later paragraphs.
- **Document feels bloated or starts abruptly**: Switch to `tutorial` or `report` mode explicitly, lead with the 3-step hook and a 10-second intuition diagram, restrict full Four-Question blocks to the 1–2 core formulas, and move code details into source comments using [references/code_annotation_standard.md](references/code_annotation_standard.md).
- **SVG text overlapping when bars are narrow**: Move value labels above bars with alternating offsets or tooltips and enforce minimum bar spacing inside `viewBox`.
