# Primary Source Research Notes: Segment Tree Beats (吉司机线段树 / 势能线段树)

- **Compiled (UTC):** 2026-12-02
- **Target Topic:** Segment Tree Beats (`Segment Tree Beats` / 吉司机线段树 / 势能线段树)
- **Account Calibration:** `Raiden_Shougun` (Rating 1764, Expert; Recommended Practice Band 1800–2000; Preferred Language `C++23`; `segment trees` solved = 0; dominant non-AC verdict: `WRONG_ANSWER` 52/126, `RUNTIME_ERROR` 4/126, `TIME_LIMIT_EXCEEDED` 4/126)
- **Source Priority Order (`SPEC.md` §2.3):**
  1. OI Wiki (`https://oi-wiki.org/`)
  2. Chinese National Team Papers (国家集训队论文 / NOI & IOI China National Team Papers)
  3. Official Codeforces API & Editorials (`https://codeforces.com/apiHelp`, `https://codeforces.com/blog/entry/57319`)
  4. International Cross-Checks (CP-Algorithms, USACO Guide, Yosupo Judge)

---

## 1. OI Wiki Primary Sources (`https://oi-wiki.org/`)

### 1.1 Interval Most-Value Operations & Historical Extrema — `https://oi-wiki.org/ds/seg-beats/`

*(Cross-referenced with base segment tree definitions and lazy-propagation axioms in `https://oi-wiki.org/ds/seg/`.)*

#### A. Why Standard Lazy Propagation Fails

- Standard lazy propagation requires an endomorphism tag $`f \in F`$ that distributes over the node aggregate: $`f(a \oplus b) = f(a) \oplus f(b)`$.
- For nonlinear interval operations such as **range chmin** ($`a_i \leftarrow \min(a_i, x)`$ for $`i \in [L, R]`$) or **range chmax** ($`a_i \leftarrow \max(a_i, x)`$), elements inside a node's interval are affected nonuniformly (only elements $> x$ change under `chmin`), so $`\sum_{i \in u} \min(a_i, x)`$ cannot be computed in $O(1)$ from $`\sum_{i \in u} a_i`$ and $x$ alone.

#### B. Canonical Node State & Three-Way Pruning (Range `chmin` + Range Sum / Max)

Each node $u$ covering $[l, r]$ maintains:
- `mx` ($`mx_1`$): maximum value in $[l, r]$.
- `se` ($`mx_2`$): **strictly** second-largest value in $[l, r]$ (initialized to $`-\infty`$ when all elements in $[l, r]$ are equal).
- `cnt`: number of indices $`i \in [l, r]`$ with $`a_i = \text{mx}`$.
- `sum`: range sum $`\sum_{i=l}^r a_i`$.

When applying `chmin(L, R, v)` to node $u$:
1. **Break condition (`v >= mx`):** No element in $[l, r]$ exceeds $v$; return immediately in $O(1)$.
2. **Tag condition (`se < v < mx`):** **Strictly** the `cnt` maximum elements change from `mx` to `v`; all other elements ($`\le \text{se} < v`$) are unaffected. Update:

   ```math
   \text{sum} \leftarrow \text{sum} + \text{cnt} \cdot (v - \text{mx}), \qquad \text{mx} \leftarrow v
   ```

   Attach/update the `chmin` lazy tag on $u$ and return immediately without recursing.
3. **Descent condition (`v <= se`):** Both maximum and non-maximum elements are affected; push down lazy tags, recurse into left and right children, and `pushup(u)`.

> **Pushup Invariant (Strict Second Maximum):**
> - If `lc.mx == rc.mx`: `u.mx = lc.mx`, `u.cnt = lc.cnt + rc.cnt`, `u.se = max(lc.se, rc.se)`.
> - If `lc.mx > rc.mx`: `u.mx = lc.mx`, `u.cnt = lc.cnt`, `u.se = max(lc.se, rc.mx)`.
> - If `lc.mx < rc.mx`: `u.mx = rc.mx`, `u.cnt = rc.cnt`, `u.se = max(lc.mx, rc.se)`.

#### C. Potential Analysis & Complexity Bounds (势能分析)

1. **Pure `chmin` (or `chmin` + `chmax`) + Range Sum / Max — Amortized $`O((n + m) \log n)`$:**
   - Define a **tag class (标记类)** on the segment tree: assign every node $u$ a virtual tag $`t_u = \text{mx}_u`$, and say node $u$ holds an **effective tag** if $u$ is the root or $`\text{mx}_u < \text{mx}_{\text{parent}(u)}`$ (equivalently, count distinct maximal connected components of equal maximum values along tree paths).
   - Define the potential $`\Phi`$ as the number of nodes with effective tags (or the number of nodes where $`\text{mx}_{\text{lc}} \ne \text{mx}_{\text{rc}}`$; initially $`\Phi_0 \le 2n`$).
   - **Key Lemma:** Every time a `chmin(v)` call hits the descent condition (`v <= se`), at least two distinct tag classes inside $u$'s subtree (specifically the class of `mx` and at least one class with value $`\ge v`$, e.g. `se`) are merged into a single class with value $v$. Thus every non-terminal recursive step beyond the $`O(\log n)`$ boundary path nodes strictly decreases $`\Phi`$ by at least $1$.
   - Each `chmin` operation touches at most $`O(\log n)`$ boundary nodes (increasing $`\Phi`$ by at most $`O(\log n)`$ when splitting partially covered nodes). Summing over $m$ operations gives total work $`O((n + m) \log n)`$.
2. **Range `add` + Range `chmin` / `chmax` + Range Sum — Amortized $`O((n + m) \log^2 n)`$:**
   - When range addition is introduced, an `add` operation on $[L, R]$ can split existing tag classes along the $`O(\log n)`$ boundary path, creating up to $`O(\log n)`$ new effective tags at depths up to $`O(\log n)`$.
   - Define the **depth-weighted potential**:

     ```math
     \Phi = \sum_{u \text{ has effective tag}} \text{depth}(u)
     ```

   - Initially $`\Phi_0 = O(n \log n)`$ (more precisely, $`\sum \text{depth}`$ of initial distinct-max nodes is $O(n)$ or $`O(n \log n)`$).
   - Each range `add` creates at most $`O(\log n)`$ new effective tags, each of depth $`\le \log_2 n`$, so $`\Delta \Phi_{\text{add}} = O(\log^2 n)`$.
   - Each deep descent (`v <= se`) in `chmin` destroys at least one effective tag at depth $`\ge \text{depth}(u)`$ and pays for walking down to it; amortizing over $m$ operations yields an $`O((n + m) \log^2 n)`$ upper bound.
   - *(Note on tightness: Ji Ruyi observed in his 2016 paper and Codeforces blog that no known worst-case input achieves $`\Omega(m \log^2 n)`$ with range add, and empirically it behaves close to $`O((n + m) \log n)`$; whether the true tight bound with range add is $`\Theta((n + m) \log n)`$ or $`\Theta((n + m) \log^2 n)`$ remains a famous open/widely discussed question in CP literature.)*

#### D. Simultaneous `chmin` + `chmax` + `add` + `sum` (Edge-Case Invariants)

When maintaining both `(mx1, mx2, cnt_mx)` and `(mn1, mn2, cnt_mn)` in one node, **1-value and 2-value subtrees couple the max and min channels**:
- If a node has **1 distinct value** (`mx1 == mn1`, `mx2 == -INF`, `mn2 == +INF`), applying `chmin(v)` sets `mx1 = mn1 = v` (and leaves `mx2 = -INF`, `mn2 = +INF`).
- If a node has **2 distinct values** (`mx2 == mn1` and `mn2 == mx1`), applying `chmin(v)` with `mx2 < v < mx1` updates `mx1 = v` **and must also update `mn2 = v`** (otherwise `mn2` becomes stale!). Symmetrically, applying `chmax(v)` with `mn1 < v < mn2` updates `mn1 = v` **and must also update `mx2 = v`**.
- Failure to cross-update `mn2` / `mx2` in 2-value nodes is the #1 source of `WRONG_ANSWER` in full `chmin + chmax + add` implementations.

#### E. Historical Extrema & Tag Lifespan (历史最值与标记的生存周期)

1. **Pure Range Add + Historical Maximum (`his_mx`):**
   - Consider the sequence of additive tags applied to a node between two `pushdown`s: $`\delta_1, \delta_2, \dots, \delta_k`$.
   - Track two values in the lazy tag:
     - `add` $`= \sum_{i=1}^k \delta_i`$ (net current delta).
     - `his_add` $`= \max_{0 \le j \le k} \sum_{i=1}^j \delta_i`$ (maximum prefix sum of deltas since last `pushdown`, always $`\ge 0`$).
   - **Tag Composition** (applying parent tag `(add_p, his_add_p)` onto child `(add_c, his_add_c)`):

     ```math
     \text{his\_add}_c \leftarrow \max(\text{his\_add}_c,\ \text{add}_c + \text{his\_add}_p)
     ```

     ```math
     \text{add}_c \leftarrow \text{add}_c + \text{add}_p
     ```

     ```math
     \text{his\_mx}_c \leftarrow \max(\text{his\_mx}_c,\ \text{mx}_c + \text{his\_add}_p), \qquad \text{mx}_c \leftarrow \text{mx}_c + \text{add}_p
     ```

   - **Critical Order:** Historical fields (`his_add_c`, `his_mx_c`) MUST be updated using the **old** `add_c` and `mx_c` **before** updating `add_c` and `mx_c`.
2. **Range `add` + Range `chmin` + Historical Maximum (`his_mx`) + Range Sum (Luogu P6242):**
   - Key insight from OI Wiki & Ji Ruyi's paper: once `chmin(v)` satisfies `se < v < mx`, it acts **only** on the maximum elements, subtracting `(mx - v)` from them — i.e., it is simply an **additive delta on the maximum value class** while the non-maximum value class receives delta `0`!
   - Therefore, partition every node's elements into two channels — **maximum elements** (`a[i] == mx`) and **non-maximum elements** (`a[i] < mx`) — and maintain **4 additive tags**:
     - `add1`, `his_add1`: current and historical-max additive tag for **maximum** elements.
     - `add2`, `his_add2`: current and historical-max additive tag for **non-maximum** elements.
   - During `pushdown(u)`: let $`M = \max(\text{lc.mx}, \text{rc.mx})`$.
     - If `lc.mx == M`, `lc` receives `(u.add1, u.his_add1, u.add2, u.his_add2)`.
     - Otherwise (`lc.mx < M`), none of `lc`'s elements were the parent's maximum, so `lc` receives `(u.add2, u.his_add2, u.add2, u.his_add2)` on **both** channels!
     - Symmetrically for `rc`.
   - This reduces `chmin + add + his_mx + sum` cleanly to 4 additive tags with zero special-case `chmin` tag composition!
3. **Range Add + Range Assign + Historical Maximum (Luogu P4314 / CPU 监控):**
   - Using the **unified `(add, cov)` tag** or generalized $`(\max, +)`$ transformation $`f(x) = \max(x + a, b)`$ (where `add(d)` is $`(d, -\infty)`$ and `assign(v)` is $`(-\infty, v)`$):
     - Composition: $`(a_2, b_2) \circ (a_1, b_1) = (a_1 + a_2,\ \max(b_1 + a_2, b_2))`$.
     - Historical maximum of two transformations: $`\max((a_1, b_1), (a_2, b_2)) = (\max(a_1, a_2),\ \max(b_1, b_2))`$.
   - This algebraic framing unifies `add`, `assign`, `chmax`, and `his_mx` under a single $`(\max, +)`$ semiring!
4. **Historical Version Sum (区间历史版本和):**
   - Maintain a $`3 \times 3`$ matrix (or equivalent 4-scalar lazy tag) tracking `(sum, hist_sum, len)` across time ticks, or track `(add_tag, hist_add_sum)` where each time step $t$ adds current values into `hist_sum`. For `chmin` + `his_sum`, decompose `a[i]` into `mx` vs `non-mx` channels analogously.

#### F. Broader Potential Segment Tree Family (广义势能线段树)

OI Wiki and Chinese OI literature group several non-`chmin` potential-pruned segment trees under the same **势能线段树** paradigm:
- **Range Modulo (`a[i] %= x`, CF 438D):** Prune if `mx < x`. Every effective modulo reduces $`a_i`$ to $`< a_i / 2`$, so each element drops at most $`\log_2 V`$ times; total time $`O((n + q) \log n \log V)`$ (with point updates adding at most $`\log_2 V`$ potential each).
- **Range Divisor-Count / Digit-Sum / Sqrt (`a[i] = f(a[i])`, CF 920F, CF 1791F, SP GSS4):** Prune when `mx <= fixed_point` (`<= 2` for $d(x)$, `<= 9` for digit sum, `<= 1` for $`\lfloor\sqrt{x}\rfloor`$). Each element converges in $`O(\log \log V)`$ or $O(1)$ steps $`\implies O((n \log \log V + q) \log n)`$.
- **Range Sqrt + Range Add (UOJ #228) & Range Floor-Division + Range Add (LOJ #6029):**
  - When `mx - floor(mx / d) == mn - floor(mn / d)` (or `mx - floor(sqrt(mx)) == mn - floor(sqrt(mn))`), every element in the node decreases by the **exact same constant** $`\Delta`$, so the nonlinear operation degenerates into a **range subtraction** lazy tag!
  - Potential $`\Phi = \sum_u \log(\text{mx}_u - \text{mn}_u + 1)`$ proves $`O((n + q) \log n \log V)`$ amortized time.
- **Range Bitwise AND / OR + Range Max / Sum:**
  - Maintain bitwise `and_v` and `or_v` in each node. Bit $b$ is uniform across the node iff bit $b$ of `(or_v ^ and_v)` is `0`.
  - For `a[i] &= x`: if `((or_v ^ and_v) & ~x) == 0`, every bit being cleared is identical across all elements in the node, so bitwise AND reduces to a range subtraction (uniform tag)!
  - Potential $`\Phi = \sum_u \text{popcount}(\text{or\_v}_u \oplus \text{and\_v}_u)`$ yields $`O((n \log V + q) \log n)`$ (or $`O((n + q) \log n \log V)`$ with range add).

---

## 2. Chinese National Team Papers & Foundational Lineage (国家集训队论文)

1. **Ji Ruyi (吉如一 / `jiry_2`, 杭州学军中学), 2016 — 《区间最值操作与历史最值问题》 (*Interval Most-Value Operations and Historical Most-Value Problems*, IOI 2016 中国国家候选队论文集 / 2016年国家集训队论文)**
   - **Primary theoretical foundation of Segment Tree Beats (吉司机线段树).**
   - Formalized the 3-way pruning algorithm (`v >= mx` break, `se < v < mx` tag, `v <= se` recurse) for range `chmin`/`chmax` + range sum.
   - Proved amortized $`O((n + m) \log n)`$ for pure `chmin`/`chmax` + sum via tag-class merging potential.
   - Proved amortized $`O((n + m) \log^2 n)`$ when combined with range addition via depth-weighted potential $`\Phi = \sum_{u \text{ tagged}} \text{depth}(u)`$.
   - Introduced **tag lifespan (标记的生存周期)**, dual-channel max/non-max additive tags (`add1, his_add1, add2, his_add2`), and $`(\max, +)`$ tag composition for historical maximum, historical minimum, and historical version sum queries.
   - Canonical Chinese OI benchmark problems analyzed/popularized alongside the paper:
     - **HDU 5306** (*Gorgeous Sequence*): range `chmin`, range max, range sum — original template.
     - **UOJ #164** (清华集训 2015 *V*): range add, range sub-clamped-at-0 ($`\max(a_i - x, 0)`$), range assign, point query, historical max query — unified $`(\max, +)`$ tag `(a, b)`.
     - **UOJ #169** (UR #11 *元旦老人与数列*): range add, range `chmax`, range min, range historical min.
     - **BZOJ 4695 / Luogu P10639** (*最佳女选手*): range add, range `chmin`, range `chmax`, range sum, range max, range min.
     - **Luogu P4314 / BZOJ 3064** (*CPU 监控*): range add, range assign, range max, range historical max.
     - **Luogu P6242** (*【模板】线段树 3（区间最值操作、区间历史最值）*): range add, range `chmin`, range sum, range max, range historical max (5 operations).
     - **UOJ #228** (*基础数据结构练习题*): range add + range $`\lfloor\sqrt{a_i}\rfloor`$ + range sum.
     - **LOJ #6029** (雅礼集训 2017 Day1 *市场*): range add + range $`\lfloor a_i / d \rfloor`$ + range min + range sum.

2. **Zhang Kunwei (张昆玮 / zkw), 2010 — 《统计的力量——线段树全接触》 (*The Power of Statistics: Complete Contact with Segment Trees*, NOI Winter Camp / Tsinghua Lecture Monograph)**
   - Foundational precursor on lazy propagation algebra, tag composition order, and constant-factor engineering for segment trees referenced across OI Wiki's segment tree articles.

---

## 3. Official Codeforces Resources & Verified Problem Inventory

### 3.1 Authoritative Codeforces Blog (Primary English Exposition by the Author)

- **Ji Ruyi (`jiry_2`), 2018 — *"A simple introduction to 'Segment tree beats'"***: `https://codeforces.com/blog/entry/57319`
  - English adaptation of Ji Ruyi's 2016 IOI China National Team paper covering:
    - Task 1: Range `chmin` + range max + range sum ($`O((n + q) \log n)`$).
    - Task 2: Range `chmin` + range `chmax` + range `add` + range sum ($`O((n + q) \log^2 n)`$ upper bound; notes the open conjecture that tight complexity may be $`O((n + q) \log n)`$).
    - Task 3: Historical maximum / minimum / sum queries via dual-channel tags.
    - Extension: Potential-based range modulo, GCD, and bitwise operations.

### 3.2 Unsolved Codeforces Practice Candidates (Strictly Excluded `solved_problem_ids`)

All problem IDs below are cross-checked against `solved_problem_ids` in `data/cf_profile.json` for `Raiden_Shougun` (**zero overlap**).

| Tier | Problem ID | Name | URL | Rating | Constraints | Variant / Sub-Technique Tested |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **Foundational** | `1791F` | Range Update Point Query | `https://codeforces.com/problemset/problem/1791/F` | 1500 | $`\sum n, \sum q \le 2 \times 10^5`$, $`a_i \le 10^9`$ | Introductory potential pruning: digit-sum converges to $`\le 9`$ in $`\le 3`$ steps (prune when `mx <= 9`) |
| **Core (1800–2000)** | `914D` | Bash and a Tough Math Puzzle | `https://codeforces.com/problemset/problem/914/D` | 1900 | $`n \le 5 \times 10^5`$, $`q \le 4 \times 10^5`$, $`a_i \le 10^9`$ | Beats-style early-exit bounded recursion on GCD segment tree (prune if `gcd % x == 0`, abort once `bad > 1`) |
| **Core (1800–2000)** | `920F` | SUM and REPLACE | `https://codeforces.com/problemset/problem/920/F` | 2000 | $`n, m \le 3 \times 10^5`$, $`a_i \le 10^6`$ | Potential-pruned range divisor-count $`d(a_i)`$ update (fixed point $`\le 2`$ in $`\le 6`$ steps; prune when `mx <= 2`) |
| **Stretch (> 2000)** | `444C` | DZY Loves Colors | `https://codeforces.com/problemset/problem/444/C` | 2400 | $`n, m \le 10^5`$ | Uniform-color potential segment tree: recurse until node is monochromatic, then convert color diff to range add |
| **Stretch (> 2000)** | `1638E` | Colorful Operations | `https://codeforces.com/problemset/problem/1638/E` | 2400 | $`n, q \le 10^6`$ | Monochromatic-interval potential pruning / color-lazy offset maintenance |
| **Stretch (> 2000)** | `1439C` | Greedy Shopping | `https://codeforces.com/problemset/problem/1439/C` | 2600 | $`n, q \le 2 \times 10^5`$, $`a_i, y \le 10^9`$ | Monotone-array prefix `chmax` (assign on suffix via binary search) + greedy segment tree walk |
| **Stretch (> 2000)** | `793F` | Julia the snail | `https://codeforces.com/problemset/problem/793/F` | 3000 | $`n, m, q \le 10^5`$ | Offline right-endpoint sweep + Segment Tree Beats conditional `chmax` (`if a[i] >= l then a[i] = r`) |
| **Stretch (> 2000)** | `679E` | Bear and Bad Powers of 42 | `https://codeforces.com/problemset/problem/679/E` | 3100 | $`n, q \le 10^5`$, $`x \le 10^9`$ | Potential segment tree tracking distance to next power of 42 (`min_dist`); range add / assign with repeated-add loop |
| **Stretch (> 2000)** | `855F` | Nagini | `https://codeforces.com/problemset/problem/855/F` | 3100 | $`q \le 5 \times 10^4`$, $`x \le 10^5`$ | Dual-layer Segment Tree Beats (`chmin` on positive & negative rays + active-index activation) |
| **Stretch (> 2000)** | `1572F` | Stations | `https://codeforces.com/problemset/problem/1572/F` | 3100 | $`n, q \le 2 \times 10^5`$ | Segment Tree Beats `chmin` coupled with secondary range-add/sum segment tree (updating broadcast counts on `mx` changes) |
| **Stretch (> 2000)** | `1824D` | LuoTianyi and the Function | `https://codeforces.com/problemset/problem/1824/D` | 3100 | $`n, q \le 10^6`$ | Offline sweep + historical version sum segment tree over last-occurrence monotone intervals |
| **Stretch (> 2000)** | `1290E` | Cartesian Tree | `https://codeforces.com/problemset/problem/1290/E` | 3300 | $`n \le 1.5 \times 10^5`$ | Canonical Olympiad-level Segment Tree Beats: incremental permutation insertion maintaining left/right bounds via `chmin` + `add` |

### 3.3 Already Solved by `Raiden_Shougun` (MUST EXCLUDE from Practice Ladder)

- **`438D`** (*The Child and Sequence*, 2300 — potential-pruned range modulo segment tree): **already solved**, do not recommend.
- **`997E`** (*Good Subsegments*, 3000 — historical minimum-count sum segment tree): **already solved**, do not recommend.
- **`526F`** (*Pudding Monsters*, 3000 — range-add + min-count segment tree): **already solved**, do not recommend.

*(Note: `Raiden_Shougun` has already solved `438D` and `997E` — two classic beats/historical-sum problems — despite `segment trees` showing 0 in the CF tag counter because CF tags those problems under `data structures` rather than `segment trees`. This is a valuable personalization insight for the report!)*

---

## 4. International Cross-Checks (Supplement Only)

- **USACO Guide — Segment Tree Beats:** `https://usaco.guide/adv/seg_beats` (authored by Benjamin Qi & Dustin Miao)
  - Cross-verifies Ji Ruyi's 2016 potential proof ($`O((n + q) \log n)`$ for `chmin`/`chmax` + sum, $`O((n + q) \log^2 n)`$ with range add), `break_condition` / `tag_condition` abstraction, and C++ template for `chmin + chmax + add + sum`.
- **CP-Algorithms — Segment Tree:** `https://cp-algorithms.com/data_structures/segment_tree.html`
  - Confirms standard lazy propagation foundations; **explicitly does not host a standalone Segment Tree Beats article**, reinforcing why OI Wiki (`https://oi-wiki.org/ds/seg-beats/`) and Ji Ruyi's 2016 National Team paper are the primary authoritative references.
- **Yosupo Library Checker (Verification Benchmark):** `https://judge.yosupo.jp/problem/range_chmin_chmax_add_range_sum`
  - Standard stress-test benchmark for full `chmin` + `chmax` + `add` + `sum` ($`N, Q \le 2 \times 10^5`$, $`|a_i|, |b| \le 10^{12}`$, testing 64-bit `int64_t` / `__int128` overflow safety and 1-value/2-value node invariants).
