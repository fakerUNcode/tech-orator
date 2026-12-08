# DESIGN.md Design-System Standard (Integrated from VoltAgent/awesome-design-md)

Adapted from [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) (Google Stitch `DESIGN.md` format) and paired with `tech-orator`'s **Performance-First Tactile UI Standards** (supporting matte/hairline surfaces, Gaussian blur floating controls, or Liquid Glass as chosen by the user).

---

## 1. Mandatory User Selection Workflow (No Hardcoded Default Palette)

Never silently impose a hardcoded color scheme on a new visual project. Whenever a task involves building or redesigning a PPT deck, figure suite, or interactive HTML demo:

1. **Ask the user first**: Offer 2–3 curated design systems from [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) (e.g., *Gemini — warm off-white chat shell, floating prompt pill, soft sky-blue glow*; *Anthropic / Claude — warm editorial sans-into-serif*; *Linear — crisp hairline technical precision*; *Vercel — Swiss grid high-contrast*; *Stripe / Notion — airy layered clarity*) or a custom hybrid.
2. **Codify in `DESIGN.md`**: Write the chosen design system into project-root `DESIGN.md` before writing visual code so HTML, PDF, PPTX, and Matplotlib generators (as well as standalone research/industrial diagram tools like `diagram-design` or `archify`) share a single source of truth.
3. **Material Freedom Under Performance-First Guardrails**: Allow localized **Gaussian blur (`backdrop-filter: blur(...)`)**, matte/hairline elevated surfaces, positive/negative recessed depth, and **Liquid Glass** translucent refraction where appropriate to the chosen `DESIGN.md`, alongside Light/Dark dual-theme support. **Performance optimization is mandatory**: keep blur/refraction layers bounded, animate only GPU-composited `transform`/`opacity`, prevent layout thrashing, and sustain smooth 60fps interaction across desktop and mobile.

---

## 2. Purpose: `AGENTS.md` vs. `DESIGN.md`

| File | Primary Reader | Contract Defined |
| :--- | :--- | :--- |
| `AGENTS.md` | Coding & workflow agents | How to build, test, audit, and govern the repository |
| `DESIGN.md` | Design, PPT & UI agents | How every visual deliverable (interactive HTML, slide decks, figures, reports) must look and feel |

---

## 3. Canonical `DESIGN.md` Structure (YAML Tokens + 9 Sections)

Every `DESIGN.md` MUST begin with a compact **YAML frontmatter** declaring concrete design tokens (`colors`, `typography`, `radius`, `spacing`, `elevation`), followed by **9 structured Markdown sections**:

1. **Overview / Visual Theme & Atmosphere**: Core visual mood, reference `awesome-design-md` system(s), information density, and editorial voice.
2. **Color Palette & Semantic Roles**: Exact hex codes and functional roles drawn from the user-selected design system (Canvas, Surface, Accent, Glow/Tint, Hairline Borders, Ink hierarchy, and Light/Dark adaptation).
3. **Typography Rules**: Font family stacks (CJK reading voice such as `LXGW WenKai Screen` for editorial prose/reports, crisp display sans for titles, monospace with `tabular-nums` for counters/code) and an explicit scale hierarchy table.
4. **Component Stylings**: Exact geometry and states for core components—cards/surfaces, floating pills, academic three-line `booktabs` tables, Gaussian-blur docks, recessed milled controls, quotes, and clickable links.
5. **Layout Principles**: Spacing scale, 16:9 slide margins, asymmetric editorial covers, hairline dividers, generous whitespace discipline, and figure aspect-ratio preservation.
6. **Depth, Elevation & Performance Budget**: Layered Depth Plane, subtle ambient glow or matte paper grain, elevated crisp surfaces (`--shadow-card`), floating Gaussian-blur controls (`backdrop-filter: blur(20px–24px)`) or **Liquid Glass** translucent accents when specified, and negative milled recessed tracks (`--recess-inner-shadow`)—all constrained by a strict GPU compositing & 60fps performance budget.
7. **Do's and Don'ts**: Explicit guardrails preventing AI styling drift and performance regressions (no emojis in academic chrome, no raw LaTeX/Markdown leakage, no unbounded nested blur/SVG filters inside scroll containers, no layout-thrashing animations).
8. **Responsive & Print Behavior**: Breakpoints for interactive viewports AND deterministic `@media print` rules so interactive HTML presentations export cleanly to 16:9 PDF with zero overflow.
9. **Agent Prompt Guide**: Concise execution directives telling coding/design agents which CSS custom properties, PPTX RGB constants, and Matplotlib tokens to consume verbatim from `DESIGN.md`.
