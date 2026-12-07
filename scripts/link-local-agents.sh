#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

SNIPPET_MARKER="<!-- AI-KNOWLEDGE-BASE-POINTER -->"
POINTER_BLOCK=$(cat <<EOF
${SNIPPET_MARKER}
## Personal AI Knowledge Base (Global Context)
- 用户（YingQ / Mind2Real11）的个人背景、技术栈、沟通偏好与项目记忆统一维护在本地仓库：\`${REPO_ROOT}\`（GitHub: \`Mind2Real11/ai-knowledge-base\`）。
- 新任务需要背景或编码规范时，请先按需查阅 \`${REPO_ROOT}/profile/identity.md\` 与 \`${REPO_ROOT}/profile/preferences.md\`。
- 当用户要求“把某内容加进我的 AI 知识库 / 记住这个偏好”时，请遵循 \`${REPO_ROOT}/AGENTS.md\` 修改对应文件、运行 \`bash ${REPO_ROOT}/scripts/build-llms-txt.sh\` 并 \`git commit && git push\`。
EOF
)

append_pointer() {
  local target="$1"
  mkdir -p "$(dirname "$target")"
  if [[ -f "$target" ]] && grep -qF "$SNIPPET_MARKER" "$target"; then
    echo "[skip] Already linked in $target"
  else
    [[ -f "$target" ]] && echo "" >> "$target"
    echo "$POINTER_BLOCK" >> "$target"
    echo "[ok] Added knowledge-base pointer to $target"
  fi
}

append_pointer "${HOME}/.claude/CLAUDE.md"
append_pointer "${HOME}/.codex/AGENTS.md"
append_pointer "${HOME}/.agents/rules/ai-knowledge-base.md"

echo "Done! Local CLI agents (Claude Code, Codex, Antigravity) now automatically recognize ${REPO_ROOT}."
