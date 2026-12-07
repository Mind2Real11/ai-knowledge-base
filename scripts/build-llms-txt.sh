#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT_FILE="${REPO_ROOT}/llms-full.txt"

{
  echo "# YingQ (Mind2Real11) — Complete Personal AI Context Bundle"
  echo ""
  echo "> Auto-generated from Mind2Real11/ai-knowledge-base."
  echo "> Feed or attach this single file to any AI assistant (ChatGPT, Claude, Gemini, DeepSeek, Kimi, etc.) so it immediately understands YingQ's background, tech stack, active projects, and communication/coding rules."
  echo ""

  for file in \
    "profile/identity.md" \
    "profile/tech-stack.md" \
    "profile/preferences.md" \
    "projects/active-focus.md" \
    "projects/portfolio.md" \
    "wiki/index.md"
  do
    if [[ -f "${REPO_ROOT}/${file}" ]]; then
      echo "================================================================================"
      echo "SOURCE: ${file}"
      echo "================================================================================"
      echo ""
      cat "${REPO_ROOT}/${file}"
      echo ""
    fi
  done
} > "${OUT_FILE}"

echo "Updated ${OUT_FILE}"
