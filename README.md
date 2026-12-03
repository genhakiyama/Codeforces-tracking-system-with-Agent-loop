# Codeforces Suggested Algorithm System

An agent-driven Codeforces coaching and deep algorithm research system. Given a topic, Codeforces problem, or target tag (or automatically picking your highest-priority weak core tag), it researches primary competitive programming sources, synthesizes a mathematically rigorous report personalized to your Codeforces profile, verifies code and problemset constraints deterministically, and evaluates the result with a fresh-context Judge.

---

## Key Features

- **Personalized Codeforces Coaching (`cf-coach`):** Syncs your rating history, solved problems, weak core tags, preferred language (`C++23`), and dominant non-AC verdict patterns via the official Codeforces API using zero external Python dependencies.
- **Primary-Source Research (`research`):** Prioritizes **OI Wiki** (`https://oi-wiki.org/`) and **Chinese National Team Papers (国家集训队论文)**, cross-checked against Codeforces API/editorials, saving raw cited notes under `docs/research/`.
- **Deep 7-Section Reports (`give-me-report`):** Generates contest-ready deep dives under `docs/reports/` covering:
  1. Executive context & rating-band personalization
  2. Progressive intuition (hint-first modeling)
  3. Formal theory, invariants, and complexity proofs
  4. Variants, extensions, and constant-factor optimizations
  5. Idiomatic `C++23` reference implementations & verdict-tailored pitfall guardrails
  6. Curated tiered practice ladder (Foundational / Core Target Band / Stretch — strictly excluding already-solved problems)
  7. Primary source citations
- **Autonomous Verify & Judge Loop (`workflows/build_loop.py` + `rubric.md`):** Enforces deterministic checks (`docs/` storage, `C++23` compilation, zero overlap with `solved_problem_ids`) and runs a context-isolated, read-only Judge against `rubric.md` until convergence.

---

## Quick Start

### 1. Prerequisites
- **Python 3.10+** (standard library only for `scripts/sync_cf_profile.py`)
- **C++23 compiler** (`clang++` or `g++` supporting `-std=c++23`)
- **Antigravity** (to run `/give-me-report` and `workflows/build_loop.py`)

### 2. Configure Your Codeforces Handle
Create a `.env` file in the repository root (gitignored):

```env
CF_HANDLE=your_codeforces_handle
```

### 3. Sync Your Codeforces Profile
```bash
python3 scripts/sync_cf_profile.py
# Or override the handle directly:
python3 scripts/sync_cf_profile.py --handle your_codeforces_handle
```

This generates two local files inside `data/` (gitignored):
- `data/cf_profile.json` — structured profile, solved problem IDs, tag counts, and verdict stats
- `data/cf_profile.md` — concise coaching summary used by the agent

### 4. Generate a Deep Algorithm Report
Invoke the slash command in your agent session:

```text
/give-me-report segment tree beats
```

Or omit the topic to automatically target your highest-priority weak core tag from `data/cf_profile.json`:

```text
/give-me-report
```

---

## Workflow Architecture

When `/give-me-report` is triggered, `workflows/build_loop.py` runs the following pipeline:

1. **Profile & Target Selection:** Loads `data/cf_profile.json` and `data/cf_profile.md` (refreshing if requested or missing) and resolves the target topic/slug.
2. **Primary Research:** Dispatches a Researcher agent to gather verified definitions, proofs, and tricks from OI Wiki and Chinese National Team papers, writing cited notes to `docs/research/<slug>.md`.
3. **Authoring:** Dispatches a Report Author agent to write the 7-section report to `docs/reports/<YYYY-MM-DD>-<slug>.md` and compile-check all `C++23` snippets.
4. **Deterministic Verification:** Checks that all outputs live under `docs/`, verifies required sections, and guarantees zero overlap between recommended problem IDs and `solved_problem_ids`.
5. **Context-Isolated Judging:** Dispatches a read-only Judge agent to score the report against `rubric.md` (without revealing the pass threshold). If issues remain, feedback loops back to the Author for up to `max_iters` iterations.

---

## Repository Structure

```text
.
├── AGENTS.md                   # Project agent guidelines and rules
├── SPEC.md                     # System specification and milestones
├── rubric.md                   # Evaluation rubric for the independent Judge
├── scripts/
│   └── sync_cf_profile.py      # Zero-dependency Codeforces API profile sync
├── workflows/
│   └── build_loop.py           # Research -> Author -> Verify -> Judge pipeline
├── .agents/
│   └── skills/
│       ├── cf-coach/           # Account-personalized coaching calibration
│       ├── give-me-report/     # /give-me-report trigger skill
│       ├── judge/              # Context-isolated evaluation skill
│       └── research/           # Primary-source research skill
├── docs/
│   ├── research/               # Raw cited research notes (<slug>.md)
│   └── reports/                # Final personalized reports (<YYYY-MM-DD>-<slug>.md)
└── data/                       # Local synced Codeforces profile (gitignored)
```

---

## Sample Generated Reports

- **Complexity Proof Mathematics:** [Report](docs/reports/2026-12-04-complexity-proof-mathematics.md) · [Research Notes](docs/research/complexity-proof-mathematics.md)
- **Sqrt Decomposition:** [Report](docs/reports/2026-12-03-sqrt-decomposition.md) · [Research Notes](docs/research/sqrt-decomposition.md)
- **Segment Tree Beats:** [Report](docs/reports/2026-12-02-segment-tree-beats.md) · [Research Notes](docs/research/segment-tree-beats.md)
- **Segment Trees:** [Report](docs/reports/2026-12-02-segment-trees.md) · [Research Notes](docs/research/segment-trees.md)

---

## GitHub Pages Deployment

This repository includes a zero-dependency static site generator (`scripts/build_pages.py`) and GitHub Actions workflow (`.github/workflows/deploy-pages.yml`) that automatically publishes all `docs/reports/*.md` and `docs/research/*.md` files with sidebar navigation, search, light/dark theme toggle, `C++23` syntax highlighting, and full MathJax v3 rendering (` ```math ` blocks and `` $`...`$ `` inline math).

### Enable GitHub Pages (One-Time Setup)
1. Push your changes to `main`.
2. In your GitHub repository, open **Settings → Pages**.
3. Under **Build and deployment → Source**, select **GitHub Actions**.
4. The **Deploy Docs to GitHub Pages** workflow runs automatically on every push to `main` touching `docs/` (or manually via **Actions → Deploy Docs to GitHub Pages → Run workflow**).

### Preview Locally
```bash
python3 scripts/build_pages.py --docs docs --output _site
python3 -m http.server 8000 --directory _site
```

---

## Workspace Hygiene

- `.env` and `data/` are gitignored so personal handles, credentials, and synced account snapshots are never committed.
- All generated research notes and reports are strictly confined to `docs/research/` and `docs/reports/`.
- Dependencies and caches stay workspace-local (`.venv/`, `.npm-cache/`, `node_modules/`).
