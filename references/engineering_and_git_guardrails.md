# Engineering, Git Governance & Domestic Mirror Guardrails

This reference defines three mandatory global engineering standards unified under this skill for all Windows `workspace` and WSL `~/projects` repositories.

---

## 1. Global Zero-Regression Coding Criterion（全局零回归代码编程准则）

> **铁律**：任何 bug 修复和功能改动，必须保证**所有的基础功能**正常运行，且**之前修复的 bug 不会复发**。

### Mandatory Execution Loop
1. **Regression Test First**：每次修复 bug 时，必须补充或保留对应的自动化回归测试用例，精准复现该缺陷。
2. **Minimal Scoped Changes**：改动严格收敛在目标问题或需求范围内，不得对无关基线模块引入隐式行为漂移。
3. **Full Baseline + Regression Suite**：提交或交付前必须运行**完整的基础功能 + 历史回归测试套件**，严禁只测新增路径就宣告完成。
4. **Test Integrity**：严禁通过删除、跳过或弱化已有回归断言的方式“凑过”测试；若接口有意演进，须显式迁移测试并保持核心不变量不变。

---

## 2. Global Workspace Git & Repository Governance（全局仓库与提交流程准则）

### 2.1 Anonymous Identity & Secret Protection（`pre-commit` Hook）
- 本地仓库的 `user.email` **必须**使用 GitHub 匿名邮箱（匹配 `*@users.noreply.github.com`，如 `162013739+fakerUNcode@users.noreply.github.com`）。
- 自动拦截敏感凭证与私钥文件的暂存：`.env`、`.env.*`、`*.pem`、`*.key`、`*.p12`、`*.pfx`、`*id_rsa*`、`*id_ed25519*`、`*settings.local.json`。
- 通过 `.gitignore` 排除网盘同步临时文件（`*.baiduyun.*`）、Python 缓存（`__pycache__/`、`*.pyc`）、大型外部数据集与模型权重（`.hf_cache/`、`*.safetensors`、`*.pt`、`*.bin`）。

### 2.2 Protected `main` Branch（`pre-push` Hook）
- **禁止直接推送 `refs/heads/main`**（严禁使用 `--no-verify` 绕过钩子）。
- 标准提交流程：
  1. 在 `pre-commit` 分支提交改动；
  2. 推送至远程：`git push -u origin pre-commit`；
  3. 创建 GitHub Pull Request（`pre-commit -> main`）并执行 **Squash & Merge**；
  4. 本地切回 `main` 并 fast-forward 同步：`git checkout main && git pull --ff-only origin main`。

### 2.3 Workspace Hygiene & Evidence Traceability
- **目录职责分离**：清晰区分 `docs/`、`src/`（或 `code/`）、`configs/`、`data/`、`scripts/`、`tests/`、`outputs/` 与 `deliverables/`。
- **历史证据可溯源**：不得覆盖或删除已归档的历史实验数据与验证日志。
- **Windows 优先与 WSL 例外说明**：常规项目优先置于 Windows 工作区；需 Linux 专属栈或已配好 CUDA/PyTorch 环境时放入 WSL `~/projects/<repo>` 并在 `README.md` 说明原因。

### 2.4 One-Command Hook Bootstrap
```bash
python scripts/install_git_guardrails.py --repo /path/to/repo --name <github_username> --email <id>+<github_username>@users.noreply.github.com
```

---

## 3. China Mainland Mirror-First Download Criterion（中国境内镜像优先下载准则）

> **铁律**：下载各种软件包、依赖库、系统工具与模型权重时，**优先使用中国境内高速镜像服务器**；当且仅当境内镜像不可用、缺失版本或**必须使用非镜像海外官方源**时，**务必先向用户提问确认**，确保用户始终享受到离服务器更近的下载速度红利，不陷入无声卡顿或长时间超时。

### Recommended China Mainland Mirrors
- **Python (`pip` / `uv`)**：
  - 清华 TUNA：`https://pypi.tuna.tsinghua.edu.cn/simple`
  - 阿里云：`https://mirrors.aliyun.com/pypi/simple/`
  - 中科大 USTC：`https://pypi.mirrors.ustc.edu.cn/simple/`
  - `uv` 环境变量：`UV_DEFAULT_INDEX=https://pypi.tuna.tsinghua.edu.cn/simple`
- **PyTorch / Conda**：
  - 清华 TUNA / 南京大学 / 阿里云 PyTorch & Conda 镜像源（`mirrors.tuna.tsinghua.edu.cn`、`mirrors.nju.edu.cn`）
- **HuggingFace 模型与数据集**：
  - `HF_ENDPOINT=https://hf-mirror.com` 或 ModelScope（魔搭社区 `modelscope.cn`）
- **Node.js / npm / pnpm / yarn**：
  - 淘宝/阿里云镜像：`https://registry.npmmirror.com`
- **Linux / Ubuntu (`apt`) / Docker / Go / Rust / Homebrew**：
  - Ubuntu `apt`：清华 / 阿里云 / 中科大镜像
  - Go：`GOPROXY=https://goproxy.cn,direct`
  - Rust：`RSPROXY`（字节跳动 `https://rsproxy.cn`）或中科大镜像

### Mandatory Ask-Before-Non-Mirror Protocol
1. 执行任何包安装、工具拉取或权重下载前，优先显式指定或配置上述中国境内镜像源。
2. 若出现以下任一情况必须改用**非镜像源**（如海外直连 `huggingface.co`、`pypi.org`、`github.com` Release 或官方 PyTorch Nightly CUDA 12.8 源）：
   - 境内镜像尚未同步最新包/夜间版（如最新 Blackwell `cu128` 轮子）；
   - 境内镜像访问超时、证书异常或返回 404/403；
   - 该资源仅托管于特定海外官方源且无境内镜像。
3. **停止静默回退**：必须先向用户说明原因、预计体积与可选方案（例如：换另一个境内镜像 vs 确认走海外直连/代理），**征得用户同意后再执行非镜像下载**。

---

## 4. Non-C-Drive Dev Storage & Ask-Before-Large-File Criterion（非系统盘开发存储与下载/大文件前强制询问准则）

> **铁律**：严禁在系统盘（`C:`）默认用户目录无节制堆积开发工具链、SDK、包管理器缓存、模型权重或构建产物；凡需**下载文件**或将在磁盘上**产生较大文件/目录**时，**必须事先向用户说明来源、预计体积与目标路径，征得同意后再执行**。

### 4.1 Non-C-Drive Default Layout（Windows 非系统盘工具目录约定）
- Windows 主机的开发工具链与缓存统一落盘至 **`D:\office-tools\dev tool`**（或用户指定的非系统盘目录）：
  - **Rust**：`RUSTUP_HOME=D:\office-tools\dev tool\rust\.rustup`、`CARGO_HOME=D:\office-tools\dev tool\rust\.cargo`（搭配 `rsproxy-sparse` 境内镜像）
  - **Visual Studio Build Tools**：`--installPath "D:\office-tools\dev tool\vs-build-tools"`、`--cachePath "D:\office-tools\dev tool\vs-cache"`
  - **Node / Electron 缓存**：`npm_config_cache=D:\office-tools\dev tool\caches\npm-cache`、`ELECTRON_CACHE=D:\office-tools\dev tool\caches\electron`、`ELECTRON_BUILDER_CACHE=D:\office-tools\dev tool\caches\electron-builder`
  - **Python / Go / HuggingFace 缓存**：`PIP_CACHE_DIR`、`UV_CACHE_DIR`、`GOPATH`、`GOMODCACHE`、`HF_HOME` 统一指向 `D:\office-tools\dev tool\caches\` 或 `D:\Cache\`
- 对于已通过系统 MSI 注册表安装在 `C:\Program Files` 的既有运行环境，避免粗暴剪切破坏注册表与虚拟环境绝对路径；优先迁移大体积缓存目录与重定向新安装路径。

### 4.2 Mandatory Ask Before Download or Large-File Generation
1. **下载前必问**：安装任何工具链、SDK、预编译二进制、模型权重或大体积依赖前，须先明确告知用户**下载源（境内镜像或海外官方源）、预计占用体积、目标落盘目录**，获确认后再下载。
2. **大文件生成前必问**：执行可能产生较大文件/目录的操作（如完整 Release 打包、离线安装包、模型转换、视频/数据集导出、大型构建缓存）前，同样须说明预计体积与落盘路径并征得用户同意。

---

## 5. Mandatory Document Persistence & Categorized Placement Criterion（智能体任务文档沉淀与分类落位铁律）

> **铁律**：所有实质性的智能体问答与任务都**必须产出文档或与之前已有文档汇总**；文档存放须像代码一样**分门别类，禁止随地乱放**；找不到合适目录时**必须新建文件夹**；每次落位文档前**必须执行双问检查**。

### 5.1 Every Substantive Agent Q&A / Task Must Be Persisted
1. **No Ephemeral-Only Conclusions**：除一次性极简确认（如“是/否”“好的”或单行状态查询）外，凡具备分析、诊断、调研、排错、方案设计、代码审阅、实验复盘或知识讲解价值的智能体问答与任务，**必须落盘为独立 Markdown 文档，或增量汇总进相关的既有文档**，严禁重要结论只留在聊天窗口中随上下文流失。
2. **Consolidate Before Duplicating**：优先核查当前周期或主题目录下是否已有同主题文档（如实验总表、专题调研笔记、会议复盘记录）；若属同一演进脉络且体量适中，优先增量汇总并注明更新日期，避免制造碎片化重复文档。

### 5.2 Strict Document Taxonomy — Zero Littering
1. **Same Rigor as Source Code**：文档必须按职责和主题归入清晰目录（例如：`01_方案规划/`、`02_调研学习/`、`03_实验产物/`、`04_汇报材料/`、`05_会议复盘/`，或项目既有的 `docs/<category>/` 结构），**严禁随地乱放**到仓库根目录、桌面、临时目录或职责不符的文件夹。
2. **Create a Folder When None Fits**：如果现有子目录都无法准确容纳新文档的职责，**必须新建语义明确、遵循仓库现有编号与命名习惯的分类文件夹**，绝不图省事硬塞进旧目录或根目录。

### 5.3 Mandatory Two-Question Pre-Write Placement Check
每次写入或保存文档前，必须先显式完成以下两项核查：
1. **能不能放在这？** — 目标目录的职责定义与该文档是否完全匹配？目录里是否已有可直接汇总的旧文档？
2. **要不要新建目录？** — 若现有目录职责均不匹配，是否应当新建专用分类目录并同步更新上级 `README.md` 的目录导航索引？

**交付前自检**：落盘后确认上级 `README.md` 已同步补充链接（如目录有索引文件），且未擅自移动或覆盖用户未授权的历史/原始文件。
