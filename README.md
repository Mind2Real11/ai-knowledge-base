# YingQ's Personal AI Knowledge Base (`ai-knowledge-base`)

这是 **YingQ (`Mind2Real11`)** 的跨平台个人 AI 知识库与长期记忆中枢。
通过结构化的 Markdown 与 Git 版本管理，让不同的 AI 工具（本地 CLI/IDE 与各家网页端大模型）都能快速理解我的技术背景、项目上下文、沟通偏好与过往经验沉淀，告别重复做背景介绍。

---

## 目录结构

```text
ai-knowledge-base/
├── AGENTS.md                 # 核心协同契约：规定 AI 如何读取画像、维护 Wiki 与提交更新
├── CLAUDE.md -> AGENTS.md    # Claude Code 兼容入口（软链接）
├── GEMINI.md -> AGENTS.md    # Gemini / Antigravity 兼容入口（软链接）
├── llms.txt                  # 轻量级全局索引（遵循 llms.txt 标准）
├── llms-full.txt             # 自动打包生成的单文件全量个人画像（供网页端 AI 一键读取）
├── profile/                  # 1. 个人画像层（高频核心上下文）
│   ├── identity.md           #    我是谁、核心方向与能力边界
│   ├── tech-stack.md         #    软硬件平台、ROS 2 / 嵌入式工具链与开发环境
│   └── preferences.md        #    沟通风格、代码规范与输出红线
├── projects/                 # 2. 项目上下文层（动态工作记忆）
│   ├── active-focus.md       #    近期正在推进的任务、目标与技术约束
│   └── portfolio.md          #    过往代表项目与实车/竞赛交付经验速览
├── raw/                      # 3. 原始素材层（只读：随手收集的文档、日志、报错记录、资料）
├── wiki/                     # 4. 编译知识层（由 AI 提炼维护的双向链接长期知识库）
│   └── index.md              #    知识库分类总目录
├── log.md                    # 知识库更新与演进日志
├── scripts/
│   ├── build-llms-txt.sh     # 本地一键合并生成 llms-full.txt
│   └── link-local-agents.sh  # 一键在本地 Claude / Codex 等工具挂载全局指引
└── .github/workflows/
    └── build-llms-full.yml   # GitHub Actions：云端修改后自动重新打包 llms-full.txt
```

---

## 日常怎么用？

### 1. 往知识库里加新内容（直接口头告诉本地 AI）
在本地使用 Antigravity、Claude Code 或 Codex 时，直接用自然语言说：
- *“帮我把【我最近在做具身智能机械臂视觉抓取】加进我的 AI 知识库活跃项目里，并推送到 GitHub”*
- *“帮我在 AI 知识库的偏好里加一条：写 C++ 代码默认遵循 C++17 标准”*
- *“把刚才排查通的这个 ROS 2 话题通信问题整理沉淀到我的 AI 知识库 `wiki/` 里”*

AI 会根据 `AGENTS.md` 中的约定，自动更新本地 `/home/ying/ai-knowledge-base` 对应的 Markdown 文件、重新生成 `llms-full.txt`，并提交推送到 GitHub。

### 2. 在不同 AI 之间加载你的背景
- **本地 CLI / IDE（Claude Code / Codex / Cursor / Antigravity）**：
  运行一次 `./scripts/link-local-agents.sh` 即可将个人背景索引挂载到全局配置，新开对话自动生效。
- **Claude Web / ChatGPT / Gemini 网页端**：
  在 Projects 或设置中选择 **连接 GitHub**，直接关联 `Mind2Real11/ai-knowledge-base` 仓库。
- **DeepSeek / Kimi / 豆包 / 临时新网页对话**：
  直接将仓库根目录自动生成的单文件 `llms-full.txt` 拖入聊天框（或粘贴内容），AI 即可一次性读完所有个人背景与输出规范。
