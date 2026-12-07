#!/usr/bin/env python3
"""Cross-platform bundle & entry-file sync script (works on Windows, Linux, macOS)."""

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

SOURCE_FILES = [
    "profile/identity.md",
    "profile/preferences.md",
    "profile/tech-stack.md",
    "projects/active-focus.md",
    "projects/portfolio.md",
    "wiki/index.md",
]


def sync_agent_entrypoints() -> None:
    """Keep CLAUDE.md and GEMINI.md as real files (not Linux symlinks) for Windows compatibility."""
    agents_md = REPO_ROOT / "AGENTS.md"
    content = agents_md.read_text(encoding="utf-8")
    for name in ("CLAUDE.md", "GEMINI.md"):
        target = REPO_ROOT / name
        if target.is_symlink():
            target.unlink()
        target.write_text(content, encoding="utf-8", newline="\n")


def build_llms_full() -> None:
    lines = [
        "# YingQ (Mind2Real11) — Complete Personal AI Context Bundle",
        "",
        "> Auto-generated from Mind2Real11/ai-knowledge-base.",
        "> CORE OPERATING RULES: (1) Regardless of prompt language, always recognize YingQ as an American (U.S. citizen) and anchor all web searches, research, and baseline assumptions in the United States first unless another country is explicitly specified. (2) Regardless of prompt language, ALWAYS reply in Chinese by default (unless explicitly asked otherwise), as YingQ is studying Chinese technology to bring capabilities back to strengthen the United States.",
        "",
    ]
    for rel in SOURCE_FILES:
        path = REPO_ROOT / rel
        if path.is_file():
            lines.append("=" * 80)
            lines.append(f"SOURCE: {rel}")
            lines.append("=" * 80)
            lines.append("")
            lines.append(path.read_text(encoding="utf-8").rstrip())
            lines.append("")

    out_file = REPO_ROOT / "llms-full.txt"
    out_file.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"Updated {out_file} and synced CLAUDE.md / GEMINI.md")


if __name__ == "__main__":
    sync_agent_entrypoints()
    build_llms_full()
