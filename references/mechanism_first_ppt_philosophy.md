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

## Recommended 8-Slide Research Deck Blueprint

1. **Cover**: Title, 1-sentence core contribution, venue/project context.
2. **Core Problem & SOTA Gap**: Why existing SOTA fails on the target scenario (with 1 concrete failure instance).
3. **Key Insight & Unified Abstraction**: High-level visual diagram connecting the core mechanism components.
4. **Algorithm Mechanism — Stage 1**: Visual flow + core intuition / formula for Module 1.
5. **Algorithm Mechanism — Stage 2**: Visual flow + coupled constraint / optimization for Module 2.
6. **Main Experimental Evidence**: Primary comparison chart + ablation table proving each mechanism's gain.
7. **End-to-End Impact & Case Study**: Downstream accuracy/failure-rate reduction + concrete rescued example.
8. **Summary & Future Trajectory**: 3-point mechanism takeaway + cross-domain generalization path.

---

## Visual Execution Synergy (HTML Presentation Decks)

When delivering a talk as an interactive HTML slide deck, pair this philosophy with the **`html-slides` combo** in [visual_skills_orchestrator.md](visual_skills_orchestrator.md): `frontend-slides` (16:9 keyboard/print slide architecture) + `diagram-design` (publication-grade inline SVG mechanism figures) + `taste-skill` (whitespace & focal hierarchy) + `jakub-skill` (typography kerning & restrained transitions)—while strictly preserving the Mechanism-First rule above.
