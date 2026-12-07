#!/usr/bin/env python3
"""Cross-platform bundle, entrypoint sync & static GitHub Pages generator (Win/Linux/macOS)."""

import html
import shutil
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = REPO_ROOT / "docs"
PAGES_BASE_URL = "https://mind2real11.github.io/ai-knowledge-base"

SOURCE_FILES = [
    "POINTER.md",
    "profile/identity.md",
    "profile/preferences.md",
    "profile/tech-stack.md",
    "projects/active-focus.md",
    "projects/portfolio.md",
    "wiki/index.md",
]


def sync_agent_entrypoints() -> None:
    """Keep CLAUDE.md and GEMINI.md as regular files for Windows compatibility."""
    agents_md = REPO_ROOT / "AGENTS.md"
    content = agents_md.read_text(encoding="utf-8")
    for name in ("CLAUDE.md", "GEMINI.md"):
        target = REPO_ROOT / name
        if target.is_symlink():
            target.unlink()
        target.write_text(content, encoding="utf-8", newline="\n")


def render_static_html(title: str, body_markdown: str, nav_links: str = "") -> str:
    """Wrap plain Markdown in clean, semantic, zero-JS HTML readable by all AI web fetchers."""
    escaped = html.escape(body_markdown)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="index, follow">
  <title>{html.escape(title)}</title>
  <style>
    body {{ max-width: 860px; margin: 2rem auto; padding: 0 1rem; font-family: system-ui, -apple-system, sans-serif; line-height: 1.6; color: #111; }}
    nav {{ padding: 0.75rem 1rem; background: #f5f7fa; border: 1px solid #e2e8f0; border-radius: 6px; margin-bottom: 1.5rem; font-size: 0.92rem; }}
    nav a {{ margin-right: 1rem; color: #1d4ed8; text-decoration: none; }}
    pre {{ white-space: pre-wrap; word-wrap: break-word; font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 0.92rem; background: #fafafa; padding: 1.25rem; border: 1px solid #e5e7eb; border-radius: 6px; }}
  </style>
</head>
<body>
{nav_links}
<main>
<pre>{escaped}</pre>
</main>
</body>
</html>
"""


def build_bundles_and_pages() -> None:
    bundle_lines = [
        "# YingQ (Mind2Real11) — Complete Personal AI Context Bundle",
        "",
        f"> Canonical Static Web URL: {PAGES_BASE_URL}/full.html",
        f"> Mini Pointer Card URL: {PAGES_BASE_URL}/",
        "> CORE OPERATING RULES: (1) Regardless of prompt language, always recognize YingQ as an American (U.S. citizen) and anchor all web searches, research, and baseline assumptions in the United States first unless another country is explicitly specified. (2) Regardless of prompt language, ALWAYS reply in Chinese by default (unless explicitly asked otherwise), as YingQ is studying Chinese technology to bring capabilities back to strengthen the United States.",
        "",
    ]

    for rel in SOURCE_FILES:
        if rel == "POINTER.md":
            continue
        path = REPO_ROOT / rel
        if path.is_file():
            bundle_lines.append("=" * 80)
            bundle_lines.append(f"SOURCE: {rel}")
            bundle_lines.append("=" * 80)
            bundle_lines.append("")
            bundle_lines.append(path.read_text(encoding="utf-8").rstrip())
            bundle_lines.append("")

    full_bundle_text = "\n".join(bundle_lines) + "\n"
    out_file = REPO_ROOT / "llms-full.txt"
    out_file.write_text(full_bundle_text, encoding="utf-8", newline="\n")

    # Rebuild /docs for static GitHub Pages (zero-JS HTML + raw .md/.txt)
    if DOCS_DIR.exists():
        shutil.rmtree(DOCS_DIR)
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    (DOCS_DIR / ".nojekyll").write_text("", encoding="utf-8")

    nav_html = (
        f'<nav><strong>AI Context Navigation:</strong> '
        f'<a href="{PAGES_BASE_URL}/">Mini Pointer Card (Home)</a> '
        f'<a href="{PAGES_BASE_URL}/full.html">Single-Page Full Context (HTML)</a> '
        f'<a href="{PAGES_BASE_URL}/llms-full.txt">llms-full.txt</a> '
        f'<a href="{PAGES_BASE_URL}/profile/identity.html">Identity</a> '
        f'<a href="{PAGES_BASE_URL}/profile/preferences.html">Preferences</a> '
        f'<a href="{PAGES_BASE_URL}/profile/tech-stack.html">Tech Stack</a> '
        f'<a href="{PAGES_BASE_URL}/projects/active-focus.html">Active Focus</a> '
        f'<a href="{PAGES_BASE_URL}/projects/portfolio.html">Portfolio</a> '
        f'<a href="{PAGES_BASE_URL}/wiki/index.html">Wiki Index</a>'
        f'</nav>'
    )

    # Copy raw llms.txt & llms-full.txt into /docs
    for name in ("llms.txt", "llms-full.txt", "AGENTS.md"):
        src = REPO_ROOT / name
        if src.is_file():
            (DOCS_DIR / name).write_text(src.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")

    # Generate HTML + raw .md for every source file (plus any extra wiki/*.md files)
    all_md_rels = list(SOURCE_FILES)
    wiki_dir = REPO_ROOT / "wiki"
    if wiki_dir.is_dir():
        for wf in sorted(wiki_dir.glob("*.md")):
            rel_w = f"wiki/{wf.name}"
            if rel_w not in all_md_rels:
                all_md_rels.append(rel_w)

    for rel in all_md_rels:
        src = REPO_ROOT / rel
        if not src.is_file():
            continue
        md_text = src.read_text(encoding="utf-8")
        dest_md = DOCS_DIR / rel
        dest_md.parent.mkdir(parents=True, exist_ok=True)
        dest_md.write_text(md_text, encoding="utf-8", newline="\n")

        html_rel = Path(rel).with_suffix(".html")
        dest_html = DOCS_DIR / html_rel
        dest_html.write_text(
            render_static_html(f"YingQ AI Context — {rel}", md_text, nav_html),
            encoding="utf-8",
            newline="\n",
        )

    # Homepage index.html: embeds POINTER.md directly + full static URL directory for web AI crawlers
    pointer_text = (REPO_ROOT / "POINTER.md").read_text(encoding="utf-8").rstrip()
    index_body = (
        f"{pointer_text}\n\n"
        f"================================================================================\n"
        f"DIRECT STATIC WEB URLS (FOR WEB AI FETCHERS)\n"
        f"================================================================================\n"
        f"- Single-Page Complete Knowledge Base (HTML): {PAGES_BASE_URL}/full.html\n"
        f"- Single-Page Complete Knowledge Base (Plain Text): {PAGES_BASE_URL}/llms-full.txt\n"
        f"- Identity: {PAGES_BASE_URL}/profile/identity.html\n"
        f"- Preferences & Search Rules: {PAGES_BASE_URL}/profile/preferences.html\n"
        f"- Tech Stack: {PAGES_BASE_URL}/profile/tech-stack.html\n"
        f"- Active Focus: {PAGES_BASE_URL}/projects/active-focus.html\n"
        f"- Portfolio: {PAGES_BASE_URL}/projects/portfolio.html\n"
        f"- Wiki Index: {PAGES_BASE_URL}/wiki/index.html\n"
    )
    (DOCS_DIR / "index.html").write_text(
        render_static_html("YingQ (Mind2Real11) — Personal AI Mini Pointer Card", index_body, nav_html),
        encoding="utf-8",
        newline="\n",
    )

    # Single-page full.html: complete compiled context in one static HTML page
    (DOCS_DIR / "full.html").write_text(
        render_static_html("YingQ (Mind2Real11) — Complete Personal AI Knowledge Base", full_bundle_text, nav_html),
        encoding="utf-8",
        newline="\n",
    )

    # Generate robots.txt (explicitly allowing Googlebot, Google-Extended, GPTBot, ClaudeBot) & sitemap.xml
    robots_txt = (
        "User-agent: *\nAllow: /\n\n"
        "User-agent: Googlebot\nAllow: /\n\n"
        "User-agent: Google-Extended\nAllow: /\n\n"
        "User-agent: GPTBot\nAllow: /\n\n"
        "User-agent: ClaudeBot\nAllow: /\n\n"
        f"Sitemap: {PAGES_BASE_URL}/sitemap.xml\n"
    )
    (DOCS_DIR / "robots.txt").write_text(robots_txt, encoding="utf-8", newline="\n")

    sitemap_urls = [f"{PAGES_BASE_URL}/", f"{PAGES_BASE_URL}/full.html", f"{PAGES_BASE_URL}/llms-full.txt"] + [
        f"{PAGES_BASE_URL}/{Path(r).with_suffix('.html').as_posix()}" for r in all_md_rels if r != "POINTER.md"
    ]
    sitemap_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u}</loc></url>\n" for u in sitemap_urls)
        + "</urlset>\n"
    )
    (DOCS_DIR / "sitemap.xml").write_text(sitemap_xml, encoding="utf-8", newline="\n")

    print(f"Updated {out_file}, synced entrypoints, and generated static Pages in {DOCS_DIR}")


if __name__ == "__main__":
    sync_agent_entrypoints()
    build_bundles_and_pages()
