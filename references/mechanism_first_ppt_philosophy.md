# Mechanism-First Technical & Research PPT Philosophy

## Core Principle

A technical or research presentation must focus **exclusively on the core problem and core method** — making the **mechanism and algorithm crystal clear**. **Never turn a method talk into a bloated system/engineering walkthrough.**

## Non-Negotiable Rules

1. **Problem + Method First, Zero System Bloat**:
   - Lead immediately with *what breaks in existing SOTA* (backed by one concrete failure example) and *how the proposed mechanism solves it*.
   - **Strictly omit** multi-slide system architecture diagrams, directory trees, API/CRUD endpoints, config parsers, deployment topologies, and boilerplate engineering details unless the paper's sole contribution is systems infrastructure.
2. **Explain Mechanism & Algorithm Visually**:
   - Every algorithm slide should pair a **clean visual diagram or step-by-step flow** with **one crisp mathematical intuition** (never raw wall-of-text derivations or dense code dumps).
   - Anchor abstract formulas with a concrete 2–3 line micro-example showing *exact input -> mechanism action -> exact output*.
3. **One Claim Per Slide & Scannable Rhythm**:
   - Slide title = complete takeaway claim (e.g., *"Scope-Closure Rescues Provisos Under 55% Compression"*), not a vague label (*"Method"* or *"Experiments"*).
   - Keep bullets concise (<= 3–4 short points per visual zone, <= 18–22 words/chars per line) with generous whitespace and high visual contrast.
4. **Evidence Must Directly Answer the Core Claim**:
   - Show only the 1–2 primary comparison charts/tables + ablations that prove each algorithmic component matters.
   - Include at least one concrete **Before vs. After Case Study** comparing baseline failure against the proposed mechanism's rescue.
5. **Group-Meeting PPT Abstraction vs. Companion Study Guide Split（组会 PPT 抽象分层与配套扫盲文档分离铁律）**:
   - **On-Slide PPT Scope（上台 PPT 只展示宏观主线与关键图表）**: Group-meeting and academic PPT decks MUST show **ONLY** abstract algorithms, architecture/flow diagrams, research direction/goals, and core result charts/tables.
   - **Strictly Forbidden on Group-Meeting Slides（严禁搬上组会 PPT）**: Overly granular implementation details, exhaustive hyperparameter/variable tables, raw code snippets, full algebraic derivation walls, edge-case engineering minutiae, or fine-grained internal debugging logs.
   - **Mandatory Companion Study Guide（具体内容一律下沉到配套扫盲文档）**: Put ALL concrete explanations—line-by-line mechanism intuition, symbol-by-symbol formula derivations, contrasting numerical hand calculations, exact parameter provenance, confusion-prevention tables, honest limitations, and advisor Q&A prep—into a **companion study guide（配套扫盲/学习文档）** so the presenter genuinely understands every detail of their own research *before* stepping up to speak.

| Content Category | Group-Meeting PPT Slides | Companion Study Guide（配套扫盲文档） |
|---|---|---|
| Research direction, goals & stage positioning | YES — crisp 1-claim takeaway + roadmap diagram | YES — expanded context & bridge across stages |
| Abstract algorithm & architecture/flow diagrams | YES — clean block/flow diagram + core intuition | YES — step-by-step walkthrough & edge-case behavior |
| Core result charts & primary comparison tables | YES — key trends, main numbers, honest boundary note | YES — full breakdown, attribution & statistical caveats |
| Granular formulas, symbol lists & hand calculations | NO — at most 1 concise conceptual equation | YES — full Four-Question teaching & 2-case arithmetic |
| Implementation details, parameter provenance & Q&A prep | NO — never clutter slides | YES — exact source refs, trade-offs & advisor follow-ups |

6. **Formal Academic Tone & Zero Invented Buzzwords (Academic Reports/Decks Only)**:
   - Applies strictly to formal academic presentations (advisor briefings, group meetings, milestone/defense decks); does **not** restrict vivid analogies or informal pedagogical phrasing in beginner study docs or teaching notes.
   - Never coin flashy, pretentious self-invented labels or empty AI packaging phrases (e.g., `"风险预算编排"`, `"确定性硬掩码"`, `"赋能"`, `"抓手"`, `"多维闭环"`). Use established domain/protocol terminology only for standard concepts, and state your own algorithm mechanisms and constraints directly in plain, objective academic wording.

## Recommended 8-Slide Research Deck Blueprint

1. **Cover**: Title, 1-sentence core contribution, venue/project context.
2. **Core Problem & SOTA Gap**: Why existing SOTA fails on the target scenario (with 1 concrete failure instance).
3. **Key Insight & Unified Abstraction**: High-level visual diagram connecting the core mechanism components.
4. **Algorithm Mechanism — Stage 1**: Visual flow + core intuition / formula for Module 1.
5. **Algorithm Mechanism — Stage 2**: Visual flow + coupled constraint / optimization for Module 2.
6. **Main Experimental Evidence**: Primary comparison chart + ablation table proving each mechanism's gain.
7. **End-to-End Impact & Case Study**: Downstream accuracy/failure-rate reduction + concrete rescued example.
8. **Summary & Future Trajectory**: 3-point mechanism takeaway + cross-domain generalization path.
