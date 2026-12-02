"""Autonomous Research -> Author -> Verify -> Judge -> Fix workflow for Antigravity `run_workflow`.

Implements the `SPEC.md` `/give me report` pipeline and evaluates every iteration
against the canonical `rubric.md` using a fresh-context, read-only Judge.

Usage (ask Antigravity to run this script via `run_workflow`):
  Args example:
    {
      "topic": "segment trees",
      "slug": "",
      "refresh_profile": false,
      "rubric_path": "rubric.md",
      "max_iters": 4,
      "pass_score": 4.0
    }
"""

from datetime import date
import json
from pathlib import Path
import re
import subprocess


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


def is_within_docs(path: Path) -> bool:
    """Return True iff `path` resolves inside the workspace's `docs/` directory."""
    docs_root = Path("docs").resolve()
    resolved = path.resolve()
    return resolved == docs_root or docs_root in resolved.parents


def verify_report_deterministically(
    research_path: Path,
    report_path: Path,
    solved_ids: set[str],
    reported_path_str: str = "",
) -> tuple[bool, list[str]]:
    """Run deterministic `docs/` location, file existence, and solved-problem checks."""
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
    referenced_ids = extract_cf_problem_ids(report_text)
    leaked_solved = sorted(referenced_ids & solved_ids)
    if leaked_solved:
        failures.append(
            "Report references problem ID(s) already in `data/cf_profile.json` "
            f"`solved_problem_ids`: {', '.join(leaked_solved)}."
        )
    if len(referenced_ids) < 6:
        failures.append(
            f"Report contains only {len(referenced_ids)} Codeforces problem URL(s); "
            "`SPEC.md` §3.6 requires a minimum of 6–10 unsolved problems."
        )
    return len(failures) == 0, failures


# ---------------------------------------------------------------------------
# Configuration from Args
# ---------------------------------------------------------------------------
topic = str(args.get("topic", "")).strip()
slug_arg = str(args.get("slug", "")).strip()
refresh_profile = bool(args.get("refresh_profile", False))
rubric_path_str = str(args.get("rubric_path", "rubric.md")).strip() or "rubric.md"
max_iters = int(args.get("max_iters", 4))
pass_score = float(args.get("pass_score", 4.0))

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
3. Official Codeforces API & Editorials — verified problem metadata, constraints, and canonical tags.
4. International Cross-Checks (CP-Algorithms, USACO Guide) — only to supplement/cross-verify.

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
    "6. Curated Topic Problemset (6-10+ unsolved problems across Foundational / Core Target Band / Stretch tiers, "
    "strictly excluding `solved_problem_ids` from `data/cf_profile.json`, each with ID & direct URL, Rating, "
    "Variant/Sub-technique, and 1-line non-spoiler hint)\n"
    "7. Primary Source Citations\n"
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

phase("Result")
status = "PASSED" if passed else "MAX_ITERS_REACHED"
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
    }
)
