"""Autonomous Research -> Author -> Verify -> Judge -> Fix -> Vietnamese Localization workflow.

Implements the `SPEC.md` `/give me report` pipeline (Milestones 1–4):
  1. Load Codeforces profile (`cf-coach`) and resolve target topic.
  2. Collect primary-source research (`research` skill: OI Wiki, Chinese National Team papers,
     Codeforces / Luogu / QOJ, international cross-checks) -> `docs/research/<slug>.md`.
  3. Iteratively author, deterministically verify (docs/ location, GFM compliance, C++23
     compilation, 6–10+ unsolved problems across CF/Luogu/QOJ), and judge against `rubric.md`
     using a fresh-context, read-only Judge -> `docs/reports/<YYYY-MM-DD>-<slug>.md`.
  4. Once verified, localize both `docs/reports/<YYYY-MM-DD>-<slug>.md` and
     `docs/research/<slug>.md` into natural, technically precise Vietnamese (`translation` skill)
     and re-verify GFM compliance, C++23 compilation, citations/URLs, and zero solved overlap.

Usage (ask Antigravity to run this script via `run_workflow`):
  Args example:
    {
      "topic": "segment trees",
      "slug": "",
      "refresh_profile": false,
      "rubric_path": "rubric.md",
      "max_iters": 4,
      "pass_score": 4.0,
      "translate_vi": true
    }
"""

from datetime import date
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug or "algorithm-report"


def load_profile(refresh: bool) -> dict:
    profile_json = Path("data/cf_profile.json")
    profile_md = Path("data/cf_profile.md")
    if refresh or not profile_json.exists() or not profile_md.exists():
        log("Syncing Codeforces profile via scripts/sync_cf_profile.py ...")
        subprocess.run(
            ["python3", "scripts/sync_cf_profile.py"],
            check=True,
        )
    return json.loads(profile_json.read_text(encoding="utf-8"))


def select_default_topic(profile: dict) -> str:
    weak_tags = profile.get("weak_or_underpracticed_core_tags") or []
    if weak_tags:
        return str(weak_tags[0]["tag"])
    unsolved = profile.get("recent_unsolved_problems") or []
    if unsolved:
        item = unsolved[0]
        return f"{item['id']} ({item.get('name', 'upsolve')})"
    return "segment trees"


def extract_cf_problem_ids(markdown_text: str) -> set[str]:
    """Extract Codeforces problem IDs (e.g. 1234A) from problemset/contest URLs."""
    ids = set()
    for contest, index in re.findall(
        r"codeforces\.com/(?:problemset/problem|contest)/(\d+)/(?:problem/)?([A-Za-z][A-Za-z0-9]*)",
        markdown_text,
    ):
        ids.add(f"{contest}{index.upper()}")
    return ids


def extract_luogu_problem_ids(markdown_text: str) -> set[str]:
    """Extract Luogu problem IDs (e.g. P3372, CF438D) from luogu.com.cn URLs."""
    return {
        pid.upper()
        for pid in re.findall(r"luogu\.com\.cn/problem/([A-Za-z0-9_]+)", markdown_text)
    }


def extract_qoj_problem_ids(markdown_text: str) -> set[str]:
    """Extract QOJ problem IDs (e.g. QOJ1234) from qoj.ac URLs."""
    return {
        f"QOJ{pid}"
        for pid in re.findall(r"qoj\.ac/(?:contest/\d+/)?problem/(\d+)", markdown_text)
    }


def extract_all_problem_ids(markdown_text: str) -> dict[str, set[str]]:
    """Extract problem IDs across Codeforces, Luogu, and QOJ."""
    return {
        "codeforces": extract_cf_problem_ids(markdown_text),
        "luogu": extract_luogu_problem_ids(markdown_text),
        "qoj": extract_qoj_problem_ids(markdown_text),
    }


def extract_https_urls(markdown_text: str) -> set[str]:
    """Extract normalized https:// URLs from Markdown for citation preservation checks."""
    urls: set[str] = set()
    for raw in re.findall(r"https://[^\s<>)\]]+", markdown_text):
        cleaned = raw.rstrip(".,;:!?'\"`")
        if cleaned:
            urls.add(cleaned)
    return urls


def is_within_docs(path: Path) -> bool:
    """Return True iff `path` resolves inside the workspace's `docs/` directory."""
    docs_root = Path("docs").resolve()
    resolved = path.resolve()
    return resolved == docs_root or docs_root in resolved.parents


def _count_table_columns(row: str) -> int:
    """Count GFM table columns in a row (splitting on unescaped `|`)."""
    stripped = row.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|") and not stripped.endswith("\\|"):
        stripped = stripped[:-1]
    cells = re.split(r"(?<!\\)\|", stripped)
    return len(cells)


def check_gfm_compliance(path: Path) -> list[str]:
    """Check `SPEC.md` §3 GitHub Flavored Markdown (GFM) rules deterministically."""
    if not path.exists():
        return [f"Missing file for GFM check: `{path}`."]

    lines = path.read_text(encoding="utf-8").splitlines()
    issues: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    fence_open_line = 0
    fence_lang = ""

    table_sep_re = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$")
    fence_re = re.compile(r"^\s{0,3}(`{3,}|~{3,})(.*)$")

    i = 0
    n = len(lines)
    while i < n:
        line_no = i + 1
        line = lines[i]
        m_fence = fence_re.match(line)

        if in_fence:
            if (
                m_fence
                and m_fence.group(1)[0] == fence_char
                and len(m_fence.group(1)) >= fence_len
                and m_fence.group(2).strip() == ""
            ):
                if fence_lang == "math" and i + 1 < n and lines[i + 1].strip() != "":
                    issues.append(
                        f"{path}:{line_no}: Missing blank line after closing ```math block."
                    )
                in_fence = False
                fence_lang = ""
            i += 1
            continue

        if m_fence:
            in_fence = True
            fence_char = m_fence.group(1)[0]
            fence_len = len(m_fence.group(1))
            fence_open_line = line_no
            fence_lang = m_fence.group(2).strip().split()[0].lower() if m_fence.group(2).strip() else ""
            if not fence_lang:
                issues.append(
                    f"{path}:{line_no}: Fenced code block is missing a language identifier (e.g. ```cpp, ```math)."
                )
            if fence_lang == "math" and i > 0 and lines[i - 1].strip() != "" and not lines[i - 1].lstrip().startswith(">"):
                issues.append(
                    f"{path}:{line_no}: Missing blank line before opening ```math block."
                )
            i += 1
            continue

        # Outside fenced code blocks: strip plain inline code spans (preserving $`...`$)
        scrubbed_for_prose = re.sub(r"(?<!\$)`[^`]+`(?!\$)", "", line)

        if "file:///" in scrubbed_for_prose:
            issues.append(
                f"{path}:{line_no}: Local `file:///` link found; use repository-relative links or `https://` URLs."
            )

        if re.search(r"(?<!\\)\$\$", scrubbed_for_prose):
            issues.append(
                f"{path}:{line_no}: Display math uses `$$`; `SPEC.md` §3 requires ```math fenced code blocks instead of `$$`."
            )

        if re.search(r"<summary\b[^>]*>.*?\$[^$]+\$.*?</summary>", line, flags=re.IGNORECASE):
            issues.append(
                f"{path}:{line_no}: LaTeX math inside raw HTML `<summary>` tag does not render on GitHub."
            )

        if re.search(r"(\*\*\$|\$\*\*|(?<!\*)\*\$|\$\*(?!\*))", scrubbed_for_prose):
            issues.append(
                f"{path}:{line_no}: Markdown emphasis marker (`**` or `*`) touches `$` math delimiter."
            )

        # Check plain $...$ inline math (excluding valid $`...`$ and escaped \$)
        no_backtick_math = re.sub(r"\$`[^`]+`\$", "", scrubbed_for_prose)
        no_escaped_dollar = re.sub(r"\\\$", "", no_backtick_math)
        for match in re.finditer(r"(?<!\$)\$(?!\$)([^$\n]+?)(?<!\$)\$(?!\$)", no_escaped_dollar):
            expr = match.group(1)
            if expr.startswith(" ") or expr.endswith(" "):
                issues.append(
                    f"{path}:{line_no}: Space immediately inside `$` delimiter (`${expr}$`)."
                )
            elif re.search(r"[_*{}\\|]", expr):
                issues.append(
                    f"{path}:{line_no}: Plain inline math `${expr}$` contains special character (`_`, `*`, `{{`, `}}`, `\\`, or `|`); use $`...`$ syntax."
                )

        # Detect GFM table starting at line i (header at i, separator at i+1)
        if i + 1 < n and "|" in line and table_sep_re.match(lines[i + 1]):
            if i > 0 and lines[i - 1].strip() != "":
                issues.append(f"{path}:{line_no}: Missing blank line before GFM table.")
            expected_cols = _count_table_columns(line)
            sep_cols = _count_table_columns(lines[i + 1])
            if sep_cols != expected_cols:
                issues.append(
                    f"{path}:{line_no + 1}: GFM table separator has {sep_cols} columns, expected {expected_cols}."
                )
            j = i + 2
            while j < n and lines[j].strip() != "" and "|" in lines[j] and not fence_re.match(lines[j]):
                row_cols = _count_table_columns(lines[j])
                if row_cols != expected_cols:
                    issues.append(
                        f"{path}:{j + 1}: GFM table row has {row_cols} columns, expected {expected_cols} "
                        "(check for unescaped `|` inside table cells; use `\\lvert ... \\rvert`, `\\mid`, or `\\|`)."
                    )
                j += 1
            if j < n and lines[j].strip() != "":
                issues.append(f"{path}:{j}: Missing blank line after GFM table.")
            i = j
            continue

        i += 1

    if in_fence:
        issues.append(f"{path}:{fence_open_line}: Unclosed fenced code block.")

    return issues


def verify_cpp23_blocks(report_path: Path) -> list[str]:
    """Compile-check standalone `cpp` fenced blocks in `report_path` under `-std=c++23`."""
    if not report_path.exists():
        return [f"Missing report file for C++23 verification: `{report_path}`."]

    text = report_path.read_text(encoding="utf-8")
    blocks = re.findall(r"```(?:cpp|c\+\+)\s*\n(.*?)```", text, flags=re.DOTALL | re.IGNORECASE)
    if not blocks:
        return [f"Report `{report_path}` contains no `cpp` fenced code blocks (`SPEC.md` §3.5)."]

    compiler = shutil.which("g++") or shutil.which("clang++")
    if not compiler:
        return []

    standalone = [b for b in blocks if "#include" in b and re.search(r"\bint\s+main\s*\(", b)]
    syntax_only = False
    targets = standalone
    if not targets:
        targets = [b for b in blocks if "#include" in b]
        syntax_only = True
    if not targets:
        return []

    failures: list[str] = []
    with tempfile.TemporaryDirectory(prefix="cf_cpp23_") as tmpdir:
        for idx, code in enumerate(targets, start=1):
            src = Path(tmpdir) / f"snippet_{idx}.cpp"
            src.write_text(code, encoding="utf-8")
            cmd = [compiler, "-std=c++23", "-O2", "-Wall", "-Wextra", str(src)]
            if syntax_only:
                cmd.append("-fsyntax-only")
            else:
                cmd.extend(["-o", str(Path(tmpdir) / f"snippet_{idx}")])
            proc = subprocess.run(cmd, capture_output=True, text=True)
            if proc.returncode != 0:
                stderr_preview = (proc.stderr or proc.stdout).strip().splitlines()[:8]
                failures.append(
                    f"C++23 compilation failed for code block #{idx} in `{report_path}`: "
                    + " | ".join(stderr_preview)
                )
    return failures


def verify_report_deterministically(
    research_path: Path,
    report_path: Path,
    solved_ids: set[str],
    reported_path_str: str = "",
) -> tuple[bool, list[str]]:
    """Run deterministic `docs/` location, GFM, C++23, and unsolved-problem checks."""
    failures: list[str] = []
    if not is_within_docs(research_path):
        failures.append(f"Research path `{research_path}` must be stored inside `docs/`.")
    if not is_within_docs(report_path):
        failures.append(f"Report path `{report_path}` must be stored inside `docs/`.")
    if reported_path_str and not is_within_docs(Path(reported_path_str)):
        failures.append(
            f"Author returned report path `{reported_path_str}` outside `docs/`; "
            f"all reports must be stored inside `docs/` (expected `{report_path}`)."
        )
    if not research_path.exists():
        failures.append(f"Missing research notes file: `{research_path}`.")
    if not report_path.exists():
        failures.append(f"Missing report file: `{report_path}`.")
        return False, failures

    report_text = report_path.read_text(encoding="utf-8")
    all_ids = extract_all_problem_ids(report_text)
    cf_ids = all_ids["codeforces"]
    total_problems = len(cf_ids) + len(all_ids["luogu"]) + len(all_ids["qoj"])

    leaked_solved = sorted(cf_ids & solved_ids)
    if leaked_solved:
        failures.append(
            "Report references Codeforces problem ID(s) already in `data/cf_profile.json` "
            f"`solved_problem_ids`: {', '.join(leaked_solved)}."
        )
    if total_problems < 6:
        failures.append(
            f"Report contains only {total_problems} curated problem URL(s) "
            f"(CF={len(cf_ids)}, Luogu={len(all_ids['luogu'])}, QOJ={len(all_ids['qoj'])}); "
            "`SPEC.md` §3.6 requires a minimum of 6–10 unsolved problems."
        )

    failures.extend(check_gfm_compliance(research_path))
    failures.extend(check_gfm_compliance(report_path))
    failures.extend(verify_cpp23_blocks(report_path))
    return len(failures) == 0, failures


def verify_translation_preservation(
    research_path: Path,
    report_path: Path,
    solved_ids: set[str],
    expected_report_problems: dict[str, set[str]],
    expected_report_urls: set[str],
    expected_research_urls: set[str],
) -> tuple[bool, list[str]]:
    """Re-verify GFM, C++23, solved exclusion, and intact problem IDs/URLs after Vietnamese localization."""
    ok, failures = verify_report_deterministically(
        research_path=research_path,
        report_path=report_path,
        solved_ids=solved_ids,
    )
    if report_path.exists():
        vi_report_text = report_path.read_text(encoding="utf-8")
        vi_problems = extract_all_problem_ids(vi_report_text)
        for platform in ("codeforces", "luogu", "qoj"):
            missing = sorted(expected_report_problems[platform] - vi_problems[platform])
            if missing:
                failures.append(
                    f"Vietnamese report dropped {platform} problem ID(s): {', '.join(missing)}."
                )
        missing_report_urls = sorted(expected_report_urls - extract_https_urls(vi_report_text))
        if missing_report_urls:
            failures.append(
                f"Vietnamese report dropped {len(missing_report_urls)} citation/problem URL(s): "
                + ", ".join(missing_report_urls[:5])
            )
    if research_path.exists():
        vi_research_text = research_path.read_text(encoding="utf-8")
        missing_research_urls = sorted(expected_research_urls - extract_https_urls(vi_research_text))
        if missing_research_urls:
            failures.append(
                f"Vietnamese research notes dropped {len(missing_research_urls)} URL(s): "
                + ", ".join(missing_research_urls[:5])
            )
    return ok and len(failures) == 0, failures


# ---------------------------------------------------------------------------
# Configuration from Args
# ---------------------------------------------------------------------------
topic = str(args.get("topic", "")).strip()
slug_arg = str(args.get("slug", "")).strip()
refresh_profile = bool(args.get("refresh_profile", False))
rubric_path_str = str(args.get("rubric_path", "rubric.md")).strip() or "rubric.md"
max_iters = int(args.get("max_iters", 4))
pass_score = float(args.get("pass_score", 4.0))
translate_vi = bool(args.get("translate_vi", True))
max_translation_iters = int(args.get("max_translation_iters", 2))

# ---------------------------------------------------------------------------
# Phase 0: Load CF Profile (`cf-coach`) & Resolve Target Topic / Paths
# ---------------------------------------------------------------------------
phase("Profile & Target")
profile = load_profile(refresh=refresh_profile)
solved_problem_ids = {str(pid).upper() for pid in profile.get("solved_problem_ids", [])}

if not topic:
    topic = select_default_topic(profile)
    log(f"No topic provided; selected highest-priority profile target: {topic}")
else:
    log(f"Target topic: {topic}")

slug = slugify(slug_arg or topic)
today_str = date.today().isoformat()
research_rel = Path("docs/research") / f"{slug}.md"
report_rel = Path("docs/reports") / f"{today_str}-{slug}.md"
log(f"Research path: {research_rel} | Report path: {report_rel}")

# ---------------------------------------------------------------------------
# Phase 1: Load Canonical Rubric (`rubric.md`)
# ---------------------------------------------------------------------------
phase("Load Rubric")
rubric_file = Path(rubric_path_str)
if not rubric_file.exists():
    raise FileNotFoundError(
        f"Canonical rubric file not found at `{rubric_file}`. "
        "Create `rubric.md` aligned with `SPEC.md` before running this workflow."
    )
rubric = rubric_file.read_text(encoding="utf-8")
log(f"Loaded evaluation rubric from `{rubric_file}` ({len(rubric)} chars).")

# ---------------------------------------------------------------------------
# Phase 2: Primary-Source Research (`research` skill)
# ---------------------------------------------------------------------------
phase("Primary Research")
RESEARCH_SCHEMA = {
    "type": "object",
    "properties": {
        "research_path": {"type": "string"},
        "oi_wiki_urls": {"type": "array", "items": {"type": "string"}},
        "chinese_papers": {"type": "array", "items": {"type": "string"}},
        "summary": {"type": "string"},
    },
    "required": ["research_path", "oi_wiki_urls", "chinese_papers", "summary"],
}

research_result = await agent(
    f"""Read `SPEC.md` and `.agents/skills/research/SKILL.md` and follow them to collect
primary-source material for: **{topic}**

Follow the exact Source Priority Order from `SPEC.md` §2.3:
1. OI Wiki (`https://oi-wiki.org/`) — canonical definitions, proofs, variants, complexity.
2. Chinese National Team Papers (国家集训队论文 / NOI & IOI China papers) — cite author, year, and paper title.
3. Official Codeforces API & Editorials (`https://codeforces.com/apiHelp`), Luogu (`https://www.luogu.com.cn/`), and QOJ (`https://qoj.ac/`) — verified problem metadata, constraints, difficulty/ratings, and canonical tags.
4. International Cross-Checks (CP-Algorithms, USACO Guide) — only to supplement/cross-verify.

Strictly follow `SPEC.md` §3 GitHub Flavored Markdown (GFM) Compliance in `{research_rel}`:
- Repository-relative links or `https://` URLs only (never `file:///`).
- Display equations MUST use fenced ```` ```math ```` blocks surrounded by blank lines (never `$$`).
- Inline math containing `_`, `*`, `{{`, `}}`, `\\`, or `|` MUST use GitHub's `$`...`$` backtick inline math syntax; never wrap `$` directly with `**` or `*`, and never place math inside raw HTML tags like `<summary>`.
- Tables MUST have blank lines before/after, consistent column counts, and zero unescaped `|` inside cells (use `\\lvert ... \\rvert` or `\\mid` in math, `\\|` in text).
- Every fenced code block MUST specify a language identifier and be properly closed.

Save raw cited research notes to `{research_rel}` (overwrite if refreshing).
Return the saved file path, OI Wiki URLs found, Chinese papers cited, and a concise summary.""",
    schema=RESEARCH_SCHEMA,
    role="Researcher",
)
log(
    f"Research complete: {research_result['research_path']} "
    f"(OI Wiki={len(research_result['oi_wiki_urls'])}, "
    f"Chinese papers={len(research_result['chinese_papers'])})"
)

# ---------------------------------------------------------------------------
# Phase 3: Iterative Author -> Verify -> Judge -> Fix Loop
# ---------------------------------------------------------------------------
author_instructions = (
    "You are the Deep Algorithm Report Author for Codefores-SuggestedAlgorithmSystem. "
    "Always follow `SPEC.md`, `AGENTS.md`, and `.agents/skills/cf-coach/SKILL.md`. "
    "Read `data/cf_profile.md`, `data/cf_profile.json` (`solved_problem_ids`), and "
    f"`{research_rel}` before writing or revising `{report_rel}`. "
    "All generated reports MUST be stored inside the `docs/` folder (specifically `docs/reports/<YYYY-MM-DD>-<slug>.md`). "
    "Every report must include all 7 required sections from `SPEC.md` §3:\n"
    "1. Executive Context & Personalization\n"
    "2. Progressive Intuition (Hint-First when analyzing a problem)\n"
    "3. Formal Theory & Proofs (OI Wiki + Chinese National Team papers)\n"
    "4. Variants, Extensions & Constant-Factor Optimizations\n"
    "5. Idiomatic Reference Implementation (`C++23`) & Pitfall Guardrails\n"
    "6. Curated Topic Problemset (6-10+ unsolved problems sourced across Codeforces, Luogu "
    "(`https://www.luogu.com.cn/`), and QOJ (`https://qoj.ac/`), strictly excluding all Codeforces "
    "IDs in `solved_problem_ids` from `data/cf_profile.json`, organized into Foundational / Core "
    "Target Band / Stretch tiers, each with Platform & Problem ID with direct URL, Rating / Difficulty, "
    "Specific Variant / Sub-technique Tested, and 1-line non-spoiler starting hint)\n"
    "7. Primary Source Citations (OI Wiki, Chinese National Team papers, Codeforces / Luogu / QOJ)\n"
    f"Strictly enforce `SPEC.md` §3 GitHub Flavored Markdown (GFM) Compliance in BOTH `{report_rel}` "
    f"and `{research_rel}`: repo-relative or `https://` links only (no `file:///`), fenced ```` ```math ```` "
    "blocks for display equations (never `$$`), `$`...`$` syntax for inline math containing `_`, `*`, "
    "`{`, `}`, `\\`, or `|`, no emphasis touching `$`, no LaTeX inside raw HTML tags, blank-line-separated "
    "tables with zero unescaped `|` inside cells, and language-tagged closed code fences.\n"
    "Before finishing each turn:\n"
    "- Compile-test the `C++23` reference code using `g++ -std=c++23` or `clang++ -std=c++23` writing any "
    "temporary binary strictly to `/tmp` (never leave binaries in the workspace).\n"
    "- Verify zero overlap between Section 6 problem IDs and `solved_problem_ids` in `data/cf_profile.json`.\n"
    "- Respect workspace hygiene (`SPEC.md` §5 and `AGENTS.md`)."
)
author = agent(author_instructions, role="Report Author")

AUTHOR_SCHEMA = {
    "type": "object",
    "properties": {
        "report_path": {"type": "string"},
        "research_path": {"type": "string"},
        "files_changed": {"type": "array", "items": {"type": "string"}},
        "commands_run": {"type": "array", "items": {"type": "string"}},
        "cpp23_compiled": {"type": "boolean"},
        "unsolved_verified": {"type": "boolean"},
        "sections_complete": {"type": "boolean"},
        "summary": {"type": "string"},
    },
    "required": [
        "report_path",
        "research_path",
        "files_changed",
        "commands_run",
        "cpp23_compiled",
        "unsolved_verified",
        "sections_complete",
        "summary",
    ],
}

JUDGE_SCHEMA = {
    "type": "object",
    "properties": {
        "criteria": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "name": {"type": "string"},
                    "weight": {"type": "number"},
                    "evidence": {"type": "string"},
                    "justification": {"type": "string"},
                    "score": {"type": "number"},
                },
                "required": ["name", "weight", "evidence", "justification", "score"],
            },
        },
        "weighted_score": {"type": "number"},
        "verdict": {
            "type": "string",
            "enum": [
                "EXCELLENT",
                "GOOD",
                "ACCEPTABLE",
                "NEEDS IMPROVEMENT",
                "INSUFFICIENT",
            ],
        },
        "confidence": {
            "type": "string",
            "enum": ["high", "medium", "low"],
        },
        "summary": {"type": "string"},
        "issues": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["criteria", "weighted_score", "verdict", "confidence", "summary", "issues"],
}

feedback = (
    f"Initial report generation for topic `{topic}`.\n"
    f"Primary research notes: `{research_rel}`\n"
    f"Research summary: {research_result['summary']}"
)
passed = False
last_judge = None
completed_iters = 0

for iteration in range(1, max_iters + 1):
    completed_iters = iteration
    phase(f"Iteration {iteration} / {max_iters}")

    author_result = await author(
        f"""Target topic: {topic}
Research notes path: {research_rel}
Target report path: {report_rel}

Feedback to address:
{feedback}

Write or revise `{report_rel}` (and update `{research_rel}` if additional citations are needed),
run C++23 compilation and unsolved-problem verification checks, and return exact results.""",
        schema=AUTHOR_SCHEMA,
    )
    log(
        f"[Iter {iteration}] Author finished: cpp23_compiled={author_result['cpp23_compiled']} "
        f"unsolved_verified={author_result['unsolved_verified']} "
        f"sections_complete={author_result['sections_complete']} "
        f"files={len(author_result['files_changed'])}"
    )

    det_ok, det_failures = verify_report_deterministically(
        research_path=research_rel,
        report_path=report_rel,
        solved_ids=solved_problem_ids,
        reported_path_str=author_result["report_path"],
    )
    if det_failures:
        log(f"[Iter {iteration}] Deterministic checks flagged {len(det_failures)} issue(s).")

    # Fresh-context, read-only Judge — NEVER pass `pass_score` or any target threshold!
    judge_result = await agent(
        f"""You are an independent Expert Judge operating with fresh context in read-only mode.
Inspect the actual files in the workspace (`SPEC.md`, `data/cf_profile.md`, `data/cf_profile.json`,
`{research_rel}`, and `{report_rel}`) and evaluate the work objectively against the canonical
rubric below. Cite exact file paths and line numbers for every finding. Do not modify any files.

[TARGET]
Topic: {topic}
Research notes: {research_rel}
Report path: {report_rel}
[/TARGET]

[AUTHOR REPORT]
Summary: {author_result['summary']}
Files changed: {author_result['files_changed']}
Commands run: {author_result['commands_run']}
C++23 compiled: {author_result['cpp23_compiled']}
Unsolved verified: {author_result['unsolved_verified']}
Sections complete: {author_result['sections_complete']}
Deterministic check failures: {det_failures}
[/AUTHOR REPORT]

[EVALUATION RUBRIC ({rubric_file})]
{rubric}
[/EVALUATION RUBRIC]

Instructions:
1. For each criterion in the rubric, record concrete evidence and justification BEFORE assigning a 1-5 score.
2. Apply all Hard-Fail Caps strictly if triggered.
3. Compute `weighted_score` accurately as `sum(weight * score)` and run a self-verification check.
4. List concrete, actionable issues (with exact file paths and line numbers) for any criterion below 5.0.""",
        schema=JUDGE_SCHEMA,
        role=f"Judge #{iteration}",
        type_name="research",
    )
    last_judge = judge_result

    log(
        f"[Iter {iteration}] Judge verdict={judge_result['verdict']} "
        f"score={judge_result['weighted_score']:.2f} "
        f"confidence={judge_result['confidence']} "
        f"issues={len(judge_result['issues'])}"
    )

    checks_ok = (
        author_result["cpp23_compiled"]
        and author_result["unsolved_verified"]
        and author_result["sections_complete"]
        and det_ok
    )
    if checks_ok and judge_result["weighted_score"] >= pass_score:
        passed = True
        log(f"Loop converged on iteration {iteration}.")
        break

    next_feedback = []
    if not author_result["cpp23_compiled"]:
        next_feedback.append("C++23 reference code failed to compile — fix and re-verify with -std=c++23.")
    if not author_result["unsolved_verified"]:
        next_feedback.append(
            "Unsolved problem verification failed — ensure every Section 6 problem is verified and excluded from `solved_problem_ids`."
        )
    if not author_result["sections_complete"]:
        next_feedback.append("Report is missing required section(s) from `SPEC.md` §3 — complete all 7 sections.")
    if det_failures:
        next_feedback.append("Deterministic guardrail failures:")
        next_feedback.extend(f"- {item}" for item in det_failures)
    if judge_result["issues"]:
        next_feedback.append("Judge issues to resolve:")
        next_feedback.extend(f"- {issue}" for issue in judge_result["issues"])
    feedback = "\n".join(next_feedback) or "Address remaining quality gaps from `rubric.md`."

del author

# ---------------------------------------------------------------------------
# Phase 4: Post-Verification Vietnamese Localization (`translation` skill)
# ---------------------------------------------------------------------------
localized_vi = False
translation_issues: list[str] = []

if passed and translate_vi:
    phase("Vietnamese Localization")
    en_report_text = report_rel.read_text(encoding="utf-8")
    en_research_text = research_rel.read_text(encoding="utf-8")
    en_report_problems = extract_all_problem_ids(en_report_text)
    en_report_urls = extract_https_urls(en_report_text)
    en_research_urls = extract_https_urls(en_research_text)

    TRANSLATION_SCHEMA = {
        "type": "object",
        "properties": {
            "report_path": {"type": "string"},
            "research_path": {"type": "string"},
            "cpp23_compiled": {"type": "boolean"},
            "gfm_verified": {"type": "boolean"},
            "summary": {"type": "string"},
        },
        "required": ["report_path", "research_path", "cpp23_compiled", "gfm_verified", "summary"],
    }

    translator_instructions = (
        "You are the Technical Vietnamese Localizer for Codefores-SuggestedAlgorithmSystem. "
        "Read `SPEC.md` (§2.6, §3 GFM Compliance, Milestone 4) and `.agents/skills/translation/SKILL.md` "
        "before editing. Rewrite BOTH `{report_rel}` and `{research_rel}` into natural, technically "
        "precise Vietnamese using a consistent competitive programming glossary.\n"
        "Strict preservation rules:\n"
        "- Preserve 100% of mathematical proofs, equations, complexity bounds, citations, author/paper "
        "titles, `https://` URLs, repository-relative links, problem IDs (Codeforces/Luogu/QOJ), and "
        "`C++23` code semantics.\n"
        "- Maintain full `SPEC.md` §3 GitHub Flavored Markdown (GFM) compliance (fenced ```` ```math ```` "
        "display blocks, no `$$`, `$`...`$` inline math for special characters, no `file:///`, no emphasis "
        "touching `$`, no LaTeX in raw HTML, blank-line-separated tables with zero unescaped `|` in cells).\n"
        "- Re-compile-test the `C++23` reference code with `-std=c++23` to `/tmp` after translation "
        "(leave zero binaries in the workspace)."
    ).format(report_rel=report_rel, research_rel=research_rel)
    translator = agent(translator_instructions, role="Vietnamese Translator")

    trans_feedback = (
        f"Translate the verified English report `{report_rel}` and research notes `{research_rel}` "
        "into natural, technically precise Vietnamese per `SPEC.md` §2.6 and Milestone 4."
    )

    for t_iter in range(1, max_translation_iters + 1):
        trans_result = await translator(
            f"""Target files to localize in place:
- Report: `{report_rel}`
- Research notes: `{research_rel}`

Instructions / issues to address:
{trans_feedback}

Preserve all proofs, equations, URLs, problem IDs, GFM formatting, and C++23 code semantics.
Run C++23 compilation verification to `/tmp` and return exact results.""",
            schema=TRANSLATION_SCHEMA,
        )
        trans_ok, trans_failures = verify_translation_preservation(
            research_path=research_rel,
            report_path=report_rel,
            solved_ids=solved_problem_ids,
            expected_report_problems=en_report_problems,
            expected_report_urls=en_report_urls,
            expected_research_urls=en_research_urls,
        )
        log(
            f"[Vi Iter {t_iter}] Translator finished: cpp23_compiled={trans_result['cpp23_compiled']} "
            f"gfm_verified={trans_result['gfm_verified']} det_failures={len(trans_failures)}"
        )
        if trans_result["cpp23_compiled"] and trans_ok:
            localized_vi = True
            translation_issues = []
            log(f"Vietnamese localization verified on iteration {t_iter}.")
            break

        translation_issues = list(trans_failures)
        if not trans_result["cpp23_compiled"]:
            translation_issues.insert(0, "C++23 reference code failed to compile after Vietnamese localization.")
        trans_feedback = "Fix the following post-translation verification failures:\n" + "\n".join(
            f"- {item}" for item in translation_issues
        )

    del translator

phase("Result")
if not passed:
    status = "MAX_ITERS_REACHED"
elif translate_vi and not localized_vi:
    status = "TRANSLATION_CHECK_FAILED"
else:
    status = "PASSED"

print(
    {
        "status": status,
        "topic": topic,
        "research_path": str(research_rel),
        "report_path": str(report_rel),
        "rubric_path": str(rubric_file),
        "iterations": completed_iters,
        "final_score": last_judge["weighted_score"] if last_judge else None,
        "final_verdict": last_judge["verdict"] if last_judge else None,
        "remaining_issues": last_judge["issues"] if last_judge else [],
        "localized_vi": localized_vi,
        "translation_issues": translation_issues,
    }
)
