# Visual Craft 10-Skill Orchestrator（十维视觉质感技能集成与智能组合编排规范）

This reference integrates **10 high-impact visual design, motion, diagramming, and prototyping Agent Skills** into `tech-orator`, enabling deterministic **scenario-driven skill combination routing** with dual-mode execution (**External Installed Skill Delegation** + **Built-in Distilled Craft Fallback**) and strict adherence to `tech-orator`'s `DESIGN.md` and material guardrails.

---

## 1. Canonical 10-Skill Registry（十项视觉技能规范清单与别名映射）

All 10 skills are organized into 5 functional clusters. Common voice-transcription / shorthand aliases are mapped explicitly so natural-language requests always resolve accurately.

| # | Canonical Slug | Display Name | Common Aliases / ASR Variants | Cluster | Upstream Reference | Core Strength |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `hallmark` | **Hallmark** | `hallmark` | 去 AI 味 & 整体质感 | `Nutlope/hallmark` | Anti-AI-slop structural variety, curated theme grammar, 4-verb workflow (`build` / `audit` / `redesign` / `study`), and strict slop-test gates |
| 2 | `taste-skill` | **Taste Skill** | `task skill`, `taste` | 去 AI 味 & 整体质感 | `Leonxlnx/taste-skill` | Art direction, visual hierarchy, focal guidance, disciplined whitespace, editorial composition, and browser preflight critique |
| 3 | `ui-ux-pro-max` | **UI/UX Pro Max** | `uI,uX pro max`, `uiux pro max` | 去 AI 味 & 整体质感 | `nextlevelbuilder/ui-ux-pro-max-skill` | Multi-stack & industry-aware design intelligence (color systems, font pairings, UI styles, chart selection, and interaction standards) |
| 4 | `scroll-world` | **Scroll World** | `Score word`, `scroll world` | 交互动效 & 沉浸体验 | `oso95/scroll-world` | Scroll-scrubbed fly-through 3D diorama/camera-dive landing pages, narrative story beats, and seamless clip/frame transition engine |
| 5 | `frontend-slides` | **Frontend Slides** | `fronted sliders`, `html slides` | 交互动效 & 沉浸体验 | `zarazhangrui/frontend-slides` | Self-contained HTML presentation decks with editorial typography, smooth slide transitions, keyboard nav, and print-to-PDF support |
| 6 | `jakub-skill` | **Jakub Skill** | `jacobs skill`, `make-interfaces-feel-better` | 细节打磨 | `jakubkrehel/skills` | Design engineering micro-craft: optical alignment, kerning/type scale, layered hairline shadows, tactile spring curves, and micro-interactions |
| 7 | `diagram-design` | **Diagram Design** | `diagram design` | 图表 & 可视化 | `cathrynlavery/diagram-design` | Publication-grade editorial HTML/SVG diagrams and data visualizations in self-contained files (replacing crude Mermaid/ASCII boxes) |
| 8 | `archify` | **Archify** | `archive`, `archify` | 图表 & 可视化 | `tt-a1i/archify` | Turning abstract ideas, codebases, and complex business logic into clickable, explorable interactive architecture & flow maps |
| 9 | `ai-website-cloner` | **AI Website Cloner** | `ai website color`, `website-color`, `dembrandt` | 配色 & 原型 | `JCodesMore/ai-website-cloner-template` | URL reconnaissance via browser/MCP to extract computed palettes, typography, spacing, and visual DNA into reusable tokens |
| 10 | `stitch-skills` | **Google Stitch Skills** | `谷歌官方设计技能库`, `SD/CM/CP`, `Stitch MCP` | 配色 & 原型 | `google-labs-code/stitch-skills` | Google Labs official design skill library paired with Stitch MCP for rapid high-fidelity UI prototypes and `DESIGN.md` / `SITE.md` sync |

---

## 2. Four-Stage Visual Pipeline & Combo Cap Rule（四阶段编排流水线与组合上限原则）

Never activate all 10 skills simultaneously—blindly stacking conflicting aesthetics produces "style soup" and wastes context budget. Every visual task MUST select **2 to 4 synergistic skills** across up to four pipeline stages:

1. **Stage A — Palette & Aesthetic Anchor（配色与设计系统锚定，选 1 项）**
   - User-chosen `VoltAgent/awesome-design-md` palette (mandatory default ask), OR
   - `ai-website-cloner` (when user supplies a reference URL), OR
   - `ui-ux-pro-max` (when matching a specific industry + tech stack), OR
   - `stitch-skills` (when prototyping via Stitch MCP + `DESIGN.md`).
2. **Stage B — Composition & Anti-Slop Spine（构图引导与去 AI 味骨架，选 1 项）**
   - `taste-skill` (new build needing strong visual guidance, whitespace rhythm, and editorial hierarchy), OR
   - `hallmark` (eliminating generic AI card templates, enforcing structural variety, or running `audit` / `redesign`).
3. **Stage C — Format Specialist Engine（交付形态专项引擎，按需选 1–2 项）**
   - Interactive HTML presentation deck → `frontend-slides` (+ `diagram-design` for crisp figures).
   - Publication-grade static/data figures → `diagram-design`.
   - Clickable business-logic / codebase architecture explorer → `archify`.
   - 3D cinematic fly-through landing page → `scroll-world`.
   - Rapid multi-screen high-fidelity UI prototype → `stitch-skills`.
   - Interactive scientific/algorithm simulation lab → `tech-orator` `adaptive_html_pattern.md` + `frontend-design` (+ `diagram-design`).
4. **Stage D — Micro-Craft Polish & Quality Gate（微交互打磨与门禁验收，必选 1 项）**
   - `jakub-skill` for typography/spacing/shadow/micro-interaction refinement, paired with `hallmark` (`audit` checklist), `scripts/doc_audit.py audit-html`, and `chrome-devtools` MCP runtime checks.

---

## 3. Intelligent Scenario-to-Skill-Combo Routing Matrix（智能场景路由组合矩阵）

Before generating visual artifacts, classify the user's scenario (or run `python scripts/select_visual_skills.py --task "<description>"`) and activate the matched combo:

| Scenario ID | User Scenario（使用场景） | Primary Combo（主组合，2–4 项） | Optional Add-on（按需增强） | Pipeline Execution Order（执行顺序） |
| :--- | :--- | :--- | :--- | :--- |
| `interactive-demo` | 科研/算法交互式原理演示页（Standalone HTML Lab） | `taste-skill` + `ui-ux-pro-max` + `diagram-design` + `jakub-skill` | `hallmark` (终审去 AI 味) | `DESIGN.md` → `taste-skill` 构图 → `adaptive_html_pattern` + `diagram-design` 图表 → `jakub-skill` 精修 → `doc_audit.py` |
| `html-slides` | 科研汇报 / 技术分享 HTML 演示稿（Web PPT） | `frontend-slides` + `diagram-design` + `taste-skill` + `jakub-skill` | `hallmark` (版式去重) | `mechanism_first_ppt_philosophy` 提纲 → `DESIGN.md` → `frontend-slides` 骨架 → `diagram-design` 机理图 → `jakub-skill` 动效与字阶 |
| `editorial-diagram` | 出版级学术图表 / 专业数据可视化（HTML/SVG） | `diagram-design` + `ui-ux-pro-max` + `taste-skill` | `jakub-skill` (悬停提示) | `ui-ux-pro-max` 图表选型与配色 → `taste-skill` 视觉层级 → `diagram-design` 单文件 HTML/SVG 输出 |
| `interactive-architecture` | 复杂业务逻辑 / 代码库 / 系统架构可交互图谱 | `archify` + `diagram-design` + `jakub-skill` | `taste-skill` (信息密度) | `archify` 节点拓扑与交互钻取 → `diagram-design` 出版级图形语法 → `jakub-skill` 焦点高亮与面板过渡 |
| `scroll-3d-landing` | 品牌/产品/开源项目 3D 飞行运镜沉浸落地页 | `scroll-world` + `taste-skill` + `hallmark` + `jakub-skill` | `ai-website-cloner` (参考站配色) | `taste-skill` 叙事节奏 → `scroll-world` 分镜与滚动引擎 → `hallmark` 去模板校验 → `jakub-skill` 滚动微交互 |
| `url-color-clone` | 输入标杆网址分析/复现配色与视觉基因 | `ai-website-cloner` + `hallmark` + `jakub-skill` | `taste-skill` (二次重构) | `ai-website-cloner`（经 `chrome-devtools` MCP 抓取计算样式）→ 沉淀 `DESIGN.md` → `hallmark` 结构落地 → `jakub-skill` 细节还原 |
| `rapid-prototype` | 配合 Stitch MCP 快速输出高保真可交互原型 | `stitch-skills` + `ui-ux-pro-max` + `hallmark` + `jakub-skill` | `taste-skill` (首屏张力) | `stitch-skills` 生成原型与 `DESIGN.md` → `ui-ux-pro-max` 补全组件/交互规范 → `hallmark` 去 AI 味审查 → `jakub-skill` 细节抛光 |
| `full-design-system` | 多技术栈 Web/App 完整 UI/UX 设计系统搭建 | `ui-ux-pro-max` + `taste-skill` + `hallmark` + `jakub-skill` | `stitch-skills` (同步 `DESIGN.md`) | `ui-ux-pro-max` 行业+技术栈检索 → `DESIGN.md` → `taste-skill` 布局规则 → `hallmark` 门禁 + `jakub-skill` 微交互 Token |
| `de-slop-polish` | 既有粗糙页面/Demo 去 AI 味翻新与耐看度提升 | `hallmark` + `taste-skill` + `jakub-skill` | `ui-ux-pro-max` (重配字体/色板) | `hallmark` `audit` 诊断痛点 → `taste-skill` 重塑视觉引导 → `hallmark` `redesign` 重构 → `jakub-skill` 字体/间距/阴影微调 |
| `doc-plus-visuals` | 演说型技术文档 + 配套高颜值可视化图谱/演示 | `diagram-design` + `archify` + `taste-skill` | `frontend-slides` (配套汇报稿) | 通用兼容 Markdown 正文 → `diagram-design` 静态出版级机理图 → `archify` 复杂逻辑交互附件 → `doc_audit.py` 全量审计 |

---

## 4. Dual-Mode Execution Protocol（外置协同 + 内置精炼双模式）

Whenever a scenario selects a skill combo, execute in **Priority Order**:

1. **Mode A — External Installed Skill Delegation（外置原生技能优先）**:
   - Check if the skill is installed locally under `~/.gemini/config/skills/<slug>/SKILL.md` or `<workspace>/.agents/skills/<slug>/SKILL.md` (or check the output of `python scripts/select_visual_skills.py --check-installed`).
   - If installed, **read the upstream `SKILL.md` directly** and execute its full instructions/scripts/databases in the exact pipeline stage assigned above, while enforcing Section 6 `tech-orator` guardrails.
   - For `stitch-skills`, if a Stitch MCP server is connected in Antigravity, invoke its MCP tools directly; otherwise generate a Stitch-compatible `DESIGN.md` + `SITE.md` and self-contained HTML prototype.
2. **Mode B — Built-in Distilled Craft Fallback（离线内置工艺兜底）**:
   - If an upstream skill repository has not yet been installed locally, **do not fail or block**. Immediately apply its distilled craft checklist in Section 5 below so the user still gets the full visual uplift out of the box.
   - Never silently download or clone external repositories without explicit user consent (per `references/engineering_and_git_guardrails.md`).

---

## 5. Distilled Craft Checklists for All 10 Skills（十项技能内置核心工艺准则）

### 5.1 Hallmark (`hallmark`) — Anti-AI-Slop & Structural Variety
- **Four-Verb Discipline**: Explicitly separate `study` (analyze domain visual language), `build` (structure-first implementation), `audit` (score existing UI against slop anti-patterns), and `redesign` (surgical structural upgrade).
- **Slop-Test Gate (Hard Bans)**:
  - Reject cookie-cutter 3-column symmetric icon cards with identical border-radius and generic purple/blue linear gradients.
  - Reject repetitive centered hero + pill badge + 2 CTA buttons + 3-card feature grid + testimonial wall templates.
  - Reject decorative ALL-CAPS eyebrow spam, `01 / 02 / 03` numbering on non-sequential content, and generic `Inter` + default gray shadow sameness.
- **Structural Variety**: Vary section rhythms (asymmetric 60/40 editorial split, full-bleed stage, hairline tabular matrix, sticky narrative rail) tailored to the actual subject matter.

### 5.2 Taste Skill (`taste-skill`) — Visual Guidance & Editorial Composition
- **Deliberate Focal Hierarchy**: Every viewport must have **one unmistakable primary focal point** (hero equation, live stage, or headline metric), a quiet secondary layer, and subordinate metadata—never five elements shouting at equal visual weight.
- **Whitespace as Architecture**: Treat negative space as structural framing (`>= 30%` breathing room on editorial canvases); tighten spacing inside related groups (`8–12px`) and expand spacing between distinct sections (`48–80px`) to enforce Gestalt proximity.
- **Restraint Palette**: Limit active accent hues to 1 primary accent + 1 muted semantic support color; keep 85%+ of surface area neutral canvas/paper tones.
- **Browser Preflight**: Always visually inspect desktop (`1280×800`) and mobile (`390×844`) viewports via `chrome-devtools` MCP when available to catch awkward wraps, crowding, or alignment drift.

### 5.3 UI/UX Pro Max (`ui-ux-pro-max`) — Cross-Stack Design Intelligence
- **Domain-Matched Tokens**: Choose palette temperature, typography personality, density, and chart types based on domain (e.g., research/editorial → warm neutral paper + crisp serif/sans contrast; dev-tools/systems → high-contrast hairline monochrome + tabular monospace; data-heavy dashboards → colorblind-safe Okabe-Ito / muted categorical scales).
- **Typography Pairing & Scale**: Pair at most 2 intentional font families (Display/Heading + Body, plus Monospace for data/code) with a consistent modular ratio (e.g., `1.25` Major Third) and `line-height: 1.55–1.7` for body prose (`<= 75ch` measure).
- **Stack & Accessibility Discipline**: Output idiomatic tokens for the target stack (pure self-contained CSS variables for `tech-orator` demos, or Tailwind/React/Vue tokens when building apps); enforce WCAG AA contrast (`>= 4.5:1` body, `>= 3:1` large UI), keyboard focus rings, and `prefers-reduced-motion`.

### 5.4 Scroll World (`scroll-world`) — Cinematic 3D Fly-Through & Scrollytelling
- **Story-Beat Choreography**: Break the narrative into 4–7 concrete visual chapters (Opening Horizon → Core Tension → Mechanism Dive → Proof Point → Resolution) before coding.
- **Smooth Scroll-Scrub Engine**: Map normalized scroll progress (`0.0 → 1.0`) with damped interpolation (`lerp`) to drive camera depth, parallax layers, SVG morphing, Canvas/WebGL camera splines, or pre-rendered frame sequences (`requestAnimationFrame` decoupled from `scroll` events).
- **Seam-Free Transitions & Performance**: Ensure boundary-frame continuity between chapters; preload critical first-fold assets, throttle offscreen renders, and provide a graceful static/reduced-motion fallback (`prefers-reduced-motion: reduce`) so content remains 100% readable without motion sickness.

### 5.5 Frontend Slides (`frontend-slides`) — Pro-Typography Animated HTML Decks
- **Strict 16:9 Stage Discipline**: Lock slides to crisp `16:9` aspect framing with safe inner margins, zero vertical scrollbars inside slides, and deterministic `@media print` page-break rules for 1-click PDF export.
- **Coordinated Navigation & Rhythm**: Provide keyboard (`ArrowLeft`/`ArrowRight`/`Space`/`Home`/`End`), touch swipe, subtle progress indicator, and overview grid (`G` key); use restrained, purposeful slide transitions (`opacity` + short `12–18px` translate, `280–420ms` cubic-bezier) rather than distracting spin/zoom gimmicks.
- **Coupled with `tech-orator` Mechanism-First Rule**: Enforce `references/mechanism_first_ppt_philosophy.md`—every slide title states a complete takeaway claim, <= 3–4 short points per zone, and mechanism diagrams replace walls of text.

### 5.6 Jakub Skill (`jakub-skill`) — Micro-Craft & Tactile Interface Polish
- **Optical Precision**: Align icons and text optically (not just mathematically), apply negative tracking (`-0.02em` to `-0.03em`) to large display headlines, and enforce `font-variant-numeric: tabular-nums` on every counter, timer, badge, and table column.
- **Layered Hairline Shadows**: Replace muddy single-pass `box-shadow` with crisp multi-layer elevation (e.g., `0 1px 2px` contact shadow + `0 8px 24px -12px` ambient lift + `1px` subtle hairline ring) that adapts cleanly between Light and Dark themes.
- **Physical Micro-Interactions**: Give interactive controls tactile press feedback (`active: scale(0.98)`), smooth focus transitions, subtle hover elevation (`translateY(-1px)`), and spring/deceleration easing (`cubic-bezier(0.22, 1, 0.36, 1)` or `var(--ease-spring)`). Eliminate layout shift on state changes (reserve badge/button widths).

### 5.7 Diagram Design (`diagram-design`) — Publication-Grade Editorial HTML/SVG
- **Editorial SVG Over Raw Mermaid**: For high-stakes architecture, algorithm flows, and data charts, build clean self-contained HTML + inline `<svg viewBox="...">` with explicit typography, balanced node padding, orthogonal/smooth Bezier connectors, and semantic color encoding.
- **Zero-Overlap Geometry**: Explicitly calculate coordinate grids, node bounding boxes, label margins, and arrow endpoints; place value labels cleanly outside narrow bars/nodes; wrap multi-line `<tspan>` labels cleanly without clipping.
- **Print & Theme Fidelity**: Use semantic CSS variables inside SVG (`var(--text-main)`, `var(--border-subtle)`, `var(--accent-main)`) so every figure automatically adapts to Light/Dark themes and remains razor-sharp at any zoom level.

### 5.8 Archify (`archify`) — Interactive Business Logic & Architecture Maps
- **Explorable Node-Edge Topology**: Turn complex business flows, state machines, and codebases into interactive canvases where users can click any node/edge to inspect its input contract, mechanism role, failure boundary, and source file link.
- **Progressive Disclosure & Filtering**: Provide layer toggles (e.g., Data Flow / Control Flow / Failure Recovery), step-by-step path playback ("trace a request"), zoom/pan/reset controls, and a synced inspector drawer—preventing visual overload on large graphs.
- **Direct Code/Doc Traceability**: Bind abstract nodes to concise module/file anchors so readers bridge architectural intuition directly to implementation without dumping raw code into prose.

### 5.9 AI Website Cloner (`ai-website-cloner`) — URL Color & Visual DNA Extraction
- **Computed-Style Reconnaissance**: When the user provides a reference URL, inspect it via `chrome-devtools` MCP (`evaluate_script` / `get_css_styles` / `take_screenshot`) or browser inspection to harvest **actual computed tokens** (background/surface/text/accent hexes, font families, type scale, border radii, hairline border opacity, shadow layers) instead of guessing by eye.
- **Token Distillation into `DESIGN.md`**: Normalize harvested tokens into semantic Light/Dark CSS custom properties inside project-root `DESIGN.md` with WCAG contrast verification—reproducing the visual craftsmanship and palette harmony while replacing 100% of copy/assets with the user's own domain content.

### 5.10 Google Stitch Skills (`stitch-skills`) — Official Prototyping & `DESIGN.md` Sync
- **Stitch MCP Synergy**: When Stitch MCP is available, drive rapid screen exploration, variant generation, and design-token export directly through Stitch tools, keeping `DESIGN.md` (design tokens + 9 canonical sections) and `SITE.md` (sitemap + user journeys) as the single source of truth.
- **Seamless Code Handoff**: Translate Stitch prototypes into clean semantic HTML/CSS or target framework components without brittle absolute-positioned export clutter, then pass through `hallmark` + `jakub-skill` before delivery.

---

## 6. Conflict Resolution & Non-Negotiable `tech-orator` Guardrails（冲突仲裁与铁律优先级）

Whenever any external visual skill conflicts with `tech-orator` core standards, **`tech-orator` guardrails ALWAYS take precedence**:

1. **User-Selected Aesthetic First（先问配色再动工）**: Unless the user explicitly supplied a target URL (`ai-website-cloner`) or named a specific design system, ALWAYS ask which `VoltAgent/awesome-design-md` palette/style they prefer before coding visual deliverables, and codify it in project-root `DESIGN.md`.
2. **Strict No-Liquid-Glass Override（严禁液态玻璃覆盖规则）**: Even if `ui-ux-pro-max` or external templates propose Glassmorphism 2.0 / Liquid Glass / wet specular refraction, **override it immediately**: keep localized **Gaussian blur (`backdrop-filter: blur(18px–28px)`)** exclusively on floating docks/rails/pills, paired with crisp **matte/hairline surfaces**, recessed tactile tracks, and Light/Dark dual themes.
3. **Mechanism-First PPT Override（机理优先 PPT 规则）**: When using `frontend-slides`, enforce `references/mechanism_first_ppt_philosophy.md`—focus strictly on core problem, core mechanism, and primary evidence with zero engineering bloat.
4. **Offline Self-Contained & Runtime Audit（离线自包含与质检门禁）**: Keep standalone demos/diagrams/decks zero-CDN self-contained; run `python scripts/doc_audit.py audit-html <file>.html --output audit_html.json` and live `chrome-devtools` MCP inspection before delivery.
5. **No Silent External Downloads（禁止未经确认拉取外置仓库）**: Installing upstream GitHub skill packages (`npx skills add ...` or `git clone`) MUST follow `references/engineering_and_git_guardrails.md`—explicitly state source, estimated size, and target directory and obtain user confirmation first.
