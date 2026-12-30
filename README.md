# tech-orator

一个面向科研教程、实验阶段报告、演说型技术文档、机理优先 PPT、精注源码工程与交互式原理演示的 **Agent Skill**，重点解决四类高频痛点：
1. **模板堆砌与阅读打断**：开篇 25 行术语墙劝退、每段机械复读长英文括号、同一件事车轱辘重复三四遍。
2. **主线涣散、突兀切入**：没有具体问题钩子和 10 秒直觉图解，读者通篇不知道“为什么要看这个”。
3. **文档与代码职责倒置**：在 Markdown 文档里硬塞大篇幅代码走查，而真正的代码文件里反而注释寥寥。
4. **演示网页粗糙**：套用扁平廉价的 AI 卡片模板、SVG 文字重叠或越界、暗色硬编码、缺少状态边界校验与运行时测试。

## 核心设计哲学（v5.2：读者优先 + 图文并茂 + 概念三级分流 + 文档分流 + 术语后置）

1. **三步钩子开篇与零车轱辘重复**：先摆具体失败场景或反直觉问题，再用 1 句话点明本文解决什么、1 句话给出核心思路。同一个痛点或方法改动只在最合适的位置讲透一次，严禁在多个模板块里连续重复。
2. **按文档类型分流（`tutorial` vs `report`）**：
   - **`tutorial`（初学者教程 / 自学笔记 / 配套扫盲文档）**：问题驱动 + 10 秒直觉与流程图先行 + 渐进例子与生动类比；去掉形式化的周期横幅、证据边界声明和顶部术语墙。
   - **`report`（阶段实验报告 / 正式学术汇报）**：结论摘要先行 + 单次方法对照表 + 因果归因与诚实边界；保持朴实正规的学术文风，去掉重复的保姆级复读。
3. **代码解释转嫁到源码（模块化 + 逐行“语法 / 释义 / 原理”三合一注释）**：遵循 `references/code_annotation_standard.md`，把对代码本身的讲解完整下沉到源码中，并以抽象语法树等价校验确保注释过程零逻辑改动、零回归。
4. **概念三级分流、无痛过渡与术语表后置**：字面翻译（如 `命名实体识别（NER）`）不等于读者看懂。**旁支/非主线词**须补大白话并标注“可按需查阅，不影响主线学习”；**主线核心词**须配 1 句直觉与显式引用标注（论文、源码或章节链接）；**后续预告词**须做无痛过渡并指路后章。每个缩写仅在正文首出展开一次，完整术语表统一后置到文末 `## 附录：术语速查`，并严格保持短句无嵌套括号。
5. **图文并茂、拒绝对画面与架构空想（Visual Grounding）**：凡涉及具体空间/游戏/物理场景（如打砖块弹道、机械手动作）、多模块算法/系统架构或关键定量对比图，**必须在文档同级 `assets/` 目录配真实矢量 SVG / PNG 图**（`viewBox` 必填、浅色卡片底板兼顾深浅双主题、零文字重叠），不让读者靠纯文字脑补；轻量 3–5 步逻辑流配合 Mermaid。
6. **分层公式教学（核心主公式四问法 vs 辅助公式轻讲）**：每篇只对真正支撑结论的 **1–2 条核心主公式**使用完整“四问法”（零幽灵符号、反面推演、解决问题、生活类比 + 两组对比手算）；次要过渡公式用 2–3 句大白话 + 1 个小数字快速带过。
7. **默认采用 Gemini × Linear 发丝线编辑风 `DESIGN.md` 规范 + 性能优先前提（有其他需求再讨论）**：新建 PPT、学术图表或交互式 HTML 演示时，默认直接采用 **`Gemini × Linear Hairline Editorial`**（源自 `VoltAgent/awesome-design-md`：暖白画布 `#FAF9F6`、辅助面 `#F0F4F9`、柔天蓝光晕 `#D3E3FD`、Gemini 蓝 `#1A73E8`、Linear `1px` 发丝线 `#E3E5E8`、`LXGW WenKai Screen` 正文 + 紧字距标题、`booktabs` 三线表、仅在悬浮导航胶囊/抽屉使用局部高斯模糊、**默认禁用 Liquid Glass**），并落地项目根目录 `DESIGN.md`；**仅当项目有特殊品牌或风格需求时再与用户讨论其他设计范式**。前端性能优化为强制前提：仅使用 GPU 合成属性动画、控制模糊层数量、禁止布局抖动、离线自包含零外链阻塞，并支持浅/深双主题与减弱动态降级。
8. **自动化 + 真机运行时质检门禁**：零依赖 `scripts/doc_audit.py` 一体化支持 `audit-md`（首出展开 + 重复展开告警 + 可读性告警 + 本地配图存在性与 SVG `viewBox` 校验 + `--strict-visuals` + 附录位置识别 + `--doc-type tutorial|report` 深度检查 + 可移植性检查）、`audit-code`（源码语法 + 模块化与真实注释中的三合一注释密度检查）与 `audit-html`（自适应双主题 + 性能优先门禁 + DOM/JS 语法检查）。
9. **算法机制导向与抽象分层组会 PPT 编写哲学**：遵循 `references/mechanism_first_ppt_philosophy.md`——组会/学术 PPT **只展示抽象算法、架构/流程图、研究方向与目标及相关核心图表**，严禁堆砌过多过细的底层实现与工程细节；具体原理拆解、参数溯源、易混辨析与答辩追问准备一律放入**配套扫盲文档**，让汇报人先彻底搞懂自己的研究。
10. **全局零回归编程、Git 治理与中国境内镜像优先下载准则**：遵循 `references/engineering_and_git_guardrails.md`——零回归验证、匿名邮箱与敏感文件拦截、`pre-commit -> GitHub PR Squash & Merge` 保护 `main` 分支、中国境内高速镜像优先（非镜像海外源前先向用户确认）。
11. **通用兼容 Markdown 与禁止非常规嵌套准则**：文档编写禁止使用引用嵌套表格（`> | ... |`）与引用嵌套块级公式（`> $$...$$`），禁用 Typora 私有扩展语法（`[TOC]`、`==高亮==`、`^上标^`、`~下标~`），统一使用最普适的 CommonMark + GFM + 标准 LaTeX 语法。
12. **正规学术汇报与禁造词准则（仅限学术汇报，不约束学习文档）**：仅针对面向导师、组会或评审的正式学术汇报材料，**严禁杜撰“高大上”的自编词汇、花哨框架名或空泛 AI 包装套话**，须采用正规、朴实、客观的学术写作风格，严格区分公认协议/领域标准术语与自身算法设计；**不约束**零基础入门教程、自学专题、学习笔记与互动教学演示等学习文档。
13. **智能体问答/任务文档沉淀与分类落位铁律**：所有实质性智能体问答与任务（除极简一次性确认外）**必须产出独立文档或汇总至已有相关文档**；文档存放与代码同样分门别类、**禁止随地乱放**，找不到合适目录时**必须新建分类文件夹**并同步上级 `README.md` 索引；每次落盘前必检两问——**能不能放在这？要不要新建目录？**

## 目录结构

```text
tech-orator/
├── SKILL.md                                    # Agent Skill 主指令文件（v5 读者优先规范）
├── plugin.json                                 # Antigravity 全局 Plugin 清单（供全项目自动加载常驻规则）
├── rules/
│   └── AGENTS.md                               # 全局常驻触发规则（随仓库同步更新）
├── README.md                                   # 仓库说明
├── .gitignore
├── scripts/
│   ├── doc_audit.py                            # 零依赖质检 CLI（audit-md / audit-code / audit-html）
│   └── install_git_guardrails.py               # 一键安装匿名邮箱、敏感文件拦截与 main 保护钩子
├── tests/
│   └── test_doc_audit.py                       # 零依赖 unittest 回归测试套件
└── references/
    ├── writing_templates.md                    # v5 读者优先与分流写作模板
    ├── code_annotation_standard.md             # 源码“模块化 + 逐行语法/释义/原理”注释规范
    ├── adaptive_html_pattern.md                # 基于 DESIGN.md 的性能优先交互 HTML 演示规范
    ├── design_md_standard.md                   # 融合 VoltAgent/awesome-design-md 的 DESIGN.md 规范
    ├── mechanism_first_ppt_philosophy.md       # 算法机制导向与抽象分层组会 PPT 编写哲学
    └── engineering_and_git_guardrails.md       # 零回归编程 + Git 治理 + 镜像优先 + 文档沉淀落位准则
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

# 4. 审计 Markdown 文档（按 tutorial / report 分流：首出展开 + 重复/可读性告警 + 配图校验 + 可移植性 + 深度检查）
python scripts/doc_audit.py audit-md path/to/doc.md --doc-type tutorial --strict-jargon --strict-portability --strict-visuals --check-depth --output audit_md.json

# 5. 审计源码模块化与逐行“语法/释义/原理”注释质量
python scripts/doc_audit.py audit-code path/to/module.py --output audit_code.json

# 6. 审计交互 HTML 演示页（自适应主题 + 性能优先门禁 + DOM/JS 语法）
python scripts/doc_audit.py audit-html path/to/demo.html --output audit_html.json
```
