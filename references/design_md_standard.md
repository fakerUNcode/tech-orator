# DESIGN.md Design-System Standard (Integrated from VoltAgent/awesome-design-md)

Adapted from [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) (Google Stitch `DESIGN.md` format) and paired with `tech-orator`'s **Performance-First Tactile UI Standards**.

---

## 1. Default Design System: Gemini × Linear Hairline Editorial (Discuss Alternatives Only When Needed)

**`tech-orator` adopts the `Gemini × Linear Hairline Editorial` paradigm as its default visual standard** for all PPT decks, interactive HTML demos, academic figures, and visual reports. It fuses **Google Gemini** (*warm off-white canvas `#FAF9F6`, cool-warm secondary shell `#F0F4F9`, soft sky-blue ambient glow `#D3E3FD`/`#A8C7FA`, floating Gaussian-blur pill dock*) with **Linear** (`1px` hairline precision `#E3E5E8`) and **academic publication typography** (`LXGW WenKai Screen` prose + negative-tracking display headings + `Consolas` `tabular-nums`).

1. **Use Default Directly**: When creating a new visual project without special aesthetic instructions, **apply `Gemini × Linear Hairline Editorial` directly** and codify it in project-root `DESIGN.md` without asking the user every time.
2. **Discuss Alternatives Only When Needed**: Only discuss alternative [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) systems (e.g., *Anthropic / Claude*, pure *Linear*, *Vercel*, *Stripe*, *Notion*, or *Liquid Glass*) when a project has explicit brand, domain, or aesthetic requirements, or when the user asks for another paradigm.
3. **Material Guardrail (Zero Liquid Glass by Default)**: Retain **localized Gaussian blur (`backdrop-filter: blur(20px–24px)`)** strictly on floating navigation pills, docks, sidebars, or drawers (`<= 4` simultaneous blurred surfaces in viewport), paired with pure elevated hairline cards (`1px solid #E3E5E8`) and milled recessed controls (`#EEF3FA` + `--recess-inner-shadow`). **Liquid Glass is strictly banned in the default paradigm** (only permitted when a project explicitly overrides `DESIGN.md` after user discussion).
4. **Performance-First Prerequisite**: Animate only GPU-composited `transform`/`opacity`, prevent layout thrashing, apply `content-visibility: auto` on heavy sections, keep assets offline self-contained (zero blocking external CDNs), respect `prefers-reduced-motion`, and sustain smooth 60fps across desktop and mobile.

### Canonical Default Token Spec (YAML)

```yaml
colors:
  light:
    canvas_warm: "#FAF9F6"
    shell_cool: "#F0F4F9"
    surface_pure: "#FFFFFF"
    surface_blur: "rgba(255, 255, 255, 0.82)"
    recessed: "#EEF3FA"
    accent_primary: "#1A73E8"
    accent_deep: "#0B57D0"
    accent_sky_soft: "#A8C7FA"
    accent_sky_wash: "#D3E3FD"
    accent_tint: "#EDF4FF"
    hairline: "#E3E5E8"
    hairline_sky: "rgba(26, 115, 232, 0.22)"
    ink_primary: "#1F1F1F"
    ink_secondary: "#444746"
    ink_muted: "#6E7275"
  dark:
    canvas_warm: "#131314"
    shell_cool: "#1E1F20"
    surface_pure: "#282A2C"
    surface_blur: "rgba(30, 31, 32, 0.84)"
    recessed: "#131314"
    accent_primary: "#8AB4F8"
    accent_deep: "#A8C7FA"
    accent_sky_soft: "#669DF6"
    accent_sky_wash: "rgba(138, 180, 248, 0.16)"
    accent_tint: "rgba(138, 180, 248, 0.12)"
    hairline: "rgba(227, 227, 227, 0.12)"
    hairline_sky: "rgba(138, 180, 248, 0.28)"
    ink_primary: "#E3E3E3"
    ink_secondary: "#C4C7C5"
    ink_muted: "#9AA0A6"

typography:
  cjk_editorial: '"LXGW WenKai Screen", "LXGW WenKai", "PingFang SC", "Microsoft YaHei", serif'
  display_sans: '"Segoe UI", "Microsoft YaHei", -apple-system, sans-serif'
  math_serif: '"KaTeX_Main", "KaTeX_Math", "Latin Modern Roman", Georgia, serif'
  monospace: '"Consolas", "KaTeX_Typewriter", monospace'
```

Default layout & component signature:
- **Warm Depth Plane**: `#FAF9F6` canvas + subtle upper-right radial sky-blue aura (`#D3E3FD` / `#A8C7FA`) + optional `3.5%–4%` static SVG paper grain.
- **Hairline Cards**: Pure `#FFFFFF` cards with `1px solid #E3E5E8` borders and `12px` radius — zero thick `4px` colored side stripes or heavy dark-block covers.
- **Excerpt / Callout Boxes**: Calm `#F0F4F9` shell with a `2–3px` `#1A73E8` left accent rule.
- **Academic Three-Line Tables (`booktabs`)**: `1.8px` charcoal top/bottom rules, `#F0F4F9` header tint, `1px` midrule, zero vertical gridlines.
- **Presentation Rhythm (16:9)**: Asymmetric `67:33` editorial cover with floating Gemini pill link, airy chapter dividers with muted oversized indices, and balanced `56:44` `split_img` layouts (zero full-image monopolies).

---

## 2. Purpose: `AGENTS.md` vs. `DESIGN.md`

| File | Primary Reader | Contract Defined |
| :--- | :--- | :--- |
| `AGENTS.md` | Coding & workflow agents | How to build, test, audit, and govern the repository |
| `DESIGN.md` | Design, PPT & UI agents | How every visual deliverable (interactive HTML, slide decks, figures, reports) must look and feel |

---

## 3. Canonical `DESIGN.md` Structure (YAML Tokens + 9 Sections)

Every project `DESIGN.md` MUST begin with a compact **YAML frontmatter** declaring concrete design tokens (`colors`, `typography`, `radius`, `spacing`, `elevation`) — defaulting verbatim to Section 1 unless the project overrides it after user discussion — followed by **9 structured Markdown sections**:

1. **Overview / Visual Theme & Atmosphere**: Core visual mood, reference `awesome-design-md` system(s), information density, and editorial voice.
2. **Color Palette & Semantic Roles**: Exact hex codes and functional roles (Canvas, Shell, Surface, Accent, Glow/Tint, Hairline Borders, Ink hierarchy, and Light/Dark adaptation).
3. **Typography Rules**: Font family stacks (`LXGW WenKai Screen` for CJK editorial prose, negative-tracking display sans `-0.35px` to `-0.8px` for titles, monospace with `tabular-nums` for counters/code) and an explicit scale hierarchy table.
4. **Component Stylings**: Exact geometry and states for core components—hairline cards, floating Gemini pills, excerpt boxes, academic three-line `booktabs` tables, Gaussian-blur docks, recessed milled controls, and clickable links.
5. **Layout Principles**: Spacing scale, 16:9 slide margins, asymmetric editorial covers, hairline dividers, generous whitespace discipline, and figure aspect-ratio preservation.
6. **Depth, Elevation & Performance Budget**: Warm Depth Plane + subtle sky-blue ambient glow/matte grain, elevated hairline surfaces (`--shadow-card`), localized Gaussian-blur floating controls (`backdrop-filter: blur(20px–24px)`), and milled recessed tracks (`--recess-inner-shadow`)—all constrained by a strict GPU compositing & 60fps performance budget (zero Liquid Glass unless explicitly overridden).
7. **Do's and Don'ts**: Explicit guardrails preventing AI styling drift and performance regressions (no Liquid Glass specular rims by default, no thick `4px` colored side stripes, no emojis in academic chrome, no raw LaTeX/Markdown leakage, no unbounded nested blur/SVG filters inside scroll containers, no layout-thrashing animations).
8. **Responsive & Print Behavior**: Breakpoints for interactive viewports AND deterministic `@media print` rules so interactive HTML presentations export cleanly to 16:9 PDF with zero overflow.
9. **Agent Prompt Guide**: Concise execution directives telling coding/design agents which CSS custom properties, PPTX RGB constants, and Matplotlib tokens to consume verbatim from `DESIGN.md`.
