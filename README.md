# tech-orator

一个面向科研教程、实验阶段报告、演说型技术文档、机理优先 PPT、精注源码工程与交互式原理演示的 **Agent Skill**，彻底解决四类高频痛点：
1. **术语难懂**：只甩专业名词或英文缩写不解释、公式直接跳步、易混尺度未澄清。
2. **主线涣散、突兀切入**：报告一上来不知所云地切入某个局部模块开始讲，读者通篇不知道“我们到底在解决什么大问题、整体用什么方法解决、这一节在全局里起什么作用”。
3. **文档与代码职责倒置**：在 Markdown 文档里花大篇幅硬塞代码片段、函数签名表和逐行变量走查，导致文档晦涩冗长，而真正的代码文件里反而注释寥寥。
4. **演示网页粗糙**：套用扁平廉价的 AI 卡片模板、SVG 文字重叠或越界、暗色硬编码、缺少状态边界校验与运行时测试。

## 核心设计哲学（v4：主线贯穿 + 拒绝机械注释 + 四问讲透法 + 源码精注分离）

1. **全文主线贯穿（我们在解决什么？用什么方法解决？）**：严禁一上来空降技术细节！任何阶段报告或技术文档开篇必先锚定**全局科研目标 → 上一阶段遗留卡点 → 本阶段核心问题与抽象解法**，各小节之间以因果承接推进，文末回收主线并自然衔接下一阶段。
2. **文档回归“演说、知识与抽象算法思想”**：Markdown 文档的核心使命是像优秀技术演说一样讲透科学原理、物理直觉、抽象算法思想、公式本质与实验现象背后的因果规律，**不再用大篇幅代码讲解淹没正文**，文末只保留精炼的模块级源码导航索引。
3. **代码解释转嫁到源码（模块化 + 逐行“语法 / 释义 / 原理”三合一注释）**：遵循 `references/code_annotation_standard.md`，把对代码本身的讲解完整下沉到源码中——每个文件具备全景导读与模块横幅，关键语句配备**【语法】+【释义】+【原理】**三合一注释，并以抽象语法树（AST）等价校验确保注释过程零逻辑改动、零回归。
4. **拒绝机械注释，彻底落实零前置假设**：文首附集中术语对照表，正文中**每一段话、独立列表条目与表格行**首次出现专业缩写时均按 `缩写（英文全称，中文译名）` 展开；**严禁只给机械括号翻译或一句口号了事**，凡出现公式、复合表达式、统计检验或非日常中文概念，必须结合功能解释与生活类比让零基础读者一听就懂。
5. **公式“四问讲透法” + 易混边界显式纠偏**：每条核心公式与方法机制必须讲清**① 它是什么与零幽灵符号（全量交代所有中间量与单位）→ ② 为什么这么设计 & 反面推演（不这么做或参数走极端会怎样崩）→ ③ 解决什么具体痛点 → ④ 对比数值手算 + 一句生动类比**；用不等式链与多维对照表主动区分易混尺度。
6. **基于 `VoltAgent/awesome-design-md` 的 `DESIGN.md` 设计驱动 + 性能优先前提（支持液态玻璃与高斯模糊按需选用）**：不再预设硬编码配色方案，也不再引入多审美技能混编冲突；每当新建 PPT、学术图表或交互式 HTML 演示时，**先主动询问用户选用 `awesome-design-md` 中的哪套设计语言与配色**（如 Gemini、Anthropic、Linear、Vercel、Stripe、Notion 等），落地项目根目录 `DESIGN.md`。材质上按 `DESIGN.md` 自由选用高斯模糊悬浮栏（`backdrop-filter: blur(...)`）、哑光质感或**液态玻璃（Liquid Glass）**，并把**前端性能优化作为所有设计的强制前提**（仅使用 GPU 合成属性动画、严格控制模糊/折射层数量与渲染面积避免掉帧、禁止布局抖动、长页面按需启用 `content-visibility: auto`、离线自包含零外链阻塞、浅/深双主题与减弱动态降级）。
7. **自动化 + 真机运行时质检门禁**：零依赖 `scripts/doc_audit.py` 一体化支持 `audit-md`（术语 + 高危词 + 可移植性 + v4 主线与深度检查）、`audit-code`（源码语法 + 模块化与真实注释中的三合一注释密度检查）与 `audit-html`（自适应双主题 + 性能优先门禁 + DOM/JS 语法检查）。
8. **算法机制导向 PPT 编写哲学**：遵循 `references/mechanism_first_ppt_philosophy.md`——只展示核心问题与核心方法，讲明白机制与算法，严禁堆砌系统工程细节。
9. **全局零回归编程、Git 治理与中国境内镜像优先下载准则**：遵循 `references/engineering_and_git_guardrails.md`——零回归验证、匿名邮箱与敏感文件拦截、`pre-commit -> GitHub PR Squash & Merge` 保护 `main` 分支、中国境内高速镜像优先（非镜像海外源前先向用户确认）。
10. **通用兼容 Markdown 与禁止非常规嵌套准则**：文档编写禁止使用“引用嵌套表格（`> | ... |`）”、“引用嵌套块级公式（`> $$...$$`）”等非常规或脆弱嵌套写法，表格与块级公式一律放在独立顶层块中；所有公式与特殊格式统一采用最普适的标准 CommonMark + GFM + 标准 LaTeX（`$...$` 与独立行 `$$...$$`）写法，禁用 Typora 等软件自定义扩展语法（如 `[TOC]`、`==高亮==`、`^上标^`、`~下标~`），确保各大主流编辑器都能稳定正确渲染。
11. **正规学术汇报与禁造词准则（仅限学术汇报，不约束学习文档）**：仅针对面向导师、组会或评审的正式学术汇报材料（含月报、双周汇报、科研总结、学术/组会 PPT 与讲稿、正式计划汇报等），**严禁杜撰“高大上”的自编词汇、花哨框架名或空泛 AI 包装套话**，须采用正规、朴实、客观的学术写作风格，严格区分公认协议/领域标准术语与自身算法设计（直接用平实语言说明做法、输入输出与边界）；**不约束**零基础入门教程、自学专题、学习笔记与互动教学演示等学习文档，学习文档仍可自由使用生动类比与通俗命名。

## 目录结构

```text
tech-orator/
├── SKILL.md                                    # Agent Skill 主指令文件（v4 全面规范）
├── plugin.json                                 # Antigravity 全局 Plugin 清单（供全项目自动加载常驻规则）
├── rules/
│   └── AGENTS.md                               # 全局常驻触发规则（随仓库同步更新）
├── README.md                                   # 仓库说明
├── .gitignore
├── scripts/
│   ├── doc_audit.py                            # 零依赖质检 CLI（audit-md / audit-code / audit-html）
│   └── install_git_guardrails.py               # 一键安装匿名邮箱、敏感文件拦截与 main 保护钩子
└── references/
    ├── writing_templates.md                    # v3 六大演说型文档模板
    ├── code_annotation_standard.md             # 源码“模块化 + 逐行语法/释义/原理”注释规范
    ├── adaptive_html_pattern.md                # 基于 DESIGN.md 的性能优先交互 HTML 演示规范（支持高斯模糊/哑光/液态玻璃按需选用）
    ├── design_md_standard.md                   # 融合 VoltAgent/awesome-design-md 的项目级 DESIGN.md 九段式设计系统规范
    ├── mechanism_first_ppt_philosophy.md       # 算法机制导向科研/技术 PPT 编写哲学
    └── engineering_and_git_guardrails.md       # 零回归编程 + 全局 Git 治理 + 中国境内镜像优先准则
```

## 快速安装与使用

```bash
# 1. 全局安装 Skill
git clone https://github.com/fakerUNcode/tech-orator.git ~/.gemini/config/skills/tech-orator

# 2. 挂载为全局 Plugin（让所有项目自动加载 rules/AGENTS.md，且与 Skill 共享同一仓库同步更新）
# Windows (cmd / PowerShell):
cmd /c mklink /J "%USERPROFILE%\.gemini\config\plugins\tech-orator" "%USERPROFILE%\.gemini\config\skills\tech-orator"
# macOS / Linux:
ln -s ~/.gemini/config/skills/tech-orator ~/.gemini/config/plugins/tech-orator

# 3. 同步更新（一次 pull 同时更新 SKILL.md、references 与全局常驻 rules/AGENTS.md）
git -C ~/.gemini/config/skills/tech-orator pull --ff-only

# 1. 审计演说型 Markdown 文档（术语展开 + 高危词 + 可移植性 + v4 主线与深度检查）
python scripts/doc_audit.py audit-md path/to/doc.md --strict-jargon --strict-portability --check-depth --output audit_md.json

# 2. 审计源码模块化与逐行“语法/释义/原理”注释质量
python scripts/doc_audit.py audit-code path/to/module.py --output audit_code.json

# 3. 审计交互 HTML 演示页（自适应主题 + 性能与质感检查 + JS 语法）
python scripts/doc_audit.py audit-html path/to/demo.html --output audit_html.json
```
