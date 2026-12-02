# Project Agent Guidelines

## Source of Truth
- Read `SPEC.md` before starting any implementation or review task.
- Read `data/cf_profile.md` (and use `.agents/skills/cf-coach/SKILL.md`) to keep recommendations, ranking logic, and test fixtures tailored to the user's Codeforces account (`CF_HANDLE` in `.env`). Refresh with `python3 scripts/sync_cf_profile.py` when needed.
- **Reports & research location:** All generated reports MUST be stored inside the `docs/` folder (`docs/reports/<YYYY-MM-DD>-<slug>.md`), and all raw research notes inside `docs/research/<slug>.md` — never in the repository root, `/tmp`, or outside the workspace.
- Keep `SPEC.md` checkboxes updated only after automated checks pass.

## Command Trigger (`/give me report`)
- Whenever the user invokes **`/give me report [topic | problem | tag]`** (or **`/give-me-report`**), follow `.agents/skills/give-me-report/SKILL.md` and run `workflows/build_loop.py` via `run_workflow` with `rubric_path: "rubric.md"`.
- If no topic is specified, `workflows/build_loop.py` automatically selects the highest-priority weak core tag from `data/cf_profile.json`.

## Development & Verification Loop
1. **Research first when uncertain:** Use the `research` skill (`.agents/skills/research/SKILL.md`) to verify external APIs and algorithmic sources (prioritizing OI Wiki and Chinese National Team papers) against primary sources and save findings under `docs/research/`.
2. **Small, verifiable changes:** Work one milestone or sub-task at a time.
3. **Deterministic checks before finishing:**
   - Verify all generated reports and research notes are stored strictly inside `docs/` (`docs/reports/` and `docs/research/`).
   - Verify `C++23` code snippets compile cleanly (`-std=c++23` to `/tmp`) and recommended problem IDs have zero overlap with `solved_problem_ids` in `data/cf_profile.json`.
4. **Independent evaluation:** Use the `judge` skill (`.agents/skills/judge/SKILL.md`) or `workflows/build_loop.py` with `rubric.md` for context-isolated review. Never leak target score thresholds to the judge.

## Git & Workspace Hygiene
- **Workspace-local only:** Keep all dependencies, virtual environments (`.venv/`), caches (`.npm-cache/`), browser binaries, and synced data (`data/`) strictly inside this project directory. Never install global packages or store project files outside the workspace.
- Never commit `node_modules/`, `.npm-cache/`, `.playwright-mcp/`, `data/`, `.venv/`, build artifacts, or `.env` files.
- Keep diffs focused on the current milestone; avoid unrelated refactors.
- Do not mock or bypass failing tests just to make checks green.
