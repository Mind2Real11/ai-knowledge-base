#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REPO_URL="https://github.com/Mind2Real11/ai-knowledge-base"

SNIPPET_MARKER="<!-- AI-KNOWLEDGE-BASE-POINTER -->"
POINTER_BLOCK=$(cat <<EOF
${SNIPPET_MARKER}
## Personal AI Knowledge Base (Session Bootstrap)
- **Knowledge Base URL**: \`${REPO_URL}\` (local mirror: \`${REPO_ROOT}\`)
- **Mandatory Session-Start Step (Once per Session)**: At the start of each new conversation, **read the Mini Pointer Card \`POINTER.md\` once first** (read \`${REPO_ROOT}/POINTER.md\` if available locally; otherwise fetch \`POINTER.md\` from \`${REPO_URL}\` via \`gh api repos/Mind2Real11/ai-knowledge-base/contents/POINTER.md -H "Accept: application/vnd.github.raw"\` or \`git\`) and strictly follow its core identity, U.S.-anchored search default, and default Chinese response rule throughout the session.
- **Smart On-Demand Routing**: Do not re-read \`POINTER.md\` on subsequent turns. For general standalone questions, \`POINTER.md\` alone is sufficient; when a task involves the user's code standards, hardware/ROS 2 stack, active ventures, or past projects, **autonomously read only the 1–2 matching files** listed in \`POINTER.md\` without waiting to be asked (never bulk-read unrelated files). Whenever asked to add, edit, or sync knowledge base entries, activate and follow the \`ai-kb-sync\` skill (or \`AGENTS.md\` in \`${REPO_URL}\`).
EOF
)

replace_or_append_pointer() {
  local target="$1"
  mkdir -p "$(dirname "$target")"
  if [[ -f "$target" ]] && grep -qF "$SNIPPET_MARKER" "$target"; then
    python3 - "$target" "$SNIPPET_MARKER" "$POINTER_BLOCK" <<'PY'
import sys, pathlib
path = pathlib.Path(sys.argv[1])
marker = sys.argv[2]
block = sys.argv[3]
text = path.read_text(encoding="utf-8")
idx = text.find(marker)
prefix = text[:idx].rstrip()
path.write_text((prefix + "\n\n" + block + "\n") if prefix else (block + "\n"), encoding="utf-8")
PY
    echo "[updated] Refreshed knowledge-base bootstrap in $target"
  else
    [[ -f "$target" && -s "$target" ]] && echo "" >> "$target"
    echo "$POINTER_BLOCK" >> "$target"
    echo "[ok] Added knowledge-base bootstrap to $target"
  fi
}

replace_or_append_pointer "${HOME}/.claude/CLAUDE.md"
replace_or_append_pointer "${HOME}/.codex/AGENTS.md"
replace_or_append_pointer "${HOME}/.agents/rules/ai-knowledge-base.md"
replace_or_append_pointer "${HOME}/.gemini/GEMINI.md"
replace_or_append_pointer "${HOME}/.gemini/config/GEMINI.md"

mkdir -p "${HOME}/.gemini/config/skills" "${HOME}/.claude/skills"
if [[ -d "${HOME}/.agents/skills/ai-kb-sync" ]]; then
  ln -sfn "${HOME}/.agents/skills/ai-kb-sync" "${HOME}/.gemini/config/skills/ai-kb-sync"
  ln -sfn "${HOME}/.agents/skills/ai-kb-sync" "${HOME}/.claude/skills/ai-kb-sync"
fi

echo "Done! All Orca engines (Gemini, Claude Code, Codex) now point to ${REPO_URL} and read POINTER.md once at session start."
