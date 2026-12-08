# Tech Orator Global Always-On Rule

This global plugin rule applies across all Antigravity workspaces on this machine. Whenever a project-local `AGENTS.md` or `GEMINI.md` defines repository-specific constraints (such as heading-length limits, naming conventions, or repo test commands), respect both and keep repo-specific constraints intact.

## Mandatory Skill Activation

Before executing any of the following tasks, ALWAYS read `tech-orator`'s `SKILL.md` (`~/.gemini/config/skills/tech-orator/SKILL.md`) and its relevant `references/*.md` files first:

1. **Technical docs, tutorials, experiment stage reports, or mechanism-first PPT decks**:
   - Follow the **Theme-First Narrative Spine** (Global Goal -> Previous-Stage Gap -> Current Problem & Abstract Method -> Bridge to Next Stage).
   - Keep Markdown focused on principles, abstract algorithms, Four-Question formula teaching (zero ghost symbols, counterfactual why, problem solved, 2-case numerical hand calculation + vivid analogy), and causal metric attribution; do NOT bloat docs with raw code dumps.
   - Maintain **100% universally portable Markdown**: never nest GFM tables (`> | ... |`) or display math (`> $$`) inside blockquotes, and avoid editor-proprietary syntax (`[TOC]`, `==highlight==`, `^sup^`, `~sub~`).
2. **Source code annotation & zero-regression coding**:
   - Put code explanations inside source files (module headers + line-by-line `【语法】/【释义】/【原理】` comments) and verify zero behavioral regression.
3. **Interactive HTML demos, PPT decks, diagrams, landing pages, prototypes & 10-skill visual orchestration (`DESIGN.md`)**:
   - Before authoring visual deliverables, **ask the user which design system and color palette from `VoltAgent/awesome-design-md`** (or reference URL via `ai-website-cloner`) they want to use; do not hardcode a fixed palette.
   - Consult `references/visual_skills_orchestrator.md` (and/or run `scripts/select_visual_skills.py --task "<desc>"`) to **intelligently pick 2–4 synergistic skills** from the 10-skill suite (`hallmark`, `taste-skill`, `ui-ux-pro-max`, `scroll-world`, `frontend-slides`, `jakub-skill`, `diagram-design`, `archify`, `ai-website-cloner`, `stitch-skills`): delegate to installed external `SKILL.md` / Stitch MCP when present, or apply the built-in distilled craft playbook seamlessly.
   - Codify the user-chosen aesthetic in a project-root `DESIGN.md` per `references/design_md_standard.md` (YAML tokens + 9 canonical sections).
   - **Strictly ban Liquid Glass（严禁再使用液态玻璃）**—this overrides any external skill suggestion (such as Glassmorphism 2.0).
   - Retain **Gaussian blur (`backdrop-filter: blur(...)`)** on floating controls/docks paired with crisp matte/hairline surfaces, light/dark dual themes, and offline self-contained quality.
4. **Git governance, non-C-drive dev storage & download/large-file guardrails**:
   - Use anonymous `*@users.noreply.github.com` commit email, never commit secrets, never push directly to `main` (use `pre-commit -> GitHub PR Squash & Merge`).
   - Prefer China mainland mirrors first (`pip`/`uv`/`npm`/`cargo`/HuggingFace/PyTorch); place dev tools & caches on non-C-drive (`D:\office-tools\dev tool` on Windows) rather than polluting `C:`.
   - **Always ask the user before downloading tools/large dependencies or generating large files/artifacts** (state source, estimated size, and target path first).
5. **Pre-delivery audit**:
   - Run `scripts/doc_audit.py` (`audit-md`, `audit-code`, `audit-html`) whenever applicable before finalizing deliverables.
