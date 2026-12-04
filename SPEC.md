# Codeforces Suggested Algorithm System — Specification

> **Status:** Active — Agent-driven Deep Research & Algorithm Report System.

## 1. Goal
Build an agent-driven Codeforces coaching and deep algorithm research system. Whenever the user invokes `/give me report` (for a specific algorithm/data structure, a Codeforces problem ID/URL, or their current weak tags), the agent automatically collects primary-source material via the `research` skill — **prioritizing Chinese competitive programming papers (国家集训队论文 / NOI & IOI China National Team papers) and OI Wiki (`https://oi-wiki.org/`)** — and produces an in-depth, mathematically rigorous report personalized to the user's Codeforces profile (`data/cf_profile.md`).

## 2. Trigger & Workflow (`/give me report`)
When the user commands **`/give me report`** (or **`/give-me-report`**, optionally followed by a topic, problem ID/URL, or target tag), activate `.agents/skills/give-me-report/SKILL.md` and execute `workflows/build_loop.py` with `rubric.md`:

1. **Load Account Profile (`cf-coach` skill):**
   - Read `data/cf_profile.md` (and `data/cf_profile.json` for `solved_problem_ids`). Refresh via `python3 scripts/sync_cf_profile.py` if stale or requested.
   - If no topic/problem is specified, select the highest-priority weak core tag from `Weak / Under-Practiced Core Tags` (or recent unsolved upsolve candidates).
2. **Collect Primary Research (`research` skill — `.agents/skills/research/SKILL.md`):**
   - Launch a background research pass using the `research` skill to gather and verify claims directly from primary sources.
   - Save raw cited research notes strictly inside `docs/research/<slug>.md`.
3. **Source Priority Order:**
   1. **OI Wiki (`https://oi-wiki.org/`)** — canonical definitions, proofs, variants, and complexity analysis.
   2. **Chinese National Team Papers (国家集训队论文 / NOI & IOI China papers)** — deep theoretical insights, advanced tricks, amortized/potential proofs, and problem reductions (cite author, year, and paper title).
   3. **Official Codeforces API & Editorials (`https://codeforces.com/apiHelp`), Luogu (`https://www.luogu.com.cn/`), and QOJ (`https://qoj.ac/`)** — verified problem metadata, constraints, difficulty/ratings, and canonical tags.
   4. **International Cross-Checks** (CP-Algorithms, USACO Guide) — only to supplement or cross-verify when Chinese sources are unavailable.
4. **Generate Deep Personalized Report:**
   - Synthesize findings into a comprehensive, **GitHub Flavored Markdown (GFM)-compliant** report saved strictly inside `docs/reports/<YYYY-MM-DD>-<slug>.md` (and present a concise summary with clickable links).
5. **Deterministic Verification & Context-Isolated Judging (`workflows/build_loop.py` + `rubric.md`):**
   - Run deterministic guardrails (`docs/` output location, `C++23` compilation, minimum 6–10 problems, zero overlap with `solved_problem_ids`, and GitHub Flavored Markdown formatting checks).
   - Dispatch a fresh-context, read-only Judge against `rubric.md` (never leaking `pass_score`) and iterate fixes until the report converges.
6. **Vietnamese Localization (`translation` skill — `.agents/skills/translation/SKILL.md`):**
   - After the English report and research notes pass Milestone 3 verification and judging, invoke the `translation` skill to rewrite both `docs/reports/<YYYY-MM-DD>-<slug>.md` and `docs/research/<slug>.md` into natural, technically precise Vietnamese.
   - Re-verify GFM compliance, `C++23` compilation, intact citations/URLs, and zero solved-problem overlap after translation.
7. **Commit & Push to GitHub:**
   - After Milestone 4 post-translation verification passes, stage only the generated files under `docs/` (`docs/reports/<YYYY-MM-DD>-<slug>.md` and `docs/research/<slug>.md`) — never staging `data/`, `.env`, caches, or build artifacts — create a clear commit, and push to `origin/main` so GitHub Pages (`.github/workflows/deploy-pages.yml`) publishes the updated docs.

## 3. Report Depth & Required Sections
Every `/give me report` output must explain the topic **in depth** (not surface-level summaries) and include:
1. **Executive Context & Personalization:** Why this topic matters for the user's current rating band (`data/cf_profile.md`), weak-tag gap, and preferred language (`C++23`).
2. **Progressive Intuition (Hint-First when analyzing a problem):** Key observations and modeling steps before revealing the full mechanism.
3. **Formal Theory & Proofs:** Rigorous definitions, correctness proofs, invariants, and complexity derivations (explicitly incorporating insights from OI Wiki and Chinese National Team papers).
4. **Variants, Extensions & Constant-Factor Optimizations:** Common transformations, advanced extensions (e.g., lazy propagation, persistent/dynamic variants, state-space tricks), and trade-offs.
5. **Idiomatic Reference Implementation (`C++23`) & Pitfall Guardrails:** Clean, contest-ready code in the user's top language plus an edge-case/invariant checklist tailored to the user's dominant non-AC verdicts (e.g., `WRONG_ANSWER` stress-testing & overflow checks, `TIME_LIMIT_EXCEEDED` fast I/O & complexity).
6. **Curated Topic Problemset (Personalized Practice Ladder):** A structured problemset table for the topic (minimum 6–10 unsolved problems sourced across **Codeforces**, **Luogu** (`https://www.luogu.com.cn/`), and **QOJ** (`https://qoj.ac/`), strictly excluding all Codeforces IDs in `solved_problem_ids` from `data/cf_profile.json`), organized into tiers:
   - **Foundational / Warm-up** (below target band, e.g., Codeforces or Luogu template/classic problems to lock in mechanics & clean implementation)
   - **Core Target Band** (inside the user's `Recommended Practice Band` from `data/cf_profile.md`, covering key variants across Codeforces, Luogu, and QOJ)
   - **Stretch / Olympiad-Level** (above target band, including classic Codeforces, **Luogu** NOI/省选/Ynoi, and **QOJ** ICPC/IOI/Chinese National Team paper benchmark problems)
   - Each problem entry must include: **Platform & Problem ID with direct URL** (`Codeforces`, `Luogu`, or `QOJ`), **Rating / Difficulty** (CF rating, Luogu difficulty tier, or QOJ contest / estimated CF-equivalent rating), **Specific Variant / Sub-technique Tested**, and a **1-line non-spoiler starting hint**.
7. **Primary Source Citations:** Exact URLs and references to OI Wiki pages, Chinese papers (title/author/year), and Codeforces / Luogu / QOJ problems.

### GitHub Flavored Markdown (GFM) Compliance (Required)
Every committed Markdown file (`docs/reports/<YYYY-MM-DD>-<slug>.md` and `docs/research/<slug>.md`) MUST render cleanly on GitHub with zero format errors:
- **Repository-Relative Links Only:** Never embed local `file:///` paths in committed Markdown files. Use repository-relative links (e.g., `../research/<slug>.md`) or valid `https://` URLs.
- **GitHub Display Math (```` ```math ````):** Always write display equations as ```` ```math ```` fenced code blocks surrounded by a blank line before and after. Do **not** use `$$` blocks, because GitHub's GFM parser strips backslashes (`\{`, `\}`, `\\`, `\_`) inside `$$` and breaks MathJax rendering.
- **GitHub Inline Math (`$` / `` $`...`$ ``):**
  - Never put spaces immediately inside `$` delimiters (`$x$`, not `$ x $`).
  - Use GitHub's `` $`...`$ `` inline math syntax for any expression containing `_`, `*`, `{`, `}`, `\`, or `|` so GFM emphasis/escaping never corrupts LaTeX (even across multiple inline formulas on the same line).
  - Never place Markdown emphasis markers (`**` or `*`) immediately wrapping or touching `$` delimiters (avoid `**$...$**`, `**$...$ text**`, or `*$...$*`).
  - Never place LaTeX math inside raw HTML tags (e.g., `<summary>` inside `<details>`), because GitHub does not render MathJax inside raw HTML.
- **GFM Tables:** Always place a blank line before and after every table, keep column counts consistent across all rows with a valid separator row (`| --- |`), and never put unescaped `|` inside table cells (use `\mid` inside math or `\|` in text).
- **Code Fences, Headings & Block Spacing:** Always specify a language identifier on fenced code blocks (e.g., ```` ```cpp ````), ensure every fence is properly closed, separate headings, lists, blockquotes, and code blocks with blank lines, and escape raw `<...>` in prose so it is not parsed as broken HTML.

## 4. Milestones & Acceptance Criteria

### Milestone 1: Profile Sync & Personalization Context
- [x] `scripts/sync_cf_profile.py` reads `CF_HANDLE` from `.env` and generates `data/cf_profile.json` and `data/cf_profile.md`.
- [x] `cf-coach` skill calibrates difficulty bands, weak core tags, preferred language, and verdict failure patterns.

### Milestone 2: `/give me report` Research & Deep-Explanation Workflow
- [x] Triggering `/give me report [topic | problem]` invokes the `research` skill prioritizing OI Wiki and Chinese CP papers (国家集训队论文).
- [x] Raw research notes are saved with citations under `docs/research/`.
- [x] Final deep-dive report is saved under `docs/reports/` containing all 7 required sections, including a tiered topic problemset (Foundational / Core Target Band / Stretch).

### Milestone 3: Quality & Verification
- [x] Every claim, proof, and complexity bound in generated reports is backed by cited primary sources (OI Wiki / Chinese papers / CF API).
- [x] Every problem in the topic problemset (Codeforces, Luogu, or QOJ) has a verified ID/URL/difficulty and strictly excludes all Codeforces IDs in `data/cf_profile.json` (`solved_problem_ids`).
- [x] Code snippets compile cleanly with the user's preferred language standard (`C++23`) and respect workspace hygiene.
- [x] All generated Markdown files (`docs/reports/` and `docs/research/`) strictly satisfy GitHub Flavored Markdown (GFM) rendering criteria (repo-relative links, multi-line `$$` display math with blank lines, GFM-safe inline math, properly spaced tables/fences, and no LaTeX inside raw HTML).

### Milestone 4: Post-Verification Vietnamese Localization
- [x] After the English version passes Milestone 3 deterministic verification and judging, invoke the `translation` skill (`.agents/skills/translation/SKILL.md`) to rewrite `docs/reports/<YYYY-MM-DD>-<slug>.md` into natural, technically precise Vietnamese using a consistent competitive programming glossary.
- [x] Preserve 100% of mathematical proofs, equations, citations, URLs, repo-relative links, problem IDs, and `C++23` code semantics during translation.
- [x] Re-run GFM compliance, `C++23` compilation, and `solved_problem_ids` exclusion checks on the Vietnamese outputs before finalizing.

### Milestone 5: Commit to GitHub
- [ ] After Milestone 4 verification passes, stage only the verified report and research files inside `docs/` (`docs/reports/<YYYY-MM-DD>-<slug>.md` and `docs/research/<slug>.md`), verifying that no ignored/local files (`data/`, `.env`, `.venv/`, `node_modules/`, caches) are included.
- [ ] Commit the changes with a concise, descriptive commit message referencing the generated report topic/slug.
- [ ] Push the commit to GitHub (`origin/main`) to persist the report and trigger automatic GitHub Pages deployment via `.github/workflows/deploy-pages.yml`.

## 5. Non-Goals / Constraints
- No web server or frontend application is required; this is an agent-driven research and reporting system.
- Do not hardcode secrets or API keys in the repository.
- Keep all generated data (`data/`) and caches workspace-local; never commit `data/` or `.env`.
