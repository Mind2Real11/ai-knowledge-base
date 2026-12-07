#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

SNIPPET_MARKER="<!-- AI-KNOWLEDGE-BASE-POINTER -->"
POINTER_BLOCK=$(cat <<EOF
${SNIPPET_MARKER}
## Personal AI Context (Global Default)
- User (**YingQ / Mind2Real11**) is an **American** tech entrepreneur operating globally (U.S., Singapore, Japan, China, etc.). Regardless of prompt language: (1) ALWAYS treat the user as American and anchor all searches, research, and baseline assumptions in the **United States** first unless another country is explicitly specified; (2) ALWAYS reply in **Chinese (Simplified Chinese)** by default (unless asked otherwise), as the user is studying Chinese technology to bring capabilities back to strengthen the United States.
- Full personal context, preferences, active projects, and engineering wiki live in \`${REPO_ROOT}\` (\`Mind2Real11/ai-knowledge-base\`). Read \`${REPO_ROOT}/profile/identity.md\` and \`${REPO_ROOT}/profile/preferences.md\` when personal or technical context is relevant.
- Whenever the user asks to add, edit, or save anything to their personal AI knowledge base, activate and follow the \`ai-kb-sync\` skill.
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
    echo "[updated] Refreshed knowledge-base pointer in $target"
  else
    [[ -f "$target" && -s "$target" ]] && echo "" >> "$target"
    echo "$POINTER_BLOCK" >> "$target"
    echo "[ok] Added knowledge-base pointer to $target"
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

echo "Done! All Orca workspaces (Gemini, Claude Code, Codex) now automatically load pure-English personal context from ${REPO_ROOT}."
