#!/usr/bin/env python3
"""Sync a Codeforces account profile into local workspace files (`data/cf_profile.json` & `.md`).

Uses only the Python standard library — zero external packages required.
Reads `CF_HANDLE` from `.env` (or environment variable / `--handle`).
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

API_BASE = "https://codeforces.com/api"
ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"

# Core competitive programming tags to track gaps against
CORE_TAGS = [
    "implementation",
    "math",
    "greedy",
    "dp",
    "data structures",
    "brute force",
    "constructive algorithms",
    "graphs",
    "sortings",
    "binary search",
    "dfs and similar",
    "trees",
    "strings",
    "number theory",
    "combinatorics",
    "two pointers",
    "bitmasks",
    "dsu",
    "shortest paths",
    "divide and conquer",
    "segment trees",
]


def load_dotenv(env_path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    if not env_path.exists():
        return values
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        values[key.strip()] = val.strip().strip('"').strip("'")
    return values


def resolve_handle(cli_handle: str | None) -> str:
    if cli_handle:
        return cli_handle.strip()
    env_handle = os.environ.get("CF_HANDLE", "").strip()
    if env_handle:
        return env_handle
    dotenv = load_dotenv(ROOT_DIR / ".env")
    handle = dotenv.get("CF_HANDLE", "").strip()
    if not handle:
        raise SystemExit(
            "Error: CF_HANDLE not found. Set CF_HANDLE in .env or pass --handle <handle>."
        )
    return handle


def cf_get(endpoint: str, params: dict[str, Any]) -> Any:
    query = urllib.parse.urlencode(params)
    url = f"{API_BASE}/{endpoint}?{query}"
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Codefores-SuggestedAlgorithmSystem/1.0"},
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code} calling {endpoint}: {body}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Network error calling {endpoint}: {exc}") from exc

    if payload.get("status") != "OK":
        raise RuntimeError(
            f"Codeforces API error on {endpoint}: {payload.get('comment', 'unknown error')}"
        )
    return payload["result"]


def problem_key(problem: dict[str, Any]) -> str:
    contest_id = problem.get("contestId", "")
    index = problem.get("index", "")
    return f"{contest_id}{index}" if contest_id else problem.get("name", "unknown")


def build_profile(handle: str) -> dict[str, Any]:
    user_info = cf_get("user.info", {"handles": handle})[0]
    time.sleep(0.5)

    try:
        rating_history = cf_get("user.rating", {"handle": handle})
    except RuntimeError:
        rating_history = []
    time.sleep(0.5)

    submissions = cf_get("user.status", {"handle": handle, "from": 1, "count": 1000})

    solved_problems: dict[str, dict[str, Any]] = {}
    attempted_unsolved: dict[str, dict[str, Any]] = {}
    verdict_counts: Counter[str] = Counter()
    language_counts: Counter[str] = Counter()
    tag_solved: Counter[str] = Counter()
    tag_failed_only: Counter[str] = Counter()
    rating_bands: Counter[int] = Counter()
    tag_max_rating: dict[str, int] = defaultdict(int)

    for sub in submissions:
        verdict = sub.get("verdict", "UNKNOWN")
        verdict_counts[verdict] += 1
        lang = sub.get("programmingLanguage", "Unknown")
        language_counts[lang] += 1

        prob = sub.get("problem", {})
        pkey = problem_key(prob)
        if verdict == "OK":
            if pkey not in solved_problems:
                solved_problems[pkey] = {
                    "id": pkey,
                    "name": prob.get("name", ""),
                    "rating": prob.get("rating"),
                    "tags": prob.get("tags", []),
                }
        else:
            if pkey not in attempted_unsolved:
                attempted_unsolved[pkey] = {
                    "id": pkey,
                    "name": prob.get("name", ""),
                    "rating": prob.get("rating"),
                    "tags": prob.get("tags", []),
                    "last_verdict": verdict,
                }

    # Remove problems that were eventually solved from attempted_unsolved
    for pkey in list(attempted_unsolved.keys()):
        if pkey in solved_problems:
            del attempted_unsolved[pkey]

    for prob in solved_problems.values():
        p_rating = prob.get("rating")
        if isinstance(p_rating, int):
            band = (p_rating // 200) * 200
            rating_bands[band] += 1
        for tag in prob.get("tags", []):
            tag_solved[tag] += 1
            if isinstance(p_rating, int) and p_rating > tag_max_rating[tag]:
                tag_max_rating[tag] = p_rating

    for prob in attempted_unsolved.values():
        for tag in prob.get("tags", []):
            tag_failed_only[tag] += 1

    current_rating = user_info.get("rating")
    max_rating = user_info.get("maxRating")
    base_rating = current_rating or max_rating or 800
    target_min = max(800, ((base_rating + 100) // 100) * 100)
    target_max = target_min + 200

    # Identify weak / under-practiced core tags
    weak_core_tags = sorted(
        CORE_TAGS,
        key=lambda t: (tag_solved.get(t, 0), -tag_failed_only.get(t, 0)),
    )[:8]

    recent_contests = [
        {
            "contestId": c.get("contestId"),
            "contestName": c.get("contestName"),
            "rank": c.get("rank"),
            "oldRating": c.get("oldRating"),
            "newRating": c.get("newRating"),
            "delta": (c.get("newRating", 0) - c.get("oldRating", 0)),
        }
        for c in rating_history[-5:]
    ]

    return {
        "synced_at_utc": datetime.now(timezone.utc).isoformat(),
        "handle": user_info.get("handle", handle),
        "rank": user_info.get("rank", "unrated"),
        "max_rank": user_info.get("maxRank", "unrated"),
        "rating": current_rating,
        "max_rating": max_rating,
        "recommended_problem_rating_range": [target_min, target_max],
        "preferred_languages": language_counts.most_common(3),
        "total_submissions_analyzed": len(submissions),
        "total_solved_unique": len(solved_problems),
        "total_attempted_unsolved": len(attempted_unsolved),
        "verdict_distribution": dict(verdict_counts.most_common(8)),
        "solved_by_rating_band": {
            f"{k}-{k + 199}": v for k, v in sorted(rating_bands.items())
        },
        "top_solved_tags": tag_solved.most_common(12),
        "weak_or_underpracticed_core_tags": [
            {
                "tag": t,
                "solved": tag_solved.get(t, 0),
                "unsolved_attempts": tag_failed_only.get(t, 0),
                "max_solved_rating": tag_max_rating.get(t),
            }
            for t in weak_core_tags
        ],
        "recent_unsolved_problems": list(attempted_unsolved.values())[:15],
        "recent_contests": recent_contests,
        "solved_problem_ids": sorted(solved_problems.keys()),
    }


def render_markdown(profile: dict[str, Any]) -> str:
    lines: list[str] = [
        f"# Codeforces Profile Snapshot: `{profile['handle']}`",
        "",
        f"- **Synced (UTC):** {profile['synced_at_utc']}",
        f"- **Current Rating / Rank:** {profile['rating']} ({profile['rank']})",
        f"- **Max Rating / Rank:** {profile['max_rating']} ({profile['max_rank']})",
        f"- **Recommended Practice Band:** {profile['recommended_problem_rating_range'][0]}–{profile['recommended_problem_rating_range'][1]}",
        f"- **Solved (last {profile['total_submissions_analyzed']} submissions):** {profile['total_solved_unique']} unique problems",
        f"- **Attempted but Unsolved:** {profile['total_attempted_unsolved']} problems",
    ]

    langs = ", ".join(f"{name} ({cnt})" for name, cnt in profile["preferred_languages"])
    lines.append(f"- **Preferred Languages:** {langs or 'N/A'}")
    lines.append("")

    lines.append("## Verdict Distribution")
    for verdict, cnt in profile["verdict_distribution"].items():
        lines.append(f"- `{verdict}`: {cnt}")
    lines.append("")

    lines.append("## Solved by Rating Band")
    if profile["solved_by_rating_band"]:
        for band, cnt in profile["solved_by_rating_band"].items():
            lines.append(f"- {band}: {cnt}")
    else:
        lines.append("- No rated solved problems recorded yet.")
    lines.append("")

    lines.append("## Strongest Tags (Most Solved)")
    for tag, cnt in profile["top_solved_tags"]:
        lines.append(f"- **{tag}**: {cnt}")
    lines.append("")

    lines.append("## Weak / Under-Practiced Core Tags (Priority for Suggestions)")
    for item in profile["weak_or_underpracticed_core_tags"]:
        lines.append(
            f"- **{item['tag']}**: solved={item['solved']}, "
            f"unsolved_attempts={item['unsolved_attempts']}, "
            f"max_solved_rating={item['max_solved_rating']}"
        )
    lines.append("")

    lines.append("## Recent Unsolved Problems (Good Upsolve Candidates)")
    if profile["recent_unsolved_problems"]:
        for p in profile["recent_unsolved_problems"][:10]:
            tags = ", ".join(p["tags"]) if p["tags"] else "no tags"
            lines.append(
                f"- `{p['id']}` — {p['name']} (rating: {p['rating']}, last: `{p['last_verdict']}`, tags: {tags})"
            )
    else:
        lines.append("- None")
    lines.append("")

    if profile["recent_contests"]:
        lines.append("## Recent Contests")
        for c in profile["recent_contests"]:
            sign = "+" if c["delta"] >= 0 else ""
            lines.append(
                f"- {c['contestName']} — rank {c['rank']}, {c['oldRating']} → {c['newRating']} ({sign}{c['delta']})"
            )
        lines.append("")

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync Codeforces profile into data/")
    parser.add_argument("--handle", help="Override CF_HANDLE from .env")
    args = parser.parse_args()

    handle = resolve_handle(args.handle)
    profile = build_profile(handle)

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    json_path = DATA_DIR / "cf_profile.json"
    md_path = DATA_DIR / "cf_profile.md"

    json_path.write_text(json.dumps(profile, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    md_path.write_text(render_markdown(profile), encoding="utf-8")

    print(
        f"Synced Codeforces profile for {profile['handle']} "
        f"(rating={profile['rating']}, solved={profile['total_solved_unique']}) -> "
        f"{json_path.relative_to(ROOT_DIR)} & {md_path.relative_to(ROOT_DIR)}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
