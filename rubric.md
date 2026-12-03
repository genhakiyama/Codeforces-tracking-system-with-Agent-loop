# Evaluation Rubric — Codeforces Suggested Algorithm System

> Canonical evaluation specification derived from `SPEC.md` and `AGENTS.md` for independent, context-isolated judging of `/give me report` outputs and workflow runs.

## Evaluation Protocol
- **Context Isolation:** Evaluate strictly from workspace files (`SPEC.md`, `data/cf_profile.md`, `data/cf_profile.json`, `docs/research/<slug>.md`, `docs/reports/<YYYY-MM-DD>-<slug>.md`). Do not modify any files.
- **Evidence First:** For every criterion, record concrete evidence (exact file paths, line numbers, quotes, or verified check results) and justification **before** assigning a 1–5 score.
- **Bias Mitigation:** Guard against length bias, verbosity bias, and authority bias. Concise rigor beats padded prose.
- **No Threshold Assumptions:** Score objectively against the 1–5 anchors below.

---

## Weighted Criteria (Weights Sum to 1.00)

### 1. Primary-Source Research & Citation Rigor (`weight: 0.20`)
Evaluates adherence to `SPEC.md` §2.2, §2.3, §3.7, and Milestone 3:
- Raw cited research notes exist at `docs/research/<slug>.md`.
- Follows the required **Source Priority Order**:
  1. **OI Wiki (`https://oi-wiki.org/`)** — canonical definitions, proofs, variants, complexity.
  2. **Chinese National Team Papers (国家集训队论文 / NOI & IOI China papers)** — deep theoretical insights, advanced tricks, amortized/potential proofs, problem reductions (citing author, year, and paper title).
  3. **Official Codeforces API & Editorials, Luogu (`https://www.luogu.com.cn/`), and QOJ (`https://qoj.ac/`)** — verified problem metadata, constraints, difficulty/ratings, and canonical tags.
  4. **International Cross-Checks** (CP-Algorithms, USACO Guide) — only as supplementary cross-verification.
- Report Section 7 (`Primary Source Citations`) backs claims, proofs, and complexity bounds with exact URLs and bibliographic references.

**Scoring Anchors:**
- **5:** `docs/research/<slug>.md` is thorough and cited; report prioritizes OI Wiki and cites specific Chinese National Team papers (author, year, title) plus official CF links; every major claim, proof, and bound traces back to a primary source.
- **4:** Strong OI Wiki and CF citations with at least one relevant Chinese National Team paper cited properly; minor gaps in linking secondary details to sources.
- **3:** Research notes exist and cite OI Wiki or CF, but Chinese National Team paper coverage is shallow, generic, or missing bibliographic metadata (author/year/title).
- **2:** Relies primarily on secondary international blogs/summaries or uncited memory; research notes are sparse or missing key primary citations.
- **1:** Missing `docs/research/<slug>.md`, fabricated URLs/citations, or no primary-source backing.

---

### 2. Profile Personalization & Hint-First Pedagogy (`weight: 0.15`)
Evaluates adherence to `SPEC.md` §2.1, §3.1, §3.2, and `.agents/skills/cf-coach/SKILL.md`:
- Reads `data/cf_profile.md` (and `data/cf_profile.json`) accurately.
- **Section 1 (Executive Context & Personalization):** Explains why this topic matters for the user's current rating band, weak-tag gap, and preferred language (`C++23`).
- **Section 2 (Progressive Intuition):** Presents progressive observations and modeling steps (hint-first pedagogy when analyzing a problem) before revealing the full mechanism.

**Scoring Anchors:**
- **5:** Deeply tailored to the user's exact rating, recommended practice band, weak-tag metrics, and `C++23` preference; progressive intuition cleanly guides from naive idea → key observation → modeling without spoiling prematurely.
- **4:** Accurately reflects profile data and provides solid progressive intuition with minor room for sharper scaffolding.
- **3:** Mentions profile stats superficially or jumps too quickly to the full algorithm without genuine hint-first progression.
- **2:** Generic explanation with minimal connection to `data/cf_profile.md` or missing progressive intuition.
- **1:** Ignores user profile entirely or contradicts `data/cf_profile.md`.

---

### 3. Mathematical Depth, Formal Theory & Extensions (`weight: 0.20`)
Evaluates adherence to `SPEC.md` §3.3 and §3.4:
- **Section 3 (Formal Theory & Proofs):** Rigorous definitions, correctness proofs, invariants, and time/space complexity derivations — explicitly incorporating insights from OI Wiki and Chinese National Team papers (not a surface-level overview).
- **Section 4 (Variants, Extensions & Constant-Factor Optimizations):** Covers meaningful transformations, advanced extensions (e.g., lazy propagation, persistent/dynamic variants, state-space tricks), constant-factor optimizations, and trade-offs.

**Scoring Anchors:**
- **5:** Textbook/olympiad-grade rigor: formal invariants, complete correctness and complexity proofs (including amortized/potential arguments where applicable), explicit synthesis of OI Wiki & Chinese National Team paper insights, and concrete advanced extensions with trade-offs.
- **4:** Solid formal definitions, proofs, and extensions; only minor steps in a proof or constant-factor trade-off could be tightened.
- **3:** Accurate conceptual explanation and standard variants, but proofs are hand-wavy or omit deeper Chinese paper / OI Wiki theoretical insights.
- **2:** Surface-level tutorial summary; lacks formal proofs, invariants, or substantive extensions.
- **1:** Mathematically incorrect claims, flawed complexity bounds, or missing theory/extensions sections.

---

### 4. C++23 Implementation Quality, Compilation & Pitfall Guardrails (`weight: 0.20`)
Evaluates adherence to `SPEC.md` §3.5 and Milestone 3:
- **Section 5 (Idiomatic Reference Implementation (`C++23`) & Pitfall Guardrails):**
  - Clean, idiomatic, contest-ready `C++23` implementation.
  - Code snippets compile cleanly under `-std=c++23` with zero errors (and no stray compiled binaries left in the repository).
  - Edge-case and invariant checklist is explicitly tailored to the user's dominant non-AC verdicts in `data/cf_profile.md` (e.g., `WRONG_ANSWER` stress-testing & overflow/indexing invariants, `TIME_LIMIT_EXCEEDED` fast I/O & constant factors, `RUNTIME_ERROR` bounds/recursion depth).

**Scoring Anchors:**
- **5:** Clean, bug-free, idiomatic `C++23` reference code verified to compile cleanly; pitfall guardrails directly target the user's actual verdict failure distribution with actionable invariants and stress-test guidance.
- **4:** Compiles cleanly in `C++23` and includes good guardrails; minor style or edge-case polish possible.
- **3:** Compiles cleanly, but uses outdated C++ idioms or generic pitfall advice not tailored to the user's verdict history.
- **2:** Subtle logic bugs, missing edge-case guardrails, or compilation warnings/errors under `-std=c++23`.
- **1:** Code fails to compile, is missing, or is written in the wrong language.

---

### 5. Curated Topic Problemset & Unsolved Verification (`weight: 0.15`)
Evaluates adherence to `SPEC.md` §3.6 and Milestone 3:
- **Section 6 (Curated Topic Problemset — Personalized Practice Ladder):**
  - Minimum **6–10 unsolved problems** sourced across **Codeforces**, **Luogu** (`https://www.luogu.com.cn/`), and **QOJ** (`https://qoj.ac/`), strictly excluding every Codeforces ID in `data/cf_profile.json` (`solved_problem_ids`).
  - Organized into all **3 required tiers**:
    1. **Foundational / Warm-up** (below target band, e.g., Codeforces or Luogu template/classic problems)
    2. **Core Target Band** (inside the user's `Recommended Practice Band` from `data/cf_profile.md`, across Codeforces, Luogu, and QOJ)
    3. **Stretch / Olympiad-Level** (above target band, including classic Codeforces, **Luogu** NOI/省选/Ynoi, and **QOJ** ICPC/IOI/Chinese National Team paper benchmark problems)
  - Every entry includes: **Platform & Problem ID with direct URL** (`Codeforces`, `Luogu`, or `QOJ`), **Rating / Difficulty** (CF rating, Luogu difficulty tier, or QOJ contest / estimated CF-equivalent rating), **Specific Variant / Sub-technique Tested**, and a **1-line non-spoiler starting hint**.

**Scoring Anchors:**
- **5:** 6–10+ verified unsolved problems across all 3 tiers (combining Codeforces with relevant Luogu and/or QOJ problems where appropriate); zero overlap with `solved_problem_ids`; accurate difficulty ratings and direct URLs; every row has all required columns and crisp non-spoiler hints; stretch tier includes classic CF / Luogu / QOJ / Chinese paper benchmarks.
- **4:** Meets problem count, tiering, unsolved constraint, and required columns; minor rating-band drift or slightly weak hint phrasing on 1–2 entries.
- **3:** Unsolved constraint holds, but missing one required column, under 6 problems, or unbalanced tiers.
- **2:** Contains unverified/broken problem metadata, spoiler hints, or **any** problem already in `solved_problem_ids`.
- **1:** Missing problemset section, mostly solved/invalid problems, or uncalibrated random links.

---

### 6. Report Structure, GitHub Markdown (GFM) Compliance & Workspace Hygiene (`weight: 0.10`)
Evaluates adherence to `SPEC.md` §2.4, §3 (including GitHub Flavored Markdown Compliance), §5, and `AGENTS.md`:
- **All reports MUST be stored inside the `docs/` folder** (`docs/reports/<YYYY-MM-DD>-<slug>.md`), and raw research notes inside `docs/research/<slug>.md` — never in the repository root, `/tmp`, or outside `docs/`.
- All **7 required sections** are present and clearly organized.
- **GitHub Flavored Markdown (GFM) Compliance:** Both `docs/reports/<YYYY-MM-DD>-<slug>.md` and `docs/research/<slug>.md` must render cleanly on GitHub:
  - **No local `file:///` links:** Internal links must be repository-relative (e.g., `../research/<slug>.md`); external links must be valid `https://` URLs.
  - **Valid GitHub Display Math (```` ```math ````):** All display equations must use ```` ```math ```` fenced code blocks surrounded by blank lines before and after (never `$$`, which suffers from GFM backslash unescaping of `\{`, `\}`, `\\`, `\_`).
  - **Valid GitHub Inline Math:** No spaces immediately inside `$` delimiters; use `` $`...`$ `` for any inline math containing `_`, `*`, `{`, `}`, `\`, or `|`; no `**` or `*` emphasis markers touching `$`; no LaTeX math inside raw HTML tags (such as `<summary>`).
  - **Valid GFM Tables & Blocks:** Blank lines before and after every table, code fence, heading, and blockquote; consistent table column counts; no unescaped `|` inside table cells (use `\mid` in math); language-tagged, properly closed code fences; no broken raw HTML tags.
- Workspace-local hygiene respected: no stray build artifacts/binaries, no secrets, no committed `data/` or `.env`, and no unrequested web/UI scaffolding.

**Scoring Anchors:**
- **5:** Exact naming convention, all 7 sections cleanly structured, 100% GitHub Flavored Markdown (GFM) compliant (clean math, tables, links, and fences), and zero workspace hygiene issues.
- **4:** All 7 sections present and renders cleanly on GitHub with only minor stylistic/readability polish possible; workspace clean.
- **3:** All required sections present and mostly readable on GitHub, but has minor non-breaking spacing or stylistic inconsistencies.
- **2:** Missing one or more required sections, left temporary build artifacts in the workspace, or contains **any** GitHub Markdown rendering error (e.g., `file:///` links, single-line `$$...$$`, `**$...$**`, math in `<summary>`, or broken tables).
- **1:** Wrong file locations, severely incomplete report, widespread broken GitHub Markdown formatting, or workspace hygiene violation.

---

## Hard-Fail Caps (Blocking Acceptance Gates)
Per `SPEC.md` Milestone 3, the Judge must apply these caps and list each violation as a blocking issue:
1. **Solved-Problem Leakage:** If any problem ID in Section 6 appears in `data/cf_profile.json` (`solved_problem_ids`), Criterion 5 score **cannot exceed 2.0**.
2. **Compilation Failure:** If the `C++23` reference implementation does not compile cleanly under `-std=c++23`, Criterion 4 score **cannot exceed 2.0**.
3. **Missing Required Section or Wrong Output Directory:** If any of the 7 required sections in `SPEC.md` §3 is missing, or if the report is stored outside the `docs/` folder (`docs/reports/<YYYY-MM-DD>-<slug>.md`), Criterion 6 score **cannot exceed 2.0**.
4. **GitHub Markdown (GFM) Format Error:** If `docs/reports/<YYYY-MM-DD>-<slug>.md` or `docs/research/<slug>.md` contains GitHub-breaking formatting errors (`file:///` links, raw `$$` display math instead of ```` ```math ```` fences, unshielded `_`/`\`/`{`/`}` in `$...$` instead of `` $`...`$ ``, `**` or `*` touching `$`, LaTeX inside raw HTML tags such as `<summary>`, tables missing blank lines or broken by unescaped `|`, or unclosed/untagged code fences), Criterion 6 score **cannot exceed 2.0**.

---

## Scoring Scale & Verdicts

| Weighted Score | Verdict |
|---|---|
| `4.50 – 5.00` | `EXCELLENT` |
| `4.00 – 4.49` | `GOOD` |
| `3.50 – 3.99` | `ACCEPTABLE` |
| `3.00 – 3.49` | `NEEDS IMPROVEMENT` |
| `1.00 – 2.99` | `INSUFFICIENT` |

---

## Judge Verification Checklist
1. Confirm `docs/research/<slug>.md` and `docs/reports/<YYYY-MM-DD>-<slug>.md` exist and inspect their actual contents.
2. Verify OI Wiki URLs and Chinese National Team paper citations (author, year, title) are present and specific.
3. Cross-check all Section 6 problem IDs against `solved_problem_ids` in `data/cf_profile.json`.
4. Confirm Section 6 has 6–10+ problems (across Codeforces, Luogu, and/or QOJ) spanning Foundational / Core Target Band / Stretch tiers with Platform & ID, direct URL, Rating / Difficulty, Variant/Sub-technique, and 1-line non-spoiler hint.
5. Confirm `C++23` compilation verification was run cleanly and no stray binaries remain in the repo.
6. Confirm all 7 required sections from `SPEC.md` §3 are present and tailored to `data/cf_profile.md`.
7. Audit both `docs/research/<slug>.md` and `docs/reports/<YYYY-MM-DD>-<slug>.md` for GitHub Flavored Markdown (GFM) compliance (no `file:///` links, ```` ```math ```` fenced display math with blank lines, `` $`...`$ `` for inline math with special chars, no `**`/`*` touching `$`, no math inside raw HTML tags, blank-line-separated tables without unescaped `|`, and properly closed language-tagged code fences).
8. Verify weighted score arithmetic (`sum(weight * score)` across all 6 criteria) and run a self-verification pass.
