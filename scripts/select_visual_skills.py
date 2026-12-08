"""
Zero-dependency Visual Craft 10-Skill Orchestrator CLI for `tech-orator`.

Purpose:
  - Maintain the canonical registry of the 10 visual quality enhancement skills
    (including common voice-transcription / shorthand aliases).
  - Intelligently route any Chinese/English task description (or explicit
    scenario ID / reference URL) to an optimal 2-4 skill combination arranged
    in a 4-stage visual pipeline with `tech-orator` guardrail overrides.
  - Detect whether each upstream skill is installed locally (`installed` mode)
    or runs via `tech-orator`'s built-in distilled craft playbook (`builtin-fallback`).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any


# ==============================================================================
# Module 1: Canonical 10-Skill Registry (with ASR & Shorthand Alias Mapping)
# ==============================================================================

SKILLS: dict[str, dict[str, Any]] = {
    "hallmark": {
        "name": "Hallmark",
        "cluster": "去 AI 味 & 整体质感",
        "stage": "B-Composition-AntiSlop",
        "repo": "Nutlope/hallmark",
        "install_hint": "npx skills add Nutlope/hallmark -g",
        "aliases": ["hallmark", "anti-slop", "去ai味", "去模板", "slop"],
        "dir_candidates": ["hallmark"],
        "summary": "反 AI 模板感（Anti-AI-Slop），结构多样性 + 主题语法 + build/audit/redesign/study 四动词门禁",
    },
    "taste-skill": {
        "name": "Taste Skill",
        "cluster": "去 AI 味 & 整体质感",
        "stage": "B-Composition-AntiSlop",
        "repo": "Leonxlnx/taste-skill",
        "install_hint": "npx skills add Leonxlnx/taste-skill -g",
        "aliases": ["taste-skill", "taste skill", "task skill", "视觉引导", "构图"],
        "dir_candidates": ["taste-skill", "taste"],
        "summary": "视觉引导、构图层次、克制留白与艺术指导（Art Direction），全面提升页面高级感",
    },
    "ui-ux-pro-max": {
        "name": "UI/UX Pro Max",
        "cluster": "去 AI 味 & 整体质感",
        "stage": "A-Palette-Anchor",
        "repo": "nextlevelbuilder/ui-ux-pro-max-skill",
        "install_hint": "npx skills add nextlevelbuilder/ui-ux-pro-max-skill -g",
        "aliases": ["ui-ux-pro-max", "ui ux pro max", "ui,ux pro max", "uiux", "设计系统"],
        "dir_candidates": ["ui-ux-pro-max", "ui-ux-pro-max-skill"],
        "summary": "多技术栈与多行业检索式设计智能库：配色体系、字体搭配、图表选型与交互规范",
    },
    "scroll-world": {
        "name": "Scroll World",
        "cluster": "交互动效 & 沉浸体验",
        "stage": "C-Format-Specialist",
        "repo": "oso95/scroll-world",
        "install_hint": "npx skills add oso95/scroll-world -g",
        "aliases": ["scroll-world", "scroll world", "score word", "飞行运镜", "3d网页", "沉浸式滚动", "scrollytelling"],
        "dir_candidates": ["scroll-world", "scrollworld"],
        "summary": "将普通落地页升级为飞行运镜、滚动驱动（Scroll-Scrubbed）的沉浸式 3D 叙事体验",
    },
    "frontend-slides": {
        "name": "Frontend Slides",
        "cluster": "交互动效 & 沉浸体验",
        "stage": "C-Format-Specialist",
        "repo": "zarazhangrui/frontend-slides",
        "install_hint": "npx skills add zarazhangrui/frontend-slides -g",
        "aliases": ["frontend-slides", "frontend slides", "fronted sliders", "html演示", "html ppt", "演示稿"],
        "dir_candidates": ["frontend-slides"],
        "summary": "生成专业排版 + 丝滑动效的自包含 16:9 HTML 演示稿，支持键盘导航与导出 PDF",
    },
    "jakub-skill": {
        "name": "Jakub Skill",
        "cluster": "细节打磨",
        "stage": "D-MicroCraft-Polish",
        "repo": "jakubkrehel/skills",
        "install_hint": "npx skills add jakubkrehel/skills -g",
        "aliases": ["jakub-skill", "jakub skill", "jacobs skill", "make-interfaces-feel-better", "微交互", "细节打磨"],
        "dir_candidates": ["jakub-skill", "make-interfaces-feel-better", "better-interface", "jakubkrehel"],
        "summary": "专注字距字阶、光学间距、多层发丝阴影与微交互动效的精细打磨，让界面更耐看",
    },
    "diagram-design": {
        "name": "Diagram Design",
        "cluster": "图表 & 可视化",
        "stage": "C-Format-Specialist",
        "repo": "cathrynlavery/diagram-design",
        "install_hint": "npx skills add cathrynlavery/diagram-design -g",
        "aliases": ["diagram-design", "diagram design", "svg图表", "出版级图表", "数据可视化"],
        "dir_candidates": ["diagram-design"],
        "summary": "生成出版级编辑美学（Editorial）的单文件 HTML/SVG 图表与专业数据可视化",
    },
    "archify": {
        "name": "Archify",
        "cluster": "图表 & 可视化",
        "stage": "C-Format-Specialist",
        "repo": "tt-a1i/archify",
        "install_hint": "npx skills add tt-a1i/archify -g",
        "aliases": ["archify", "archive", "架构图", "业务逻辑可视化", "交互架构"],
        "dir_candidates": ["archify"],
        "summary": "把抽象想法、代码库和复杂业务逻辑转化为可点击钻取、可交互探索的架构与流程图",
    },
    "ai-website-cloner": {
        "name": "AI Website Cloner",
        "cluster": "配色 & 原型",
        "stage": "A-Palette-Anchor",
        "repo": "JCodesMore/ai-website-cloner-template",
        "install_hint": "npx skills add JCodesMore/ai-website-cloner-template -g",
        "aliases": ["ai-website-cloner", "ai website color", "website-color", "dembrandt", "网址配色", "复现配色"],
        "dir_candidates": ["ai-website-cloner", "ai-website-cloner-template", "dembrandt"],
        "summary": "输入参考网址自动分析实时计算样式，提取并复现配色、字体与视觉基因至 DESIGN.md",
    },
    "stitch-skills": {
        "name": "Google Stitch Skills",
        "cluster": "配色 & 原型",
        "stage": "C-Format-Specialist",
        "repo": "google-labs-code/stitch-skills",
        "install_hint": "npx skills add google-labs-code/stitch-skills -g",
        "aliases": ["stitch-skills", "stitch", "stitch mcp", "sd/cm/cp", "谷歌官方设计技能库", "原型"],
        "dir_candidates": ["stitch-skills", "stitch-design", "design-md"],
        "summary": "Google Labs 官方设计技能库，配合 Stitch MCP 直接输出精美高保真原型并同步 DESIGN.md",
    },
}


# ==============================================================================
# Module 2: Scenario-to-Skill-Combo Routing Matrix
# ==============================================================================

SCENARIOS: dict[str, dict[str, Any]] = {
    "interactive-demo": {
        "label": "科研/算法交互式原理演示页（Standalone HTML Lab）",
        "primary_skills": ["taste-skill", "ui-ux-pro-max", "diagram-design", "jakub-skill"],
        "optional_addon": "hallmark",
        "pipeline": [
            "Stage A: 询问用户选定 awesome-design-md 风格（或由 ui-ux-pro-max 匹配领域色板）并写入 DESIGN.md",
            "Stage B: 应用 taste-skill 确立视觉焦点、留白比例与清晰构图层级",
            "Stage C: 依据 adaptive_html_pattern.md 搭建交互仿真台 + diagram-design 绘制无重叠 SVG 图表",
            "Stage D: 使用 jakub-skill 打磨字距/阴影/微动效，并过 doc_audit.py audit-html 与 chrome-devtools 验收",
        ],
        "keywords": [
            ("演示页", 4), ("交互演示", 5), ("原理演示", 5), ("仿真", 4), ("interactive demo", 5),
            ("simulation", 4), ("lab", 3), ("sandbox", 3), ("算法演示", 5), ("单文件html", 3),
        ],
    },
    "html-slides": {
        "label": "科研汇报 / 技术分享 HTML 演示稿（Mechanism-First Web PPT）",
        "primary_skills": ["frontend-slides", "diagram-design", "taste-skill", "jakub-skill"],
        "optional_addon": "hallmark",
        "pipeline": [
            "Stage A: 按 mechanism_first_ppt_philosophy.md 确定 1-Claim-Per-Slide 机理提纲并定稿 DESIGN.md",
            "Stage B: 应用 taste-skill 规划 16:9 留白与视觉锚点，杜绝文字墙",
            "Stage C: 用 frontend-slides 构建键盘导航/转场/打印导出骨架 + diagram-design 嵌入出版级机理 SVG",
            "Stage D: 用 jakub-skill 微调字阶与切换缓动，确保零纵向滚动条与 16:9 PDF 精准导出",
        ],
        "keywords": [
            ("ppt", 5), ("演示稿", 5), ("幻灯片", 5), ("汇报", 4), ("答辩", 4), ("组会", 4),
            ("slides", 5), ("deck", 5), ("presentation", 5), ("keynote", 4), ("slider", 4), ("sliders", 4),
        ],
    },
    "editorial-diagram": {
        "label": "出版级学术图表 / 专业数据可视化（Editorial HTML/SVG）",
        "primary_skills": ["diagram-design", "ui-ux-pro-max", "taste-skill"],
        "optional_addon": "jakub-skill",
        "pipeline": [
            "Stage A: 用 ui-ux-pro-max 选择色盲友好/出版级配色与最合适的图表类型",
            "Stage B: 用 taste-skill 控制标注层级、对齐基线与呼吸留白",
            "Stage C: 用 diagram-design 输出单文件自包含 HTML/SVG，确保 viewBox 零文字重叠与深浅双主题",
            "Stage D: （可选）用 jakub-skill 补充精致悬停提示（tooltip）与数值 tabular-nums 对齐",
        ],
        "keywords": [
            ("图表", 5), ("可视化", 5), ("数据图", 5), ("svg", 4), ("出版级", 5), ("论文图", 5),
            ("chart", 4), ("diagram", 5), ("plot", 4), ("infographic", 4), ("消融", 3), ("对比图", 4),
        ],
    },
    "interactive-architecture": {
        "label": "复杂业务逻辑 / 代码库 / 系统架构可交互图谱",
        "primary_skills": ["archify", "diagram-design", "jakub-skill"],
        "optional_addon": "taste-skill",
        "pipeline": [
            "Stage A: 梳理系统边界、核心实体、数据流/控制流与异常处理路径",
            "Stage B: 用 archify 构建可点击钻取、分层过滤与路径单步回放的交互式架构画布",
            "Stage C: 用 diagram-design 统一节点几何、正交/贝塞尔连线与出版级图形排版",
            "Stage D: 用 jakub-skill 打磨节点高亮、抽屉面板展开与缩放重置微交互",
        ],
        "keywords": [
            ("业务逻辑", 5), ("架构图", 5), ("系统架构", 5), ("交互图谱", 5), ("代码架构", 5),
            ("流程图", 4), ("状态机", 4), ("拓扑", 4), ("architecture", 5), ("workflow", 3),
            ("business logic", 5), ("archify", 6), ("archive", 3),
        ],
    },
    "scroll-3d-landing": {
        "label": "品牌 / 产品 / 开源项目 3D 飞行运镜沉浸式落地页",
        "primary_skills": ["scroll-world", "taste-skill", "hallmark", "jakub-skill"],
        "optional_addon": "ai-website-cloner",
        "pipeline": [
            "Stage A: 明确品牌色系（DESIGN.md 或参考站提取）与 4–7 幕叙事分镜脚本",
            "Stage B: 用 taste-skill 把握首屏张力与节奏，用 hallmark 排除廉价 SaaS 落地页套路",
            "Stage C: 用 scroll-world 编排滚动驱动（Scroll-Scrubbed）3D 飞行运镜与无缝衔接引擎",
            "Stage D: 用 jakub-skill 精调缓动阻尼、prefers-reduced-motion 降级与首屏性能",
        ],
        "keywords": [
            ("落地页", 5), ("landing page", 5), ("3d", 5), ("飞行运镜", 6), ("运镜", 5),
            ("沉浸式滚动", 6), ("scrollytelling", 6), ("视差", 4), ("官网", 3), ("showcase", 4),
            ("scroll-world", 6), ("score word", 6),
        ],
    },
    "url-color-clone": {
        "label": "输入标杆网址分析与复现配色及设计基因",
        "primary_skills": ["ai-website-cloner", "hallmark", "jakub-skill"],
        "optional_addon": "taste-skill",
        "pipeline": [
            "Stage A: 用 ai-website-cloner（配合 chrome-devtools MCP）抓取目标网址真实计算样式与色板 Token",
            "Stage B: 将提取结果去重归一化并写入项目 DESIGN.md（校验浅/深双主题 WCAG AA 对比度）",
            "Stage C: 用 hallmark 以结构多样性重构页面（保留配色基因，替换 100% 原创内容与语义结构）",
            "Stage D: 用 jakub-skill 还原字距、发丝边框、多层微阴影与交互手感",
        ],
        "keywords": [
            ("网址", 5), ("url", 5), ("复现配色", 6), ("提取配色", 6), ("参考网站", 5),
            ("复刻", 5), ("clone", 5), ("website color", 6), ("网站配色", 6), ("抓取样式", 5),
        ],
    },
    "rapid-prototype": {
        "label": "配合 Stitch MCP 快速输出高保真可交互原型",
        "primary_skills": ["stitch-skills", "ui-ux-pro-max", "hallmark", "jakub-skill"],
        "optional_addon": "taste-skill",
        "pipeline": [
            "Stage A: 用 stitch-skills（若已连 Stitch MCP 则直接调用）产出多页面结构 SITE.md 与 DESIGN.md",
            "Stage B: 用 ui-ux-pro-max 补齐行业组件规范、字体配对与交互状态矩阵",
            "Stage C: 用 hallmark 审查并清理导出代码中的模板化 AI 痕迹",
            "Stage D: 用 jakub-skill 统一微交互反馈、阴影层次与焦点状态后交付",
        ],
        "keywords": [
            ("原型", 6), ("prototype", 6), ("stitch", 6), ("高保真", 5), ("mvp", 4),
            ("wireframe", 4), ("线框图", 4), ("sd/cm/cp", 6), ("谷歌官方", 5), ("页面原型", 6),
        ],
    },
    "full-design-system": {
        "label": "多技术栈 Web / App 完整 UI/UX 设计系统搭建",
        "primary_skills": ["ui-ux-pro-max", "taste-skill", "hallmark", "jakub-skill"],
        "optional_addon": "stitch-skills",
        "pipeline": [
            "Stage A: 用 ui-ux-pro-max 按行业与技术栈生成配色、字体、组件与交互 Token 并沉淀 DESIGN.md",
            "Stage B: 用 taste-skill 设定版式栅格与信息密度标准，用 hallmark 建立反模板验收门禁",
            "Stage C: 落地跨组件一致的语义变量与暗/亮双主题体系",
            "Stage D: 用 jakub-skill 校准微交互缓动、光学对齐与无障碍焦点态",
        ],
        "keywords": [
            ("设计系统", 6), ("design system", 6), ("全栈", 4), ("多技术栈", 5), ("组件库", 5),
            ("react", 3), ("vue", 3), ("nextjs", 3), ("next.js", 3), ("tailwind", 3), ("web应用", 4),
            ("dashboard", 4), ("后台管理", 4), ("saas", 4),
        ],
    },
    "de-slop-polish": {
        "label": "既有粗糙页面 / Demo 去 AI 味翻新与耐看度打磨",
        "primary_skills": ["hallmark", "taste-skill", "jakub-skill"],
        "optional_addon": "ui-ux-pro-max",
        "pipeline": [
            "Stage A: 用 hallmark `audit` 逐项扫描现有界面的 AI 味病灶（廉价渐变、千篇一律卡片、拥挤排版）",
            "Stage B: 用 taste-skill 重构主次视觉焦点、留白韵律与配色克制度",
            "Stage C: 用 hallmark `redesign` 实施结构级重构而非表层换皮",
            "Stage D: 用 jakub-skill 精调字体字距、呼吸间距、多层阴影与微交互后截图前后对比验收",
        ],
        "keywords": [
            ("去ai味", 6), ("ai味", 6), ("太丑", 5), ("翻新", 5), ("重构ui", 5), ("美化", 5),
            ("优化界面", 5), ("质感提升", 5), ("耐看", 5), ("polish", 5), ("redesign", 5),
            ("audit", 4), ("slop", 6), ("微交互", 4), ("细节打磨", 5),
        ],
    },
    "doc-plus-visuals": {
        "label": "演说型技术文档 + 配套高颜值可视化图谱 / 演示",
        "primary_skills": ["diagram-design", "archify", "taste-skill"],
        "optional_addon": "frontend-slides",
        "pipeline": [
            "Stage A: 按 tech-orator 主线演说规范编写 100% 通用兼容 Markdown 正文",
            "Stage B: 用 taste-skill 统筹全文配图视觉风格并同步 DESIGN.md",
            "Stage C: 用 diagram-design 生成静态出版级机理图 + archify 生成复杂逻辑可交互附件页",
            "Stage D: 运行 doc_audit.py audit-md + audit-html 全量门禁验收",
        ],
        "keywords": [
            ("文档配图", 6), ("教程配图", 5), ("阶段报告", 4), ("技术文档", 4), ("研究报告", 4),
            ("文档", 2), ("教程", 2), ("配图", 4),
        ],
    },
}

DEFAULT_GUARDRAILS = [
    "先问风格再写代码：优先询问用户选用 VoltAgent/awesome-design-md 风格（或用户提供的参考网址）并落地项目根目录 DESIGN.md",
    "严禁液态玻璃（No Liquid Glass）：即使外部技能建议 Glassmorphism 2.0，也必须收敛为局部高斯模糊悬浮控件（backdrop-filter: blur(18px-28px)）+ 哑光发丝线面板 + 浅/深双主题",
    "组合上限约束：每次任务聚焦 2–4 个互补技能，严禁无脑堆砌全部 10 个技能导致风格撕裂与上下文膨胀",
    "交付前门禁：独立 HTML 产出优先零外部 CDN 自包含，执行 scripts/doc_audit.py audit-html，并在可用时用 chrome-devtools MCP 验证 1280×800 与 390×844 视口",
]


# ==============================================================================
# Module 3: Local External Skill Installation Detector
# ==============================================================================

def detect_installed_skills(workspace: Path | None = None) -> dict[str, dict[str, Any]]:
    """Scan standard Antigravity skill directories to check which external skills exist locally."""
    search_roots = [
        Path.home() / ".gemini" / "config" / "skills",
        Path.home() / ".agents" / "skills",
    ]
    if workspace:
        search_roots.extend([
            workspace / ".agents" / "skills",
            workspace / ".agent" / "skills",
        ])

    results: dict[str, dict[str, Any]] = {}
    for slug, meta in SKILLS.items():
        found_path: Path | None = None
        for root in search_roots:
            if not root.exists():
                continue
            for candidate in meta["dir_candidates"]:
                skill_md = root / candidate / "SKILL.md"
                if skill_md.is_file():
                    found_path = skill_md
                    break
            if found_path is not None:
                break

        results[slug] = {
            "status": "installed" if found_path else "builtin-fallback",
            "skill_md": str(found_path) if found_path else None,
            "repo": meta["repo"],
            "install_hint": meta["install_hint"],
        }
    return results


def _find_git_root(path: Path) -> Path | None:
    """Walk upward from resolved path to find the enclosing .git repository root."""
    try:
        resolved = path.resolve()
    except OSError:
        resolved = path
    for parent in [resolved, *resolved.parents]:
        if (parent / ".git").exists():
            return parent
    return None


def update_installed_skills(workspace: Path | None = None, dry_run: bool = False) -> list[dict[str, Any]]:
    """Safely fast-forward pull all git-backed local skill repositories (skipping dirty trees)."""
    candidate_dirs: list[Path] = []
    scan_bases = [
        Path.home() / ".gemini" / "config" / "skills",
        Path(r"D:\office-tools\dev tool\external-skills"),
        Path.home() / ".agents" / "skills",
    ]
    if workspace:
        scan_bases.extend([workspace / ".agents" / "skills", workspace / ".agent" / "skills"])

    for base in scan_bases:
        if base.is_dir():
            for child in base.iterdir():
                if child.is_dir():
                    candidate_dirs.append(child)

    repo_roots: dict[Path, list[str]] = {}
    for d in candidate_dirs:
        root = _find_git_root(d)
        if root is not None:
            repo_roots.setdefault(root, []).append(d.name)

    reports: list[dict[str, Any]] = []
    env = os.environ.copy()
    env.setdefault("GIT_HTTP_LOW_SPEED_LIMIT", "1000")
    env.setdefault("GIT_HTTP_LOW_SPEED_TIME", "20")

    for repo_root in sorted(repo_roots.keys()):
        names = sorted(set(repo_roots[repo_root]))
        status_proc = subprocess.run(
            ["git", "-C", str(repo_root), "status", "--porcelain"],
            capture_output=True, text=True, encoding="utf-8", errors="replace",
        )
        dirty = bool(status_proc.stdout.strip())
        if dirty:
            reports.append({
                "repo": str(repo_root),
                "skills": names,
                "status": "skipped-dirty",
                "detail": "工作区存在未提交改动，已跳过以避免覆盖本地修改",
            })
            continue
        if dry_run:
            reports.append({
                "repo": str(repo_root),
                "skills": names,
                "status": "would-pull",
                "detail": "git -c http.sslbackend=openssl pull --ff-only",
            })
            continue
        pull_proc = subprocess.run(
            ["git", "-C", str(repo_root), "-c", "http.sslbackend=openssl", "pull", "--ff-only"],
            capture_output=True, text=True, encoding="utf-8", errors="replace", env=env,
        )
        reports.append({
            "repo": str(repo_root),
            "skills": names,
            "status": "updated" if pull_proc.returncode == 0 else "error",
            "detail": (pull_proc.stdout or pull_proc.stderr).strip(),
        })
    return reports


# ==============================================================================
# Module 4: Intelligent Task-to-Combo Router
# ==============================================================================

def detect_explicit_skills(text_lower: str) -> list[str]:
    """Identify any skills explicitly named (or referenced via ASR alias) in the user prompt."""
    matched: list[str] = []
    for slug, meta in SKILLS.items():
        for alias in meta["aliases"]:
            if alias in text_lower:
                matched.append(slug)
                break
    return matched


def extract_url(text: str) -> str | None:
    """Detect whether the prompt contains an HTTP(S) reference URL."""
    match = re.search(r"https?://[^\s<>\"'\)\]]+", text)
    return match.group(0) if match else None


def route_visual_skills(
    task: str = "",
    scenario_id: str | None = None,
    reference_url: str | None = None,
    workspace: Path | None = None,
) -> dict[str, Any]:
    """Select the optimal 2-4 skill combination for the given task or scenario."""
    text_lower = task.lower()
    detected_url = reference_url or extract_url(task)
    explicit_skills = detect_explicit_skills(text_lower)

    # Step 1: Resolve primary scenario (explicit --scenario wins, else keyword scoring)
    scores: dict[str, int] = {}
    if scenario_id:
        if scenario_id not in SCENARIOS:
            raise ValueError(
                f"Unknown scenario '{scenario_id}'. Valid IDs: {', '.join(SCENARIOS.keys())}"
            )
        chosen_scenario = scenario_id
    else:
        for sid, sdata in SCENARIOS.items():
            score = 0
            for kw, weight in sdata["keywords"]:
                if kw in text_lower:
                    score += weight
            # Boost scenario if user explicitly named one of its primary skills
            for exp in explicit_skills:
                if exp in sdata["primary_skills"]:
                    score += 3
            scores[sid] = score

        if detected_url and scores.get("url-color-clone", 0) < 6:
            scores["url-color-clone"] = scores.get("url-color-clone", 0) + 6

        best_sid, best_score = max(scores.items(), key=lambda kv: kv[1])
        chosen_scenario = best_sid if best_score > 0 else "interactive-demo"

    scenario_meta = SCENARIOS[chosen_scenario]
    combo: list[str] = list(scenario_meta["primary_skills"])

    # Step 2: Incorporate URL cloner or explicitly requested skills while honoring 4-skill cap
    priority_injections: list[str] = []
    if detected_url and "ai-website-cloner" not in combo:
        priority_injections.append("ai-website-cloner")
    for exp in explicit_skills:
        if exp not in combo and exp not in priority_injections:
            priority_injections.append(exp)

    for inj in priority_injections:
        if len(combo) < 4:
            combo.insert(0, inj)
        else:
            # Replace an overlapping-stage skill first so all stages remain balanced
            inj_stage = SKILLS[inj]["stage"]
            replaced = False
            for idx, existing in enumerate(combo):
                if SKILLS[existing]["stage"] == inj_stage and existing not in explicit_skills:
                    combo[idx] = inj
                    replaced = True
                    break
            if not replaced:
                combo[-1] = inj

    # Ensure deterministic stage order: A -> B -> C -> D
    stage_order = {
        "A-Palette-Anchor": 1,
        "B-Composition-AntiSlop": 2,
        "C-Format-Specialist": 3,
        "D-MicroCraft-Polish": 4,
    }
    combo = sorted(dict.fromkeys(combo), key=lambda s: (stage_order[SKILLS[s]["stage"]], s))

    # Step 3: Attach local installation status & scenario-specific guardrails
    installed_map = detect_installed_skills(workspace)
    selected_details = []
    for slug in combo:
        smeta = SKILLS[slug]
        inst = installed_map[slug]
        selected_details.append({
            "slug": slug,
            "name": smeta["name"],
            "cluster": smeta["cluster"],
            "stage": smeta["stage"],
            "summary": smeta["summary"],
            "mode": inst["status"],
            "skill_md": inst["skill_md"],
            "repo": inst["repo"],
        })

    guardrails = list(DEFAULT_GUARDRAILS)
    if chosen_scenario == "html-slides":
        guardrails.insert(
            0,
            "机理优先 PPT 铁律：同步遵守 references/mechanism_first_ppt_philosophy.md，聚焦核心问题、核心算法机制与主证据，严禁堆砌工程目录/CRUD 细节",
        )
    if detected_url:
        guardrails.insert(
            0,
            f"参考网址提取模式（{detected_url}）：通过 chrome-devtools MCP 提取真实计算样式沉淀至 DESIGN.md，仅复用配色/视觉基因，100% 替换为原创领域内容",
        )

    return {
        "scenario_id": chosen_scenario,
        "scenario_label": scenario_meta["label"],
        "reference_url": detected_url,
        "explicit_skill_mentions": explicit_skills,
        "selected_combo": selected_details,
        "optional_addon": scenario_meta["optional_addon"],
        "pipeline": scenario_meta["pipeline"],
        "guardrails": guardrails,
        "fallback_reference": "references/visual_skills_orchestrator.md",
    }


# ==============================================================================
# Module 5: CLI Presentation & Entrypoint
# ==============================================================================

def print_human_report(result: dict[str, Any]) -> None:
    """Render a clean human-readable routing summary."""
    print(f"=== Matched Scenario: {result['scenario_id']} ===")
    print(f"场景说明: {result['scenario_label']}")
    if result.get("reference_url"):
        print(f"参考网址: {result['reference_url']}")
    print("\n推荐组合（按四阶段流水线排序，控制在 2-4 项）:")
    for idx, item in enumerate(result["selected_combo"], 1):
        mode_tag = f"installed: {item['skill_md']}" if item["mode"] == "installed" else "builtin-fallback (内置工艺兜底)"
        print(f"  {idx}. [{item['stage']}] {item['name']} (`{item['slug']}`) — {item['summary']}")
        print(f"     执行模式: {mode_tag} | 上游仓库: {item['repo']}")
    if result.get("optional_addon"):
        addon = result["optional_addon"]
        print(f"\n可选增强项: {SKILLS[addon]['name']} (`{addon}`)")
    print("\n推荐执行流水线:")
    for step in result["pipeline"]:
        print(f"  - {step}")
    print("\n强制护栏（tech-orator 优先级最高）:")
    for g in result["guardrails"]:
        print(f"  * {g}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Intelligent scenario router & installation checker for tech-orator's 10 visual craft skills."
    )
    parser.add_argument("--task", default="", help="Free-form Chinese/English description of the visual task.")
    parser.add_argument("--scenario", default=None, help="Explicit scenario ID (e.g. html-slides, interactive-demo).")
    parser.add_argument("--url", default=None, help="Optional reference website URL for palette/DNA extraction.")
    parser.add_argument("--workspace", default=None, help="Optional workspace path to also scan .agents/skills/.")
    parser.add_argument("--list", action="store_true", help="List all 10 integrated visual skills and scenario IDs.")
    parser.add_argument("--check-installed", action="store_true", help="Check local installation status of all 10 skills.")
    parser.add_argument("--update", action="store_true", help="Safely git pull --ff-only all clean local skill repos.")
    parser.add_argument("--dry-run", action="store_true", help="Preview --update targets without executing git pull.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output to stdout.")
    parser.add_argument("--output", default=None, help="Optional file path to write JSON result.")

    args = parser.parse_args(argv)
    workspace_path = Path(args.workspace).resolve() if args.workspace else None

    if args.list:
        payload = {
            "skills": SKILLS,
            "scenarios": {k: {"label": v["label"], "primary_skills": v["primary_skills"]} for k, v in SCENARIOS.items()},
        }
        if args.json:
            print(json.dumps(payload, ensure_ascii=False, indent=2))
        else:
            print("=== 10 Integrated Visual Craft Skills ===")
            for i, (slug, m) in enumerate(SKILLS.items(), 1):
                print(f"{i:2d}. {m['name']} (`{slug}`) [{m['cluster']}] -> {m['repo']}")
            print("\n=== 10 Scenario Presets ===")
            for sid, s in SCENARIOS.items():
                print(f"  - {sid:24s}: {s['label']} -> {' + '.join(s['primary_skills'])}")
        return 0

    if args.check_installed:
        status = detect_installed_skills(workspace_path)
        if args.json:
            print(json.dumps(status, ensure_ascii=False, indent=2))
        else:
            print("=== Local Installation Status (10 Visual Skills) ===")
            for slug, info in status.items():
                mark = "[INSTALLED]" if info["status"] == "installed" else "[BUILTIN-FALLBACK]"
                detail = info["skill_md"] or info["install_hint"]
                print(f"  {mark:18s} {slug:20s} ({SKILLS[slug]['name']}) -> {detail}")
        if args.output:
            Path(args.output).write_text(json.dumps(status, ensure_ascii=False, indent=2), encoding="utf-8")
        return 0

    if args.update:
        reports = update_installed_skills(workspace_path, dry_run=args.dry_run)
        if args.json:
            print(json.dumps(reports, ensure_ascii=False, indent=2))
        else:
            print("=== Updating Installed Git-Backed Skill Repositories ===")
            for r in reports:
                print(f"  [{r['status'].upper():13s}] {', '.join(r['skills'])} ({r['repo']})")
                if r["detail"]:
                    print(f"    -> {r['detail']}")
        if args.output:
            Path(args.output).write_text(json.dumps(reports, ensure_ascii=False, indent=2), encoding="utf-8")
        return 1 if any(r["status"] == "error" for r in reports) else 0

    if not args.task and not args.scenario and not args.url:
        parser.print_help()
        return 1

    result = route_visual_skills(
        task=args.task,
        scenario_id=args.scenario,
        reference_url=args.url,
        workspace=workspace_path,
    )
    if args.output:
        Path(args.output).write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print_human_report(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
