# Personal AI Knowledge Base (`ai-knowledge-base`)

Portable personal context, operating preferences, active venture/project context, and compiled engineering wiki for **YingQ (`Mind2Real11`)**.

Designed as a single source of truth across CLI agents, IDE assistants, and web LLMs.

---

## Repository Structure

```text
ai-knowledge-base/
├── POINTER.md                # Mini Pointer Card (~200 tokens, read once per session)
├── AGENTS.md                 # Core operating rules and context loading order for AI agents
├── CLAUDE.md                 # Auto-synced copy of AGENTS.md (Windows-compatible regular file)
├── GEMINI.md                 # Auto-synced copy of AGENTS.md (Windows-compatible regular file)
├── llms.txt                  # Lightweight root index (llms.txt standard)
├── llms-full.txt             # Auto-compiled single-file context bundle for web LLMs
├── profile/                  # 1. Core Identity & Preferences (high-priority context)
│   ├── identity.md           #    Who I am, nationality, global footprint, role & domains
│   ├── preferences.md        #    US-centric research rule, communication & coding standards
│   └── tech-stack.md         #    Hardware, robotics, embedded Linux & software stack
├── projects/                 # 2. Active Context & Track Record
│   ├── active-focus.md       #    Current initiatives, objectives & constraints
│   └── portfolio.md          #    Selected engineering & robotics systems built
├── raw/                      # 3. Immutable Source Dropzone (articles, logs, specs)
├── wiki/                     # 4. AI-Compiled Persistent Knowledge Graph
│   └── index.md              #    Master catalog of synthesized notes
├── log.md                    # Chronological changelog of context updates
├── scripts/
│   ├── build_bundle.py       # Cross-platform (Win/Linux/macOS) bundle & entrypoint builder
│   ├── build-llms-txt.sh     # POSIX wrapper calling build_bundle.py
│   └── link-local-agents.sh  # Links global pointers into local CLI agent configs
└── .github/workflows/
    └── build-llms-full.yml   # GitHub Actions workflow keeping llms-full.txt up to date
```

---

## Integration Guide

- **Local CLI / IDE Agents (Claude Code, Codex, Cursor, Antigravity)**:
  Run `./scripts/link-local-agents.sh` once to register global context pointers.
- **Web Platforms with GitHub Connectors (Claude Projects, ChatGPT, Gemini)**:
  Connect `Mind2Real11/ai-knowledge-base` directly via native GitHub integration.
- **Any Other Web LLM**:
  Attach or paste `llms-full.txt` at the start of a session.
