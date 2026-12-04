#!/usr/bin/env python3
"""Build content JSON assets (and optionally the React GitHub Pages site) from docs/.

Uses only the Python 3 standard library. Reads docs/reports/*.md and
docs/research/*.md and emits:
  - <content_dir>/manifest.json            (lightweight index + corpus stats)
  - <content_dir>/docs/<kind>/<slug>.json  (per-document markdown + TOC)

When --build-site is passed, also runs the Vite React build in web/ to emit
the final static GitHub Pages bundle into --output (default: _site).

Usage:
    python3 scripts/build_pages.py --docs docs --content-out web/public/content
    python3 scripts/build_pages.py --docs docs --output _site --build-site
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import unicodedata


def slugify_heading(text: str) -> str:
    """Create a stable, URL-safe anchor slug for Vietnamese/English headings."""
    cleaned = re.sub(r"`([^`]+)`", r"\1", text)
    cleaned = re.sub(r"\$`([^`]+)`\$|\$([^$]+)\$", "", cleaned)
    cleaned = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cleaned)
    cleaned = re.sub(r"[*_~]", "", cleaned)
    cleaned = cleaned.replace("đ", "d").replace("Đ", "d")
    normalized = unicodedata.normalize("NFKD", cleaned)
    ascii_str = normalized.encode("ascii", "ignore").decode("ascii").lower()
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_str).strip("-")
    return slug or "section"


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


def extract_headings(md_text: str) -> list[dict]:
    """Extract h2/h3 headings outside fenced code blocks for the TOC."""
    headings: list[dict] = []
    seen_ids: dict[str, int] = {}
    in_fence = False
    fence_char = ""

    for line in md_text.splitlines():
        stripped = line.strip()
        fence_match = re.match(r"^(`{3,}|~{3,})", stripped)
        if fence_match:
            ch = fence_match.group(1)[0]
            if not in_fence:
                in_fence = True
                fence_char = ch
            elif ch == fence_char:
                in_fence = False
                fence_char = ""
            continue
        if in_fence:
            continue

        m = re.match(r"^(#{2,3})\s+(.+)$", stripped)
        if not m:
            continue
        level = len(m.group(1))
        raw_text = m.group(2).strip()
        # Strip inline markdown formatting for clean TOC display
        display = re.sub(r"`([^`]+)`", r"\1", raw_text)
        display = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", display)
        display = re.sub(r"[*_]", "", display).strip()
        base_id = slugify_heading(raw_text)
        count = seen_ids.get(base_id, 0)
        seen_ids[base_id] = count + 1
        heading_id = base_id if count == 0 else f"{base_id}-{count}"
        headings.append({"id": heading_id, "text": display, "level": level})

    return headings


def extract_excerpt(md_text: str) -> str:
    """Extract a clean short summary paragraph from the document."""
    in_fence = False
    for block in re.split(r"\n\s*\n", md_text):
        s = block.strip()
        if not s:
            continue
        if s.startswith("```") or s.startswith("~~~"):
            if s.count("```") % 2 == 1 or s.count("~~~") % 2 == 1:
                in_fence = not in_fence
            continue
        if in_fence:
            continue
        if s.startswith(("#", "-", "*", "|", ">", "---", "<")):
            continue
        # Clean markdown syntax for card preview
        clean = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
        clean = re.sub(r"\$`([^`]+)`\$", r"\1", clean)
        clean = re.sub(r"\$([^$]+)\$", r"\1", clean)
        clean = re.sub(r"[*_`]", "", clean)
        clean = re.sub(r"\s+", " ", clean).strip()
        if len(clean) >= 40:
            return clean[:200].rstrip(" ,;:") + ("..." if len(clean) > 200 else "")
    return ""


def extract_tags(md_text: str, slug: str) -> list[str]:
    """Derive concise topic tags from slug and content."""
    tag_map = [
        ("segment-tree-beats", ["Segment Tree Beats", "Data Structures", "Amortized"]),
        ("segment-tree", ["Segment Trees", "Data Structures", "Range Queries"]),
        ("sqrt-decomposition", ["Sqrt Decomposition", "Mo's Algorithm", "Data Structures"]),
        ("complexity-proof", ["Complexity Analysis", "Potential Method", "Math"]),
    ]
    for needle, tags in tag_map:
        if needle in slug:
            return tags

    tags: list[str] = []
    lower = md_text.lower()
    candidates = [
        ("segment tree", "Segment Trees"),
        ("lazy", "Lazy Propagation"),
        ("potential", "Potential Method"),
        ("amortized", "Amortized"),
        ("sqrt", "Sqrt Decomposition"),
        ("dp", "DP"),
        ("graph", "Graphs"),
        ("number theory", "Number Theory"),
    ]
    for needle, label in candidates:
        if needle in lower and label not in tags:
            tags.append(label)
        if len(tags) >= 3:
            break
    return tags or [slug.replace("-", " ").title()]


def count_problems(md_text: str) -> int:
    """Count unique external competitive programming problem links (CF, Luogu, QOJ)."""
    urls = set(
        re.findall(
            r"https?://(?:codeforces\.com/(?:contest/\d+/problem/[A-Za-z0-9]+|problemset/problem/\d+/[A-Za-z0-9]+)|www\.luogu\.com\.cn/problem/[A-Za-z0-9]+|qoj\.ac/problem/\d+)",
            md_text,
        )
    )
    return len(urls)


def count_code_blocks(md_text: str) -> int:
    return len(re.findall(r"(?m)^```(?:cpp|c\+\+|python|bash|json)\b", md_text))


def rewrite_relative_md_links(
    md_text: str,
    current_kind: str,
    filename_to_route: dict[str, str],
) -> str:
    """Rewrite relative links between docs/reports/*.md and docs/research/*.md to SPA hash routes."""
    def repl(m: re.Match) -> str:
        label, target = m.group(1), m.group(2)
        if target.startswith(("http://", "https://", "#", "mailto:")):
            return m.group(0)
        if ".md" in target:
            path_part, _, anchor = target.partition("#")
            fname = Path(path_part).name
            route = filename_to_route.get(fname)
            if route:
                return f"[{label}](#{route})"
        return m.group(0)

    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl, md_text)


def collect_docs(docs_dir: Path) -> tuple[list[dict], list[dict]]:
    raw_items: list[dict] = []
    filename_to_route: dict[str, str] = {}

    for kind in ("reports", "research"):
        folder = docs_dir / kind
        if not folder.exists():
            continue
        for md_path in sorted(folder.glob("*.md"), reverse=(kind == "reports")):
            date_str, slug = extract_date_and_slug(md_path.name)
            route = f"/{kind}/{slug}"
            filename_to_route[md_path.name] = route
            raw_items.append(
                {
                    "kind": kind,
                    "path": md_path,
                    "date": date_str,
                    "slug": slug,
                    "id": f"{kind}/{slug}",
                    "route": route,
                }
            )

    # Index companion links by slug
    by_kind_slug = {(item["kind"], item["slug"]): item["id"] for item in raw_items}

    reports: list[dict] = []
    research: list[dict] = []

    for item in raw_items:
        raw = item["path"].read_text(encoding="utf-8")
        title = extract_title(raw, item["slug"].replace("-", " ").title())
        short_title = re.sub(r"^(Deep Algorithm Report|Primary Research Notes?):\s*", "", title)
        rewritten = rewrite_relative_md_links(raw, item["kind"], filename_to_route)
        words = len(re.findall(r"\S+", raw))
        reading_time_min = max(1, math.ceil(words / 220))
        other_kind = "research" if item["kind"] == "reports" else "reports"
        companion_id = by_kind_slug.get((other_kind, item["slug"]))

        doc = {
            "id": item["id"],
            "kind": item["kind"],
            "slug": item["slug"],
            "route": item["route"],
            "date": item["date"],
            "title": title,
            "shortTitle": short_title,
            "excerpt": extract_excerpt(raw),
            "tags": extract_tags(raw, item["slug"]),
            "wordCount": words,
            "readingTimeMin": reading_time_min,
            "problemCount": count_problems(raw),
            "codeBlockCount": count_code_blocks(raw),
            "companionId": companion_id,
            "headings": extract_headings(raw),
            "markdown": rewritten,
        }
        if item["kind"] == "reports":
            reports.append(doc)
        else:
            research.append(doc)

    return reports, research


def export_content(docs_dir: Path, content_out: Path) -> dict:
    if content_out.exists():
        shutil.rmtree(content_out)
    (content_out / "docs" / "reports").mkdir(parents=True, exist_ok=True)
    (content_out / "docs" / "research").mkdir(parents=True, exist_ok=True)

    reports, research = collect_docs(docs_dir)
    built_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    manifest_items = []
    for doc in [*reports, *research]:
        # Write full payload to individual chunk file
        payload = {
            "id": doc["id"],
            "kind": doc["kind"],
            "slug": doc["slug"],
            "date": doc["date"],
            "title": doc["title"],
            "shortTitle": doc["shortTitle"],
            "tags": doc["tags"],
            "wordCount": doc["wordCount"],
            "readingTimeMin": doc["readingTimeMin"],
            "problemCount": doc["problemCount"],
            "codeBlockCount": doc["codeBlockCount"],
            "companionId": doc["companionId"],
            "headings": doc["headings"],
            "markdown": doc["markdown"],
        }
        doc_path = content_out / "docs" / doc["kind"] / f"{doc['slug']}.json"
        doc_path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")

        # Keep manifest lightweight (no full markdown body)
        manifest_items.append(
            {
                "id": doc["id"],
                "kind": doc["kind"],
                "slug": doc["slug"],
                "date": doc["date"],
                "title": doc["title"],
                "shortTitle": doc["shortTitle"],
                "excerpt": doc["excerpt"],
                "tags": doc["tags"],
                "wordCount": doc["wordCount"],
                "readingTimeMin": doc["readingTimeMin"],
                "problemCount": doc["problemCount"],
                "codeBlockCount": doc["codeBlockCount"],
                "companionId": doc["companionId"],
            }
        )

    manifest = {
        "builtAt": built_utc,
        "stats": {
            "reportCount": len(reports),
            "researchCount": len(research),
            "totalProblems": sum(d["problemCount"] for d in reports),
            "totalReadingMin": sum(d["readingTimeMin"] for d in [*reports, *research]),
        },
        "items": manifest_items,
    }
    (content_out / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print(
        f"Exported content JSON to {content_out}: "
        f"{len(reports)} reports, {len(research)} research notes."
    )
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser(description="Export docs/ content JSON and optionally build the React Pages site.")
    parser.add_argument("--docs", default="docs", help="Source docs directory (default: docs)")
    parser.add_argument(
        "--content-out",
        default="web/public/content",
        help="Output directory for generated JSON content (default: web/public/content)",
    )
    parser.add_argument(
        "--output",
        default="_site",
        help="Output directory for the built static site when --build-site is set (default: _site)",
    )
    parser.add_argument(
        "--build-site",
        action="store_true",
        help="Also run `npm run build` in web/ to build the static site into --output",
    )
    args = parser.parse_args()

    export_content(Path(args.docs), Path(args.content_out))

    if args.build_site:
        out_abs = Path(args.output).resolve()
        subprocess.run(
            ["npm", "run", "build", "--", "--outDir", str(out_abs), "--emptyOutDir"],
            cwd=Path("web"),
            check=True,
        )
        (out_abs / ".nojekyll").write_text("", encoding="utf-8")
        print(f"Built React GitHub Pages site in {out_abs}")


if __name__ == "__main__":
    main()
