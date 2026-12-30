# Performance-First Tactile HTML Pattern (`DESIGN.md`-Driven)

Every standalone interactive principle demo or presentation in `tech-orator` defaults to the **Gemini × Linear Hairline Editorial** `DESIGN.md` visual system (per [design_md_standard.md](design_md_standard.md) — warm off-white `#FAF9F6` canvas, cool-warm `#F0F4F9` shell, soft sky-blue glow `#D3E3FD`, `1px` `#E3E5E8` hairlines, `LXGW WenKai Screen` prose, localized Gaussian-blur floating pill dock, and **strictly zero Liquid Glass by default**), paired with Light/Dark dual themes, bug-free simulation engineering, and **strict performance optimization as a non-negotiable prerequisite**. Only discuss alternative [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) paradigms (or Liquid Glass) when a project explicitly needs a different aesthetic.

---

## 0. Mandatory Performance-First Prerequisite（性能优先前置铁律）

Visual craft MUST never degrade frame rate, responsiveness, or battery life. Every HTML deliverable MUST satisfy these performance constraints:

1. **GPU-Composited Animations Only**: Animate **only** `transform` and `opacity` (never animate `width`, `height`, `top`, `left`, `margin`, `padding`, or `box-shadow` continuously). Use `will-change: transform` sparingly only on actively moving elements and release or avoid it on static cards.
2. **Bounded Blur & Liquid Glass Budget**: Whether using Gaussian blur (`backdrop-filter: blur(...)`) or Liquid Glass specular/refraction layers, restrict translucent backdrop effects to **small, bounded floating controls/pills or a few hero surfaces** (typically `<= 4–6` simultaneous blurred surfaces in viewport, blur radius `<= 24px`). Never apply `backdrop-filter` or heavy SVG `feDisplacementMap`/`feTurbulence` filters to large full-screen scrolling containers or dozens of repeated list cards.
3. **Zero Layout Thrashing & Batched Rendering**: Never interleave DOM reads (`getBoundingClientRect`, `offsetWidth`) and DOM writes inside loops or `scroll`/`resize` handlers. Batch simulation frame updates via `requestAnimationFrame`, throttle resize listeners, and avoid `document.body`-wide reflows during ticks.
4. **Offscreen & Long-Document Optimization**: Apply `content-visibility: auto` + `contain-intrinsic-size` on heavy offscreen sections/tables, keep inline `<svg>` node counts lean, and disable decorative ambient noise/blur layers cleanly on `@media (prefers-reduced-motion: reduce)` or small mobile viewports when needed to preserve 60fps (`<= 16.6ms` per frame).

---

## 1. Visual Philosophy: Four Coordinated Layers (Performance-Bounded Material Expression)

Reject flat generic SaaS cards and dark-only neon themes. Combine the user-chosen `DESIGN.md` palette/surface language across four coordinated layers while keeping GPU compositing fast:

1. **Depth Plane（深层背板, `z-index: 0`）**:
   - Fixed full-viewport backdrop with subtle coordinate grid lines (`--bg-grid-line`) or warm/airy ambient glow drawn strictly from the project `DESIGN.md`.
   - Oversized quiet engineering watermark typography (`depth-watermark`, `font-family: var(--font-mono)`, `opacity ~0.04`).
   - Optional lightweight static SVG fractal-noise overlay (`frosted-grain-overlay`) imparting matte paper/stone grain (never animate SVG noise filters continuously).
2. **Material Hierarchy: Matte Hairline + Localized Gaussian Blur (Zero Liquid Glass by Default)**:
   - Use **pure elevated hairline surfaces** (`--surface-card`, `--surface-elevated`, `1px solid var(--border-subtle)`) for cards and figures, and **localized Gaussian blur** (`backdrop-filter: blur(20px–24px)`) strictly on floating navigation pills/docks/drawers—always respecting the **Section 0 bounded layer budget (`<= 4` active blurred surfaces)**. Liquid Glass specular/refraction layers are disabled by default and used only if a project explicitly overrides `DESIGN.md` after user discussion.
3. **Positive vs. Negative Depth Differentiation（重量与正负深度分化）**:
   - **Floating Gaussian-Blur Pill / Dock（悬浮高斯模糊导航栏）**: Uses `backdrop-filter: blur(22px–24px)` with `white-space: nowrap` single-row desktop geometry; collapses cleanly at `max-width: 980px`.
   - **Elevated Hairline Content Surfaces（发丝线质感内容面板）**: Sit cleanly above the backdrop with generous whitespace and WCAG AA >= 4.5:1 text contrast.
   - **Milled Recessed Tracks（铣削内凹槽，负深度）**: Progress tracks, segmented-control wells, and inputs use sunken `--surface-recessed` + `--recess-inner-shadow` for unmistakable tactile affordance.
4. **Spring Tactile Micro-Switches（物理微动开关手感）**:
   - Use `--ease-spring: cubic-bezier(0.34, 1.56, 0.64, 1)` for subtle hover lift (`translateY(-1.5px)`) and tactile press-down (`translateY(1px) scale(0.98)` switching to `--recess-inner-shadow`).
   - Respect `@media (prefers-reduced-motion: reduce)` by disabling ambient animations and spring bounce.

---

## 2. Default `DESIGN.md` Color System (`Gemini × Linear Hairline Editorial`)

Apply the **Gemini × Linear Hairline Editorial** palette from [design_md_standard.md](design_md_standard.md) by default—only discuss alternative [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) systems when a project has special brand, domain, or aesthetic needs:

1. **Apply default automatically**: Codify exact Light & Dark tokens (Section 3) in project-root `DESIGN.md`, then map them cleanly onto semantic CSS custom properties (`--bg-page`, `--bg-shell`, `--surface-card`, `--surface-elevated`, `--surface-blur`, `--surface-recessed`, `--border-subtle`, `--text-main`, `--text-sub`, `--accent-main`, `--accent-glow`).
2. **Override only on explicit project need**: If the user asks for another paradigm (e.g., Anthropic warm editorial parchment, pure Linear monochrome, Vercel Swiss contrast, Stripe airy clarity, or Liquid Glass), discuss options first and update `DESIGN.md` before coding.
3. **Contrast & theme integrity**: Always verify body text contrast (WCAG AA >= 4.5:1) in both Light and Dark modes and never let hardcoded dark hex values leak into JS renderers.

---

## 3. Dual-Theme Palette Tokens (Default: Gemini Warm Off-White + Soft Sky-Blue Glow)

Support **both** `prefers-color-scheme` auto-detection and a manual switcher (`[data-theme="light"]` / `[data-theme="dark"]` persisted in `localStorage`, initialized synchronously in `<head>` before body paint):

```css
:root {
  color-scheme: light dark;
  --bg-page: #FAF9F6;
  --bg-shell: #F0F4F9;
  --bg-grid-line: rgba(26, 115, 232, 0.04);
  --bg-watermark: rgba(31, 31, 31, 0.035);

  --surface-blur: rgba(255, 255, 255, 0.80);
  --surface-card: #FFFFFF;
  --surface-elevated: #FFFFFF;
  --surface-recessed: #EEF3FA;
  --border-subtle: #E3E5E8;

  --shadow-card: 0 8px 26px -14px rgba(15, 23, 42, 0.10), 0 1px 2px rgba(15, 23, 42, 0.04);
  --shadow-float: 0 14px 36px -12px rgba(26, 115, 232, 0.18), 0 2px 8px rgba(15, 23, 42, 0.06);
  --recess-inner-shadow:
    inset 1.5px 2px 6px rgba(15, 23, 42, 0.08),
    inset -1px -1px 2px rgba(255, 255, 255, 0.85);

  --text-main: #1F1F1F;
  --text-sub: #444746;
  --text-muted: #6E7275;
  --accent-main: #1A73E8;
  --accent-deep: #0B57D0;
  --accent-soft: #EDF4FF;
  --accent-glow: rgba(168, 199, 250, 0.34);
  --ease-spring: cubic-bezier(0.34, 1.56, 0.64, 1);
}

@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) { /* mirror [data-theme="dark"] */ }
}
[data-theme="dark"] {
  --bg-page: #131314;
  --bg-shell: #1E1F20;
  --bg-grid-line: rgba(168, 199, 250, 0.04);
  --bg-watermark: rgba(227, 227, 227, 0.035);

  --surface-blur: rgba(30, 31, 32, 0.82);
  --surface-card: #1E1F20;
  --surface-elevated: #282A2C;
  --surface-recessed: #131314;
  --border-subtle: rgba(227, 227, 227, 0.12);

  --shadow-card: 0 12px 30px -14px rgba(0, 0, 0, 0.55), 0 1px 3px rgba(0, 0, 0, 0.32);
  --shadow-float: 0 16px 40px -12px rgba(0, 0, 0, 0.65), 0 0 0 1px rgba(138, 180, 248, 0.22);
  --recess-inner-shadow:
    inset 2px 3px 8px rgba(0, 0, 0, 0.60),
    inset -1px -1px 2px rgba(255, 255, 255, 0.05);

  --text-main: #E3E3E3;
  --text-sub: #C4C7C5;
  --text-muted: #9AA0A6;
  --accent-main: #8AB4F8;
  --accent-deep: #A8C7FA;
  --accent-soft: rgba(138, 180, 248, 0.14);
  --accent-glow: rgba(138, 180, 248, 0.16);
}
```

---

## 4. Navigation & Simulation Console Architecture

Instead of dumping sliders and prose into plain 2-column boxes, structure rich interactive demos using:
- **Left Floating Quartz Sidebar** (`aside.floating-sidebar`): Module groups (`概念精讲` / `交互仿真实验室` / `对比评估`) + collapsible glossary trigger + theme switcher pill.
- **Top View Header Strip** (`view-header-strip`): Page `<h1>` + concise subtitle on the left, **milled segmented pill switcher** (`subtab-segmented-control`) on the right.
- **Interactive Simulation Deck** (`sim-action-bar` + `conveyor-box` + `engine-deck`):
  - Action controls with `▶ 自动推演 / ⏸ 暂停`, `+ 单步`, `↺ 重置`, `0.5x / 1x / 2x` speed pills in a recessed well, and step badge (`step-badge`).
  - Interactive clickable track / slots (`stream-block`, `flow-rail`) or synchronized SVG/Canvas stage.
  - Numeric discipline: apply `font-variant-numeric: tabular-nums` to all live readouts, counters, and badges.

---

## 5. Bug-Free Engineering & Pre-Delivery Verification

1. **Zero External Runtime Failures**: Never depend on `cdn.tailwindcss.com`. Self-contain all CSS.
2. **State & Timer Integrity**: Single source of truth `state` object; always `clearInterval` before starting/resetting timers; clamp coupled slider bounds (`qMinus < qPlus`, `wMin <= w <= wMax`); guard all divisions (`Math.max(1, ...)`).
3. **Collision-Free SVG/Canvas**: Never cram long Chinese labels inside narrow bars; read theme colors via `getComputedStyle(document.documentElement)` and repaint on theme/OS `matchMedia` change; never measure `clientWidth` inside hidden `display: none` tabs (use fixed logical `viewBox`).
4. **Automated + Browser Gate**:
   - Run `python scripts/doc_audit.py audit-html <file>.html --output audit_html.json` (must pass `node --check`, zero missing IDs/handlers, Gaussian blur + recessed tactile depth + adaptive theme checks, `tabular-nums`, `reduced-motion`, zero hardcoded dark hex in JS).
   - When `chrome-devtools` MCP is available, inspect desktop (`1280×800`) and mobile (`390×844`) viewports, test every tab/button/slider/theme switch, verify smooth 60fps interaction (check performance trace / absence of layout-thrashing long frames), and confirm zero `console.error` or horizontal overflow.
