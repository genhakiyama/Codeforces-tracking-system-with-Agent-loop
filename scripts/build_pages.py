#!/usr/bin/env python3
"""Build a static GitHub Pages site from docs/reports/ and docs/research/.

Uses only the Python 3 standard library. Emits a self-contained static site
with automatic report/research indexing, sidebar navigation, search, dark/light
theme support, C++23 syntax highlighting (highlight.js), and full GitHub-style
LaTeX rendering (```math blocks, $`...`$ inline math, and $...$ via MathJax v3).

Usage:
    python3 scripts/build_pages.py --output _site
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import html
import json
from pathlib import Path
import re
import shutil


def extract_title(md_text: str, fallback: str) -> str:
    for line in md_text.splitlines():
        m = re.match(r"^#\s+(.+)$", line.strip())
        if m:
            return m.group(1).strip()
    return fallback


def extract_date_and_slug(filename: str) -> tuple[str, str]:
    stem = Path(filename).stem
    m = re.match(r"^(\d{4}-\d{2}-\d{2})-(.+)$", stem)
    if m:
        return m.group(1), m.group(2)
    return "", stem


def rewrite_relative_md_links(md_text: str, current_kind: str) -> str:
    """Rewrite relative links between docs/reports/*.md and docs/research/*.md to .html."""
    def repl(m: re.Match) -> str:
        label, target = m.group(1), m.group(2)
        if target.startswith(("http://", "https://", "#", "mailto:")):
            return m.group(0)
        if target.endswith(".md"):
            new_target = target[:-3] + ".html"
            return f"[{label}]({new_target})"
        return m.group(0)

    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl, md_text)


SHARED_CSS = """
:root {
  --bg: #ffffff;
  --bg-sidebar: #f6f8fa;
  --fg: #1f2328;
  --muted: #656d76;
  --border: #d0d7de;
  --accent: #0969da;
  --card-bg: #ffffff;
  --card-hover: #f6f8fa;
}
[data-theme="dark"] {
  --bg: #0d1117;
  --bg-sidebar: #161b22;
  --fg: #e6edf3;
  --muted: #8b949e;
  --border: #30363d;
  --accent: #58a6ff;
  --card-bg: #161b22;
  --card-hover: #1f2937;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans", Helvetica, Arial, sans-serif;
  background: var(--bg);
  color: var(--fg);
  display: flex;
  min-height: 100vh;
}
.sidebar {
  width: 280px;
  flex-shrink: 0;
  background: var(--bg-sidebar);
  border-right: 1px solid var(--border);
  padding: 20px 16px;
  position: sticky;
  top: 0;
  height: 100vh;
  overflow-y: auto;
}
.sidebar-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  margin-bottom: 16px;
}
.brand {
  font-weight: 700;
  font-size: 15px;
  color: var(--fg);
  text-decoration: none;
  line-height: 1.3;
}
.theme-btn {
  border: 1px solid var(--border);
  background: var(--card-bg);
  color: var(--fg);
  border-radius: 6px;
  padding: 4px 8px;
  cursor: pointer;
  font-size: 13px;
}
.nav-section {
  font-size: 11px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--muted);
  margin: 18px 0 8px;
}
.nav-list {
  list-style: none;
  margin: 0;
  padding: 0;
}
.nav-list li { margin-bottom: 4px; }
.nav-list a {
  display: block;
  padding: 6px 8px;
  border-radius: 6px;
  color: var(--fg);
  text-decoration: none;
  font-size: 13px;
  line-height: 1.35;
}
.nav-list a:hover { background: var(--card-hover); color: var(--accent); }
.nav-list a.active {
  background: var(--accent);
  color: #ffffff;
  font-weight: 600;
}
.nav-date {
  display: block;
  font-size: 11px;
  opacity: 0.72;
}
.main {
  flex: 1;
  min-width: 0;
  padding: 32px 40px 64px;
  max-width: 1040px;
}
.markdown-body {
  background: transparent !important;
  color: var(--fg) !important;
}
[data-theme="dark"] .markdown-body table tr {
  background-color: #0d1117;
  border-top-color: #30363d;
}
[data-theme="dark"] .markdown-body table tr:nth-child(2n) {
  background-color: #161b22;
}
[data-theme="dark"] .markdown-body table th,
[data-theme="dark"] .markdown-body table td {
  border-color: #30363d;
}
[data-theme="dark"] .markdown-body pre,
[data-theme="dark"] .markdown-body code {
  background-color: #161b22;
}
.hero {
  border-bottom: 1px solid var(--border);
  padding-bottom: 20px;
  margin-bottom: 28px;
}
.hero h1 { margin: 0 0 8px; font-size: 28px; }
.hero p { margin: 0; color: var(--muted); line-height: 1.6; }
.search-box {
  width: 100%;
  max-width: 420px;
  padding: 8px 12px;
  margin-top: 16px;
  border: 1px solid var(--border);
  border-radius: 8px;
  background: var(--card-bg);
  color: var(--fg);
  font-size: 14px;
}
.card-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 16px;
  margin-bottom: 36px;
}
.card {
  display: block;
  padding: 16px 18px;
  border: 1px solid var(--border);
  border-radius: 10px;
  background: var(--card-bg);
  color: var(--fg);
  text-decoration: none;
  transition: border-color 0.15s ease, background 0.15s ease;
}
.card:hover { border-color: var(--accent); background: var(--card-hover); }
.card-meta { font-size: 12px; color: var(--muted); margin-bottom: 6px; }
.card-title { font-weight: 600; font-size: 15px; line-height: 1.4; }
.badge {
  display: inline-block;
  padding: 2px 7px;
  border-radius: 999px;
  font-size: 11px;
  font-weight: 600;
  border: 1px solid var(--border);
  margin-right: 6px;
}
.gh-display-math {
  overflow-x: auto;
  padding: 6px 0;
}
@media (max-width: 860px) {
  body { flex-direction: column; }
  .sidebar { width: 100%; height: auto; position: static; border-right: none; border-bottom: 1px solid var(--border); }
  .main { padding: 20px 16px 48px; }
}
"""

THEME_SCRIPT = """
(function () {
  const saved = localStorage.getItem('cf-pages-theme');
  if (saved) document.documentElement.setAttribute('data-theme', saved);
  window.toggleTheme = function () {
    const cur = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', cur);
    localStorage.setItem('cf-pages-theme', cur);
  };
})();
"""

DOC_RENDER_SCRIPT = """
(function () {
  const rawMd = JSON.parse(document.getElementById('raw-markdown').textContent);

  // Protect math expressions BEFORE marked.js runs so Markdown never mangles _, *, {, }, \\
  const mathStore = [];
  function stash(latex, display) {
    const id = mathStore.length;
    mathStore.push({ latex, display });
    return display ? `\\n<div data-math-slot="${id}"></div>\\n` : `<span data-math-slot="${id}"></span>`;
  }

  // Temporarily protect non-math fenced code blocks so math regex never touches C++ code
  const codeStore = [];
  let src = rawMd.replace(/(^|\\n)([ \\t]*)(`{3,}|~{3,})([^\\n]*)\\n([\\s\\S]*?)\\n[ \\t]*\\3(?=[ \\t]*(?:\\n|$))/g, (match, lead, indent, fence, lang, body) => {
    const langTrim = lang.trim().toLowerCase();
    if (langTrim === 'math') {
      return lead + indent + stash(body.trim(), true);
    }
    const cid = codeStore.length;
    codeStore.push(match);
    return `${lead}${indent}@@CODE_BLOCK_${cid}@@`;
  });

  // Protect display $$ ... $$ blocks (fallback if any exist)
  src = src.replace(/(^|\\n)\\$\\$\\s*\\n([\\s\\S]*?)\\n\\$\\$(?=[ \\t]*(?:\\n|$))/g, (m, lead, body) => {
    return lead + stash(body.trim(), true);
  });

  // Protect GitHub conflict-free inline math $`...`$
  src = src.replace(/\\$`([^`]+)`\\$/g, (m, body) => stash(body, false));

  // Protect inline code spans `...` before scanning plain $...$
  const inlineCodeStore = [];
  src = src.replace(/`+[^`\\n]+`+/g, (m) => {
    const id = inlineCodeStore.length;
    inlineCodeStore.push(m);
    return `@@INLINE_CODE_${id}@@`;
  });

  // Protect remaining inline $...$
  src = src.replace(/(?<!\\\\)\\$([^$\\n]+?)(?<!\\\\)\\$/g, (m, body) => {
    if (body.startsWith(' ') || body.endsWith(' ')) return m;
    return stash(body, false);
  });

  // Restore inline code and fenced code blocks
  src = src.replace(/@@INLINE_CODE_(\\d+)@@/g, (_, id) => inlineCodeStore[Number(id)]);
  src = src.replace(/@@CODE_BLOCK_(\\d+)@@/g, (_, id) => codeStore[Number(id)]);

  marked.setOptions({ gfm: true, breaks: false });
  const container = document.getElementById('doc-content');
  container.innerHTML = marked.parse(src);

  // Restore math slots as clean text nodes for MathJax
  container.querySelectorAll('[data-math-slot]').forEach((el) => {
    const entry = mathStore[Number(el.getAttribute('data-math-slot'))];
    if (entry.display) {
      el.className = 'gh-display-math';
      el.textContent = '$$' + entry.latex + '$$';
    } else {
      el.textContent = '$' + entry.latex + '$';
    }
  });

  // Convert any remaining ```math blocks (e.g., inside blockquotes) to display math
  container.querySelectorAll('pre code.language-math').forEach((code) => {
    const div = document.createElement('div');
    div.className = 'gh-display-math';
    div.textContent = '$$' + code.textContent.trim() + '$$';
    code.parentElement.replaceWith(div);
  });

  // Syntax highlight code blocks
  if (window.hljs) {
    container.querySelectorAll('pre code').forEach((block) => {
      window.hljs.highlightElement(block);
    });
  }

  // Trigger MathJax typesetting
  function runMathJax() {
    if (window.MathJax && window.MathJax.typesetPromise) {
      window.MathJax.typesetPromise([container]).then(() => {
        window.__PAGES_READY__ = true;
      });
    } else {
      setTimeout(runMathJax, 50);
    }
  }
  runMathJax();
})();
"""


def build_sidebar(
    reports: list[dict],
    research: list[dict],
    prefix: str,
    active_href: str,
) -> str:
    rep_items = []
    for r in reports:
        href = f"{prefix}reports/{r['html_name']}"
        cls = ' class="active"' if href == active_href else ""
        date_span = f'<span class="nav-date">{html.escape(r["date"])}</span>' if r["date"] else ""
        rep_items.append(
            f'<li><a href="{html.escape(href)}"{cls}>{html.escape(r["short_title"])}{date_span}</a></li>'
        )

    res_items = []
    for r in research:
        href = f"{prefix}research/{r['html_name']}"
        cls = ' class="active"' if href == active_href else ""
        res_items.append(
            f'<li><a href="{html.escape(href)}"{cls}>{html.escape(r["short_title"])}</a></li>'
        )

    home_cls = ' class="active"' if active_href == f"{prefix}index.html" else ""
    return f"""
<aside class="sidebar">
  <div class="sidebar-header">
    <a class="brand" href="{html.escape(prefix)}index.html">CF Algorithm Reports</a>
    <button class="theme-btn" type="button" onclick="toggleTheme()" title="Toggle light/dark theme">Theme</button>
  </div>
  <ul class="nav-list">
    <li><a href="{html.escape(prefix)}index.html"{home_cls}>Overview &amp; Index</a></li>
  </ul>
  <div class="nav-section">Deep Reports ({len(reports)})</div>
  <ul class="nav-list">
    {''.join(rep_items)}
  </ul>
  <div class="nav-section">Research Notes ({len(research)})</div>
  <ul class="nav-list">
    {''.join(res_items)}
  </ul>
</aside>
"""


def render_doc_page(
    item: dict,
    sidebar_html: str,
    prefix: str,
) -> str:
    safe_json = json.dumps(item["markdown"]).replace("</", "<\\/")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(item['title'])} — CF Algorithm Reports</title>
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/github-markdown-css/5.5.1/github-markdown.min.css" />
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/styles/github.min.css" />
  <style>{SHARED_CSS}</style>
  <script>{THEME_SCRIPT}</script>
  <script>
    window.MathJax = {{
      tex: {{
        inlineMath: [['$', '$']],
        displayMath: [['$$', '$$']],
        processEscapes: false
      }},
      startup: {{ typeset: false }}
    }};
  </script>
  <script defer src="https://cdn.jsdelivr.net/npm/marked@12.0.2/marked.min.js"></script>
  <script defer src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/highlight.min.js"></script>
  <script defer src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/languages/cpp.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>
</head>
<body>
  {sidebar_html}
  <main class="main">
    <article id="doc-content" class="markdown-body">Loading report...</article>
  </main>
  <script id="raw-markdown" type="application/json">{safe_json}</script>
  <script>
    window.addEventListener('DOMContentLoaded', function () {{
      {DOC_RENDER_SCRIPT}
    }});
  </script>
</body>
</html>
"""


def render_index_page(reports: list[dict], research: list[dict], sidebar_html: str) -> str:
    built_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    rep_cards = []
    for r in reports:
        rep_cards.append(
            f'<a class="card" data-search="{html.escape((r["title"] + " " + r["slug"]).lower())}" href="reports/{html.escape(r["html_name"])}">'
            f'<div class="card-meta"><span class="badge">Report</span>{html.escape(r["date"])}</div>'
            f'<div class="card-title">{html.escape(r["title"])}</div>'
            f'</a>'
        )
    res_cards = []
    for r in research:
        res_cards.append(
            f'<a class="card" data-search="{html.escape((r["title"] + " " + r["slug"]).lower())}" href="research/{html.escape(r["html_name"])}">'
            f'<div class="card-meta"><span class="badge">Research</span>OI Wiki · Chinese NT Papers</div>'
            f'<div class="card-title">{html.escape(r["title"])}</div>'
            f'</a>'
        )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Codeforces Suggested Algorithm System — Reports</title>
  <style>{SHARED_CSS}</style>
  <script>{THEME_SCRIPT}</script>
</head>
<body>
  {sidebar_html}
  <main class="main">
    <header class="hero">
      <h1>Codeforces Suggested Algorithm System</h1>
      <p>Deep competitive programming reports and primary-source research notes (OI Wiki, Chinese National Team Papers, Codeforces, Luogu, and QOJ) with full MathJax rendering and C++23 templates.</p>
      <input id="search" class="search-box" type="search" placeholder="Filter reports and research notes..." oninput="filterCards(this.value)" />
    </header>

    <h2>Deep Algorithm Reports ({len(reports)})</h2>
    <section class="card-grid" id="reports-grid">
      {''.join(rep_cards)}
    </section>

    <h2>Primary Research Notes ({len(research)})</h2>
    <section class="card-grid" id="research-grid">
      {''.join(res_cards)}
    </section>

    <p style="color: var(--muted); font-size: 12px;">Built automatically from <code>docs/</code> on {built_utc}.</p>
  </main>
  <script>
    function filterCards(q) {{
      const term = (q || '').trim().toLowerCase();
      document.querySelectorAll('.card').forEach((card) => {{
        const hay = card.getAttribute('data-search') || '';
        card.style.display = !term || hay.includes(term) ? '' : 'none';
      }});
    }}
    window.__PAGES_READY__ = true;
  </script>
</body>
</html>
"""


def collect_docs(folder: Path, kind: str) -> list[dict]:
    items = []
    if not folder.exists():
        return items
    for md_path in sorted(folder.glob("*.md"), reverse=(kind == "reports")):
        raw = md_path.read_text(encoding="utf-8")
        date_str, slug = extract_date_and_slug(md_path.name)
        title = extract_title(raw, slug.replace("-", " ").title())
        short_title = re.sub(r"^(Deep Algorithm Report|Primary Research Notes?):\s*", "", title)
        rewritten = rewrite_relative_md_links(raw, kind)
        items.append(
            {
                "kind": kind,
                "path": md_path,
                "html_name": md_path.stem + ".html",
                "date": date_str,
                "slug": slug,
                "title": title,
                "short_title": short_title,
                "markdown": rewritten,
            }
        )
    return items


def build_site(docs_dir: Path, output_dir: Path) -> None:
    if output_dir.exists():
        shutil.rmtree(output_dir)
    (output_dir / "reports").mkdir(parents=True, exist_ok=True)
    (output_dir / "research").mkdir(parents=True, exist_ok=True)
    (output_dir / ".nojekyll").write_text("", encoding="utf-8")

    reports = collect_docs(docs_dir / "reports", "reports")
    research = collect_docs(docs_dir / "research", "research")

    index_sidebar = build_sidebar(reports, research, prefix="", active_href="index.html")
    (output_dir / "index.html").write_text(
        render_index_page(reports, research, index_sidebar),
        encoding="utf-8",
    )

    for item in reports:
        href = f"../reports/{item['html_name']}"
        sidebar = build_sidebar(reports, research, prefix="../", active_href=href)
        (output_dir / "reports" / item["html_name"]).write_text(
            render_doc_page(item, sidebar, prefix="../"),
            encoding="utf-8",
        )

    for item in research:
        href = f"../research/{item['html_name']}"
        sidebar = build_sidebar(reports, research, prefix="../", active_href=href)
        (output_dir / "research" / item["html_name"]).write_text(
            render_doc_page(item, sidebar, prefix="../"),
            encoding="utf-8",
        )

    print(
        f"Built GitHub Pages site in {output_dir}: "
        f"{len(reports)} reports, {len(research)} research notes."
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Build GitHub Pages site from docs/.")
    parser.add_argument("--docs", default="docs", help="Source docs directory (default: docs)")
    parser.add_argument("--output", default="_site", help="Output directory (default: _site)")
    args = parser.parse_args()
    build_site(Path(args.docs), Path(args.output))


if __name__ == "__main__":
    main()
