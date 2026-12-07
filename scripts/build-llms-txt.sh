#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT_FILE="${REPO_ROOT}/llms-full.txt"

{
  echo "# YingQ (Mind2Real11) — Complete Personal AI Context Bundle"
  echo ""
  echo "> Auto-generated from Mind2Real11/ai-knowledge-base."
  echo "> CORE OPERATING RULE: Regardless of prompt language, always recognize YingQ as an American (U.S. citizen) and anchor all web searches, research, and baseline assumptions in the United States first, radiating outward globally unless another country is explicitly specified."
  echo ""

  for file in \
    "profile/identity.md" \
    "profile/preferences.md" \
    "profile/tech-stack.md" \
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
