---
name: give-me-report
description: >-
  Trigger when the user invokes `/give me report` or `/give-me-report` (optionally followed by a topic,
  Codeforces problem ID/URL, or target tag). Runs the `workflows/build_loop.py` research-author-verify-judge
  pipeline against `rubric.md` and saves all outputs inside `docs/`.
---

# `/give me report` Command Trigger

Activate this skill whenever the user invokes **`/give me report [topic | problem | tag]`** (or **`/give-me-report [topic | problem | tag]`**).

## Execution Steps

1. **Parse User Arguments:**
   - Extract `topic` from any text following `/give me report` (or leave `""` to auto-select the highest-priority weak core tag from `data/cf_profile.json`).
   - Set `refresh_profile: true` if the user asks to refresh/sync their Codeforces profile; otherwise `false`.

2. **Run the Build-Verify-Judge Workflow (`workflows/build_loop.py`):**
   Invoke `run_workflow` with:
   - `ScriptPath`: `<workspace>/workflows/build_loop.py`
   - `Description`: `"Generate and judge deep Codeforces algorithm report"`
   - `Args`:
     ```json
     {
       "topic": "<extracted topic or empty string>",
       "slug": "",
       "refresh_profile": false,
       "rubric_path": "rubric.md",
       "max_iters": 4,
       "pass_score": 4.0,
       "translate_vi": true
     }
     ```

3. **Pipeline Guarantees (Enforced by `workflows/build_loop.py` & `rubric.md`):**
   - Loads `data/cf_profile.md` & `data/cf_profile.json` (`cf-coach` skill).
   - Collects primary-source research prioritizing **OI Wiki (`https://oi-wiki.org/`)**, **Chinese National Team Papers (国家集训队论文)**, and **Codeforces / Luogu / QOJ**, saving raw cited notes strictly inside `docs/research/<slug>.md`.
   - Generates a deep, personalized 7-section, GFM-compliant report strictly inside **`docs/reports/<YYYY-MM-DD>-<slug>.md`**.
   - Verifies `docs/` storage, GitHub Flavored Markdown (GFM) compliance, `C++23` compilation, 6–10+ unsolved problems across Codeforces/Luogu/QOJ, and zero overlap with `solved_problem_ids`.
   - Evaluates each iteration with a fresh-context, read-only Judge against `rubric.md` (without leaking `pass_score`) until convergence.
   - Once verified, localizes both `docs/reports/<YYYY-MM-DD>-<slug>.md` and `docs/research/<slug>.md` into natural, technically precise Vietnamese (`translation` skill) and re-verifies GFM compliance, `C++23` compilation, intact citations/URLs, and zero solved-problem overlap.

4. **Present Results:**
   - Summarize the workflow result (`status`, `final_score`, `final_verdict`, `localized_vi`, and any remaining issues) with clickable `file://` links to the report in `docs/reports/` and research notes in `docs/research/`.
