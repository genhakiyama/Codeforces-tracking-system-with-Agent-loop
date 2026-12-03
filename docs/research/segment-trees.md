# Primary Source Research Notes: Segment Trees (线段树)

- **Compiled (UTC):** 2026-12-02
- **Target Topic:** Segment Trees (`segment trees`)
- **Account Calibration:** `Raiden_Shougun` (Rating 1764, Expert; Recommended Practice Band 1800–2000; Preferred Language `C++23`; `segment trees` solved = 0; dominant non-AC verdict: `WRONG_ANSWER` 52/126)
- **Source Priority Order (`SPEC.md` §2.3):**
  1. OI Wiki (`https://oi-wiki.org/`)
  2. Chinese National Team Papers (国家集训队论文 / NOI & IOI China National Team Papers)
  3. Official Codeforces API & Editorials (`https://codeforces.com/apiHelp`)
  4. International Cross-Checks (CP-Algorithms, USACO Guide)

---

## 1. OI Wiki Primary Sources (`https://oi-wiki.org/`)

### 1.1 Segment Tree Fundamentals — `https://oi-wiki.org/ds/seg/`

- **Definition & Tree Structure:**
  - A segment tree partitions an index interval $[1, n]$ recursively into dyadic intervals $[l, m]$ and $[m+1, r]$ where $`m = \lfloor (l+r)/2 \rfloor`$, until unit leaves $[i, i]$.
  - Every query or update range $[L, R]$ decomposes into at most $`O(\log n)`$ maximal canonical intervals (at most 2 nodes per depth level, $`\le 4\lceil \log_2 n \rceil`$ visited nodes total).
- **Heap-Index Space Bound ($4n$ Proof):**
  - Using 1-indexed binary heap numbering (`lc = 2p`, `rc = 2p + 1`), tree height is $`\lceil \log_2 n \rceil + 1`$.
  - Rounding leaf count up to the next power of two gives $`2^{\lceil \log_2 n \rceil}`$ leaves and maximum node index:

    ```math
    2^{\lceil \log_2 n \rceil + 1} - 1 < 2^{\log_2 n + 2} - 1 = 4n - 1 < 4n
    ```

  - Therefore, allocating `4 * n` nodes is strictly sufficient for all $`n \ge 1`$.
- **Algebraic Formulation (Monoid + Endomorphism Action):**
  - **Node values $`(S, \oplus, e)`$:** Associative merge `pushup(a, b) = a ⊕ b` with identity $`e \in S`$ (commutativity is **not** required, enabling bracket matching, matrix products, and prefix/suffix DP).
  - **Lazy tags $`(F, \circ, \mathrm{id})`$:** Endomorphisms acting on $S$ satisfying:
    1. Homomorphism: $`f(a \oplus b) = f(a) \oplus f(b)`$.
    2. Closure under composition: $`(g \circ f)(x) = g(f(x)) \in F`$.
    3. Identity tag: $`\mathrm{id}(x) = x`$.
  - **Time/Space Complexity:** Build $O(n)$, point/range update $`O(\log n)`$, range query $`O(\log n)`$, space $O(n)$ (up to $4n$).
- **Affine Lazy Propagation (`mul` + `add`, e.g., Luogu P3373):**
  - Canonical representation $f(x) = a x + b$ (**multiply first, then add / 先乘后加**) with identity $(1, 0)$.
  - Composing parent tag $`(a_p, b_p)`$ onto child tag $`(a_c, b_c)`$:

    ```math
    a_p(a_c x + b_c) + b_p = (a_p a_c)x + (a_p b_c + b_p)
    ```

  - `pushdown` order: update child aggregate `sum[c] = sum[c] * a_p + len[c] * b_p`, update `mul[c] *= a_p`, update `add[c] = add[c] * a_p + b_p`, then reset parent to `(1, 0)`.
- **Dynamic Allocation (动态开点线段树):**
  - Store explicit child indices `ls[p], rs[p]` allocated from a node pool on demand for large coordinate domains $[1, V]$ ($`V \le 10^9`$).
  - Creates $`O(\log V)`$ nodes per update; total space $`O(M \log V)`$ for $M$ updates. When combined with lazy tags, `pushdown` must allocate missing children before pushing.
- **Iterative / zkw Segment Tree (非递归线段树):**
  - Documented in `ds/seg/` (originating from Zhang Kunwei): pads leaves to $`M = 2^{\lceil \log_2(n+2) \rceil}`$ in a $2M$-sized array; open-interval bitwise traversal (`s = l + M - 1`, `t = r + M + 1`, while `s ^ t ^ 1`) avoids recursion overhead.
- **Segment Tree Optimized Graph Construction (线段树优化建图):**
  - Covered as an application in `ds/seg/`: builds two trees over vertices $`1 \dots n`$ — an **out-tree** (edges directed parent $`\to`$ children with weight $0$) and an **in-tree** (edges directed children $`\to`$ parent with weight $0$), sharing leaves.
  - A point-to-range or range-to-point directed edge reduces from $O(n)$ edges to $`O(\log n)`$ edges, reducing total graph size from $`O(n^2)`$ to $`O(n + m \log n)`$ for Dijkstra / 0-1 BFS / SCC.

### 1.2 Segment Tree Beats & Historical Extrema — `https://oi-wiki.org/ds/seg-beats/`

- **Interval Chmin/Chmax (`a[i] = min(a[i], v)`) + Range Sum:**
  - Each node maintains `(mx, se, cnt, sum)`: maximum value `mx`, strictly second-largest value `se` ($`-\infty`$ if all equal), count of elements equal to `mx` (`cnt`), and range `sum`.
  - Three-way recursion pruning:
    1. `v >= mx`: no element changes; return immediately.
    2. `se < v < mx`: only elements equal to `mx` change; update `sum += cnt * (v - mx)`, `mx = v`, attach tag, return.
    3. `v <= se`: recurse into both children and `pushup`.
- **Potential Analysis (势能分析):**
  - Pure `chmin`/`chmax` + range sum: amortized $`O((n + m) \log n)`$ (every deep recursion strictly merges distinct value classes / destroys tag classes).
  - Combined with range addition (`add` + `chmin`/`chmax`): amortized $`O((n + m) \log^2 n)`$ using depth-weighted potential $`\Phi = \sum_{u \text{ tagged}} \text{depth}(u)`$.
- **Historical Extrema & Tag Lifespan (历史最值与标记的生存周期):**
  - Track both the current cumulative additive tag (`add`) and the maximum prefix sum achieved by the tag since the last pushdown (`his_add`).
  - Merging parent `(add_p, his_add_p)` into child `(add_c, his_add_c)`:

    ```math
    \text{his\_add}_c \leftarrow \max(\text{his\_add}_c,\ \text{add}_c + \text{his\_add}_p), \qquad \text{add}_c \leftarrow \text{add}_c + \text{add}_p
    ```

  - When combined with `chmin` (Luogu P6242), partition values into **maximum elements** and **non-maximum elements**, maintaining dual-channel tags `(add1, his_add1)` and `(add2, his_add2)`.

### 1.3 Persistent Segment Tree (可持久化线段树 / 主席树) — `https://oi-wiki.org/ds/persistent-seg/`

- **Path Copying (路径复制):**
  - On each point update, clone only the $`O(\log n)`$ nodes along the root-to-leaf path, sharing unchanged left/right subtrees with the previous version.
  - Time $`O(\log n)`$ per update/query; total space $`O((n + m) \log n)`$.
- **Canonical Application:** Static range $k$-th smallest element (Luogu P3834) via prefix value segment trees where the frequency of value range $[L, R]$ in subarray $[l, r]$ equals `cnt[root[r]] - cnt[root[l-1]]`, enabling an $`O(\log V)`$ simultaneous descent.
- **Persistent Range Updates:** Avoid destructive `pushdown` by using **permanent tags (标记永久化)** when operations commute (e.g., range add + range sum).

### 1.4 Segment Tree Merging & Splitting — `https://oi-wiki.org/ds/seg-merge-split/`

- **Merging (`merge(u, v)`):**
  - Recursively merges two dynamic value segment trees; if either node is empty (`0`), returns the other in $O(1)$.
  - **Amortized Complexity Proof:** Every recursive call where both `u` and `v` are non-empty destroys one node (merging `v` into `u`). Since $N$ point insertions create at most $`O(N \log V)`$ nodes, total merging work across all merges is $`O(N \log V)`$.
- **Splitting (`split(u, k)`):**
  - Detaches the smallest $k$ elements (or a value interval $[L, R]$) into a new dynamic segment tree in $`O(\log V)`$ time and $`O(\log V)`$ newly allocated nodes.

### 1.5 Li Chao Segment Tree (李超线段树) — `https://oi-wiki.org/ds/li-chao-tree/`

- **Problem:** Insert lines $y = kx + b$ or segments defined on $[L, R]$, and query $`\max_i y_i(x_0)`$ (or $`\min`$) at an integer coordinate $`x_0`$.
- **Mechanism:** Each node covering $[l, r]$ stores the "dominant" line/segment at midpoint $`m = \lfloor (l+r)/2 \rfloor`$ using permanent tags (no `pushdown`). When inserting a new line, compare at $m$, keep the better one, and push the losing line down to the single half where the two lines can intersect.
- **Complexity:** Full-line insertion $`O(\log V)`$, segment insertion $`O(\log^2 V)`$ ($`O(\log V)`$ intervals $`\times`$ $`O(\log V)`$ descent), point query $`O(\log V)`$ (taking extremum along root-to-leaf path).

### 1.6 Nested Segment Trees (树套树) — `https://oi-wiki.org/ds/treetree/seg-seg/`

- Also see sibling OI Wiki pages: `https://oi-wiki.org/ds/treetree/seg-balanced/`, `https://oi-wiki.org/ds/treetree/fenwick-seg/`.
- **2D / Tree-Inside-Tree:** Outer segment tree over dimension 1, each node owning an inner dynamic segment tree (or balanced BST) over dimension 2; supports 2D point update / rectangle query or dynamic range $k$-th smallest in $`O(\log^2 n)`$ time and $`O(n \log^2 n)`$ space (using Fenwick outer + dynamic segment tree inner reduces constant factor and space).

### 1.7 Segment Tree Divide and Conquer / Offline Queries (线段树分治) — `https://oi-wiki.org/misc/seg-offline/`

- **Mechanism:** Represent each object's active lifetime $`[t_l, t_r]`$ by placing it on the $`O(\log Q)`$ canonical nodes of a segment tree over the time axis $[1, Q]$.
- **DFS Traversal:** Walk the time tree with a rollback-capable data structure (e.g., rollback DSU, linear basis): apply all objects attached to node $u$ on entry, answer queries at leaves, and undo changes on exit.
- **Complexity:** $`O(Q \log Q \cdot T_{\text{op}})`$ without requiring deletion support in the underlying structure.

---

## 2. Chinese National Team Papers & Foundational Monographs (国家集训队论文)

1. **Lin Tao (林涛), 2004 — 《线段树的应用》 (*Applications of Segment Trees*, 2004年国家集训队论文)**
   - Early Chinese National Team systematization of segment tree modeling for interval statistics, discretization, and sweep-line reductions.
2. **Xue Mao (薛矛), 2004 — 《解决动态统计问题的两把利刃——剖析线段树与矩形切割》 (*Two Sharp Blades for Dynamic Statistics: Dissecting Segment Trees and Rectangle Cutting*, 2004年国家集训队论文)**
   - Deep comparison of segment trees vs. rectangle cutting for dynamic interval coverage, color maintenance, and 2D rectangle union area/perimeter via scanline segment trees.
3. **Zhang Kunwei (张昆玮 / zkw), 2010 — 《统计的力量——线段树全接触》 (*The Power of Statistics: Complete Contact with Segment Trees*, Tsinghua / NOI Winter Camp lecture monograph)**
   - Formalized the **zkw Segment Tree** (bottom-up iterative complete binary tree, $2M$ memory, open-interval bitwise traversal), **permanent tags (标记永久化)**, and **differential values (差分)** for pushdown-free commutative range updates.
4. **Ji Ruyi (吉如一), 2016 — 《区间最值操作与历史最值问题》 (*Interval Most-Value Operations and Historical Most-Value Problems*, IOI 2016 中国国家候选队论文集 / 2016年国家集训队论文)**
   - Introduced **Segment Tree Beats (吉司机线段树 / 势能线段树)**:
     - Proved amortized $`O((n + m) \log n)`$ for range `chmin`/`chmax` + range sum via tag-class/distinct-value potential.
     - Proved amortized $`O((n + m) \log^2 n)`$ for range `chmin`/`chmax` + range add via depth-weighted potential $`\Phi = \sum_{u \text{ tagged}} \text{depth}(u)`$.
     - Formulated **tag lifespan (标记的生存周期)** and dual-channel additive tags (`max` vs. `non-max`) to maintain historical maxima (`his_max`) and historical sums alongside `chmin` + `add`.
     - Benchmark problems: HDU 5306 (*Gorgeous Sequence*), Luogu P4314 / BZOJ 4696 (*CPU 监控*), Luogu P6242 (*【模板】线段树 3*).
5. **Ren Xuandi (任轩笛), 2018 — 《解决树上连通块问题的一些技巧和工具》 (*Techniques and Tools for Tree Connected Component Problems*, IOI 2018 中国国家候选队论文集)**
   - Systematized **Overall DP via Segment Tree Merging (线段树合并维护整体 DP)** and chain-decomposition dynamic DP, showing how dynamic segment tree merging achieves $`O(n \log n)`$ amortized complexity on tree DP transitions.
6. **Historical Note on Li Chao Tree (李超线段树):**
   - Invented and popularized by **Li Chao (李超)** (IOI 2012 China Gold Medalist); benchmarked by `[HEOI2013] Segment` (Luogu P4097). Note: Li Chao did not publish a formal 2013 National Team paper on it; the canonical reference is OI Wiki (`https://oi-wiki.org/ds/li-chao-tree/`).

---

## 3. Official Codeforces Problem Inventory & Metadata

All candidate problems below are verified against Codeforces problemset metadata and **strictly checked against `solved_problem_ids` in `data/cf_profile.json`** for `Raiden_Shougun`.

### 3.1 Unsolved Practice Candidates (Zero Overlap with `solved_problem_ids`)

| Tier | Problem ID | Name | URL | Rating | Constraints | Variant / Technique |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **Foundational** | `1234D` | Distinct Characters Queries | `https://codeforces.com/problemset/problem/1234/D` | 1600 | $`\lvert s \rvert, q \le 10^5`$ | Point update, 26-bit mask monoid merge |
| **Foundational** | `339D` | Xenia and Bit Operations | `https://codeforces.com/problemset/problem/339/D` | 1700 | $`n \le 17`$ ($`2^n`$ leaves), $`m \le 10^5`$ | Alternating level OR/XOR point update |
| **Core (1800–2000)** | `920F` | SUM and REPLACE | `https://codeforces.com/problemset/problem/920/F` | 1900 | $`n, m \le 3 \times 10^5`$, $`a_i \le 10^6`$ | Potential-pruned range update ($d(x)$ converges to $`\le 2`$ in $`\le 6`$ steps) |
| **Core (1800–2000)** | `1208D` | Restore Permutation | `https://codeforces.com/problemset/problem/1208/D` | 1900 | $`n \le 2 \times 10^5`$ | Segment tree walk (binary search on prefix sums) |
| **Core (1800–2000)** | `1354D` | Multiset | `https://codeforces.com/problemset/problem/1354/D` | 1900 | $`n, q \le 10^6`$ | Value segment tree / order-statistic $k$-th deletion (tight memory/time) |
| **Core (1800–2000)** | `1478E` | Nezzar and Binary String | `https://codeforces.com/problemset/problem/1478/E` | 1900 | $`n, q \le 2 \times 10^5`$ | Reverse-time lazy range-assign + range-sum |
| **Core (1800–2000)** | `380C` | Sereja and Brackets | `https://codeforces.com/problemset/problem/380/C` | 2000 | $`\lvert s \rvert \le 10^6`$, $`m \le 10^5`$ | Non-commutative monoid merge `(matched, open, close)` |
| **Core (1800–2000)** | `242E` | XOR on Segment | `https://codeforces.com/problemset/problem/242/E` | 2000 | $`n, m \le 10^5`$, $`a_i, x \le 10^6`$ | Bit-decomposed lazy flip (20 bits) + range sum |
| **Stretch (> 2000)** | `474F` | Ant colony | `https://codeforces.com/problemset/problem/474/F` | 2100 | $`n, t \le 10^5`$, $`s_i \le 10^9`$ | Multi-field monoid `(gcd, min, min_cnt)` |
| **Stretch (> 2000)** | `1555E` | Boring Segments | `https://codeforces.com/problemset/problem/1555/E` | 2100 | $`n \le 3 \times 10^5`$, $`m \le 10^6`$ | Two pointers + lazy range-add / global-min coverage |
| **Stretch (> 2000)** | `52C` | Circular RMQ | `https://codeforces.com/problemset/problem/52/C` | 2200 | $`n, m \le 2 \times 10^5`$, $`\lvert a_i \rvert, \lvert v \rvert \le 10^6`$ | Lazy range-add + range-min with circular split ($l > r$) |
| **Stretch (> 2000)** | `1567E` | Non-Decreasing Dilemma | `https://codeforces.com/problemset/problem/1567/E` | 2200 | $`n, q \le 2 \times 10^5`$, $`a_i \le 10^9`$ | Non-commutative boundary-stitching monoid (prefix/suffix runs) |
| **Stretch (> 2000)** | `1295E` | Permutation Separation | `https://codeforces.com/problemset/problem/1295/E` | 2200 | $`n \le 2 \times 10^5`$ | Value-sweep + lazy prefix-cost range-add / global-min |
| **Stretch (> 2000)** | `558E` | A Simple Task | `https://codeforces.com/problemset/problem/558/E` | 2300 | $`n \le 10^5`$, $`q \le 5 \times 10^4`$ | 26-character lazy range-assign substring sorting |
| **Stretch (> 2000)** | `600E` | Lomsat gelral | `https://codeforces.com/problemset/problem/600/E` | 2300 | $`n \le 10^5`$ | Dynamic segment tree merging (dominant color sum on tree) |
| **Stretch (> 2000)** | `145E` | Lucky Queries | `https://codeforces.com/problemset/problem/145/E` | 2400 | $`n \le 10^6`$, $`m \le 3 \times 10^5`$ | Lazy flip tag + dual LIS/LDS monoid `(c4, c7, c47, c74)` |
| **Stretch (> 2000)** | `446C` | DZY Loves Fibonacci Numbers | `https://codeforces.com/problemset/problem/446/C` | 2400 | $`n, m \le 3 \times 10^5`$ | Linear-recurrence 2-parameter Fibonacci lazy tag |
| **Stretch (> 2000)** | `1439C` | Greedy Shopping | `https://codeforces.com/problemset/problem/1439/C` | 2400 | $`n, q \le 2 \times 10^5`$ | Monotone array lazy `chmax` (assign on suffix) + segment tree binary walk |
| **Stretch (> 2000)** | `786B` | Legacy | `https://codeforces.com/problemset/problem/786/B` | 2600 | $`n, q \le 10^5`$ | Segment tree optimized graph construction + Dijkstra |

### 3.2 Already Solved by `Raiden_Shougun` (MUST EXCLUDE from Practice Set)

- `438D` (2300, *The Child and Sequence* — potential-pruned range modulo segment tree): **already solved**, do not recommend.
- `997E` (3000, *Good Subsegments* — historical minimum-count sum segment tree): **already solved**, do not recommend.
- `526F` (3000, *Pudding Monsters* — range-add + min-count segment tree): **already solved**, do not recommend.

---

## 4. International Cross-Checks (Supplement Only)

- **CP-Algorithms — Segment Tree:** `https://cp-algorithms.com/data_structures/segment_tree.html`
  - Confirms $4n$ space bound, recursive `build`/`query`/`update`, lazy propagation, segment tree binary search ("searching for the first element greater than a given amount"), and 2D segment trees. Note: does not host a standalone persistent segment tree article.
- **USACO Guide — Segment Tree Beats:** `https://usaco.guide/advanced/seg-tree-beats`
  - Cross-verifies Ji Ruyi's 2016 potential proof for `chmin`/`chmax` ($`O((n+m)\log n)`$ without add, $`O((n+m)\log^2 n)`$ with add) and range modulo pruning.
- **USACO Guide — Persistent Data Structures:** `https://usaco.guide/advanced/persistent`
  - Cross-verifies path copying ($`O(\log n)`$ nodes per point update) vs. fat-node approaches for persistent segment trees.
