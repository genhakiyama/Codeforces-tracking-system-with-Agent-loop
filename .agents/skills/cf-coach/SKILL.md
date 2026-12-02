---
name: cf-coach
description: Specialize algorithm suggestions, problem recommendations, and implementation work to the user's Codeforces account profile (rating, solved history, weak tags, failure patterns, and preferred language).
---

# Codeforces Account-Specialized Coach Skill

Use this skill whenever suggesting algorithms, recommending practice problems, analyzing a Codeforces problem, or building/testing personalized features for this project.

## Step 1: Load Fresh Profile Context
1. Check if `data/cf_profile.md` exists and was synced recently.
2. If it is missing or stale (or if the user asks to refresh), run:
   ```bash
   python3 scripts/sync_cf_profile.py
   ```
   This reads `CF_HANDLE` from `.env` using only the Python standard library and writes `data/cf_profile.json` and `data/cf_profile.md` inside the workspace.
3. Read `data/cf_profile.md` (and `data/cf_profile.json` when you need the exact `solved_problem_ids` list).

## Step 2: Personalize Every Response & System Design Decision
- **Calibrate difficulty:** Default to the user's `Recommended Practice Band` (typically `[rating + 100, rating + 1000]`) unless asked otherwise.
- **Prioritize weak/under-practiced core tags** listed in `data/cf_profile.md` when recommending topics or designing ranking weights.
- **Respect solved history:** Never recommend problems already present in `solved_problem_ids`. Highlight high-value upsolve candidates from `Recent Unsolved Problems`.
- **Address failure patterns:** If the user's verdict distribution shows frequent `TIME_LIMIT_EXCEEDED`, emphasize complexity analysis and fast I/O; if `WRONG_ANSWER`, emphasize edge cases, invariants, and stress-testing; if `RUNTIME_ERROR`, emphasize bounds/recursion limits.
- **Match preferred language:** Write code examples, templates, and algorithmic explanations in the user's top language from `Preferred Languages`.
- **Hint-first pedagogy:** When explaining a problem's algorithm, give progressive hints (observation → algorithm/data structure → complexity → full outline) instead of spoiling the entire code immediately, unless the user explicitly asks for full code.
