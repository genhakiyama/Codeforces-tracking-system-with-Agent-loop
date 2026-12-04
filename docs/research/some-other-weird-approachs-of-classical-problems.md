# Primary-Source Research Notes: Non-Classical ("Weird") Approaches to Classical Problems

- **Compiled (UTC):** 2026-12-04
- **Target Topic:** Some other weird (non-classical / paradigm-shifting) approaches to classical competitive programming problems
- **Account Calibration:** `Raiden_Shougun` (Rating 1764, Expert; Recommended Practice Band 1800–2000; Preferred Language `C++23`; Weak Core Tags: `segment trees` (0), `shortest paths` (1), `bitmasks` (2), `dsu` (2), `divide and conquer` (2), `strings` (3), `graphs` (5); Dominant non-AC verdict: `WRONG_ANSWER` 52/126)
- **Source Priority Order (`SPEC.md` §2.3):**
  1. OI Wiki (`https://oi-wiki.org/`)
  2. Chinese National Team Papers (国家集训队论文 / NOI & IOI China National Team Papers)
  3. Official Codeforces API & Editorials (`https://codeforces.com/apiHelp`), Luogu (`https://www.luogu.com.cn/`), and QOJ (`https://qoj.ac/`)
  4. International Cross-Checks (CP-Algorithms, USACO Guide)

---

## 1. OI Wiki Primary Sources (`https://oi-wiki.org/`)

### 1.1 Non-Classical Offline Replacements for Heavy Data Structures

#### A. Parallel Binary Search (整体二分) — `https://oi-wiki.org/misc/parallel-binsearch/`

- **Classical Problem:** Answer $Q$ range $k$-th smallest queries (static or with point modifications) or multi-query threshold problems. The standard online solution requires a Persistent Segment Tree (Chair Tree) or a 2D Fenwick-of-Segment-Trees ($`O(N \log^2 N)`$ space).
- **Weird / Non-Classical Approach:** Binary search all $Q$ queries **simultaneously** over the value domain $`[L, R]`$ using only a 1D Fenwick Tree ($`O(N)`$ space).
- **Five Necessary Conditions (OI Wiki):**
  1. Each query's answer is binary-searchable (monotonic predicate).
  2. Contributions of modifications to the decision predicate are mutually independent.
  3. Each modification's contribution is a fixed value independent of the current binary-search threshold `mid`.
  4. Contributions are commutative and associative (additive).
  5. Offline processing is allowed.
- **Complexity:** If the decision step at level $`[L, R]`$ touches only the active operations/queries passed into that recursive call (critical invariant: never clear the whole Fenwick Tree; undo only the modifications applied in the current call), each operation participates in at most $`O(\log V)`$ levels, yielding $`O((N + Q) \log V \log N)`$ time and $`O(N + Q)`$ space.

#### B. CDQ Divide & Conquer (CDQ 分治) — `https://oi-wiki.org/misc/cdq-divide/`

- **Classical Problem:** 3D partial order counting ($`x_i \le x_j, y_i \le y_j, z_i \le z_j`$), dynamic 2D point queries, and 1D/1D DP with non-monotonic transitions. Standard online approach uses 2D trees ($`O(N \log^2 N)`$ memory).
- **Weird / Non-Classical Approach:** Treat the time axis (or first coordinate) as a merge-sort recursion tree. To compute the left half's contribution to the right half:
  1. Recursively solve $`[l, m]`$ (for DP, strictly in-order: left $\to$ cross $\to$ right; for static point pairs, post-order works too).
  2. Sort $`[l, m]`$ and $`[m+1, r]`$ by the second coordinate $`y`$, sweep with two pointers, and maintain the third coordinate $`z`$ in a 1D Fenwick Tree.
  3. Roll back the Fenwick Tree entries inserted from $`[l, m]`$ (never `memset` the whole array!).
  4. Recursively solve $`[m+1, r]`$.
- **Complexity:** $`O(N \log^2 N)`$ time, $`O(N)`$ space.

#### C. Segment Tree Divide & Conquer on Time (线段树分治) — `https://oi-wiki.org/ds/seg-offline/`

- **Classical Problem:** Dynamic graph connectivity / dynamic bipartiteness under edge insertions AND deletions. Online deterministic algorithms (Holm–de Lichtenberg–Thorup / Euler Tour Trees) are notoriously complex.
- **Weird / Non-Classical Approach:** Eliminate deletions completely by mapping every edge's active lifespan $`[l_e, r_e]`$ onto $`O(\log T)`$ canonical nodes of a Segment Tree built over the timeline $`[1, T]`$.
- **Execution Mechanism:** Perform a single DFS over the time Segment Tree paired with a **Rollback DSU** (union by rank/size **without** path compression, recording each union on a stack):
  - Entering node `u`: apply all edges stored at `u` into the Rollback DSU.
  - At leaf `t`: answer the query at timestamp `t` in $`O(1)`$ or $`O(\log N)`$.
  - Leaving node `u`: pop the rollback stack back to the saved snapshot size.
- **Complexity:** Each edge is inserted into $`O(\log T)`$ nodes; each insertion/rollback takes $`O(\log N)`$ time. Total time $`O((Q + M \log T) \log N)`$, space $`O(N + M \log T)`$.

#### D. Two-Stack Queue / Sliding Window Aggregation (双栈模拟队列) — `https://oi-wiki.org/ds/queue/`

- **Classical Problem:** Maintain the aggregate of a sliding window $`[l, r]`$ (or two-pointer range) for an associative but **non-invertible** semigroup operation (e.g., range `gcd`, range matrix product, range 0/1 knapsack DP vector, range linear basis). Standard approaches use a Segment Tree or Sparse Table ($`O(N \log N)`$ or $`O(N \log N \cdot W)`$).
- **Weird / Non-Classical Approach:** Simulate a queue with two stacks: a **back stack** (`S_in`) storing suffix aggregates from the split point rightward, and a **front stack** (`S_out`) storing prefix aggregates from the split point leftward.
  - `push_back(x)`: push `x` onto `S_in`, updating `agg_in = agg_in ⊕ x`.
  - `pop_front()`: if `S_out` is empty, pop every element from `S_in` one by one and push onto `S_out`, recomputing suffix aggregates from the bottom of `S_out` upward (`O(k)` for `k` elements). Then pop the top of `S_out`.
  - `query()`: combine `S_out.top().agg ⊕ S_in.top().agg` in **one** semigroup merge!
- **Potential Proof:** Define potential $`\Phi = |S_{\text{in}}|`$. Each `push_back` increases $`\Phi`$ by 1 (amortized cost $`O(1)`$). A rebuild moving $`k`$ items from `S_in` to `S_out` does $`k`$ merges and drops $`\Phi`$ by $`k`$, so amortized cost per operation is strictly $`O(1)`$ semigroup merges (e.g., $`O(N)`$ total for sliding window GCD instead of $`O(N \log N)`$!).

---

### 1.2 Graph Theory: Algebraic, Orientation, and Implicit-Edge Tricks

#### A. Degree-Oriented 3-Cycle & 4-Cycle Counting (三元环 / 四元环计数) — `https://oi-wiki.org/graph/rings-count/`

- **Classical Problem:** Count triangles ($`C_3`$) or 4-cycles ($`C_4`$) in an undirected simple graph $`G = (V, E)`$ with $`n`$ vertices and $`m`$ edges. Naive enumeration is $`O(n^3)`$ or $`O(nm)`$.
- **Weird / Non-Classical Approach:** Orient every undirected edge $`(u, v)`$ from the lower-degree endpoint to the higher-degree endpoint (breaking ties by vertex ID):

```math
u \to v \iff \bigl(\deg(u) < \deg(v)\bigr) \lor \bigl(\deg(u) = \deg(v) \land u < v\bigr)
```

- **Key Out-Degree Bound Proof (OI Wiki):**
  - The oriented graph is strictly a DAG.
  - For every vertex $`u`$, its out-degree satisfies $`\deg^+(u) \le \sqrt{2m}`$.
  - *Proof:* Every out-neighbor $`v`$ of $`u`$ has $`\deg(v) \ge \deg(u) \ge \deg^+(u)`$. Summing degrees over all out-neighbors of $`u`$ gives $`(\deg^+(u))^2 \le \sum_{u \to v} \deg(v) \le \sum_{w \in V} \deg(w) = 2m`$, hence $`\deg^+(u) \le \sqrt{2m}`$.
- **Triangle Counting ($`O(m \sqrt{m})`$):** Every triangle in $`G`$ becomes a unique directed configuration $`u \to v, u \to w, v \to w`$. For each $`u`$, mark all $`u \to v`$, then for each $`u \to v`$ iterate $`v \to w`$ and count marked $`w`$. Total iterations:

```math
\sum_{u \in V} \sum_{u \to v} \deg^+(v) = \sum_{(u, v) \in E} \deg^+(v) \le m \sqrt{2m} = O(m \sqrt{m})
```

- **4-Cycle Counting ($`O(m \sqrt{m})`$):** Every 4-cycle has a unique vertex $`u`$ of maximum rank under the degree ordering. Enumerate unordered paths $`u - v \to w`$ (first edge in the undirected graph to any $`v`$ with rank $`< u`$, second edge in the oriented DAG $`v \to w`$ with rank $`w < u`$). Counting pairs sharing endpoints $`(u, w)`$ via a frequency array `cnt[w]` gives exact $`C_4`$ count in $`O(m \sqrt{m})`$.

#### B. Borůvka's Algorithm for Implicit Complete Graphs (Borůvka 最小生成树) — `https://oi-wiki.org/graph/mst/`

- **Classical Problem:** Compute the Minimum Spanning Tree (MST) on a complete graph of $`n = 2 \cdot 10^5`$ vertices where edge weights are defined implicitly (e.g., $`w(u, v) = a_u \oplus a_v`$, or Manhattan distance, or interval costs). Kruskal ($`O(n^2 \log n)`$) and Prim ($`O(n^2)`$) both TLE/MLE.
- **Weird / Non-Classical Approach:** Use **Borůvka's Algorithm** (multi-component parallel augmentation):
  1. Start with $`n`$ components.
  2. In each round, for every component $`C`$, query a data structure (e.g., **0-1 Trie**, Segment Tree, or KD-Tree) to find the minimum-weight edge connecting $`C`$ to **any vertex outside** $`C`$ (breaking ties consistently by vertex ID to guarantee acyclicity).
  3. Merge components along all chosen edges via DSU.
- **Round Bound Proof:** Every active component merges with at least one other component per round, so the number of components at least halves each round: at most $`\lceil \log_2 n \rceil`$ rounds.
- **Application to Xor-MST (CF 888G):** Even weirder — Borůvka on a 0-1 Trie reduces directly to a top-down recursion on the Trie: at each bit node having both `0`-subtree $`L`$ and `1`-subtree $`R`$, all edges inside $`L`$ or $`R`$ have smaller MSB than edges crossing $`(L, R)`$, so the MST must contain **exactly one** crossing edge between $`L`$ and $`R`$ (found by querying the smaller subtree into the larger subtree's Trie in $`O(n \log n \log A)`$ total!).

#### C. Segment-Tree-Optimized Graph Construction (线段树优化建图) — `https://oi-wiki.org/ds/seg/`

- **Classical Problem:** Shortest paths (Dijkstra / 0-1 BFS) or Strongly Connected Components (Tarjan) where edges connect a vertex $`u`$ to a range $`[l, r]`$, or a range $`[l, r]`$ to $`u`$, or range-to-range. Direct expansion creates $`O(n^2)`$ edges.
- **Weird / Non-Classical Approach:** Build two Segment Trees sharing the $`n`$ original vertices as leaves:
  - **Out-tree (downward):** parent $`\to`$ children with weight $`0`$ (allows $`u \to [l, r]`$ via $`O(\log n)`$ edges).
  - **In-tree (upward):** children $`\to`$ parent with weight $`0`$ (allows $`[l, r] \to u`$ via $`O(\log n)`$ edges).
  - For range-to-range $`[l_1, r_1] \to [l_2, r_2]`$ of weight $`w`$, create a single auxiliary virtual vertex $`v_{\text{aux}}`$, link $`[l_1, r_1] \to v_{\text{aux}}`$ (weight $`w`$), and $`v_{\text{aux}} \to [l_2, r_2]`$ (weight $`0`$), keeping edges $`O(\log n)`$ instead of $`O(\log^2 n)`$.
- **Complexity:** Reduces graph to $`O(n + m)`$ vertices and $`O(n + m \log n)`$ edges; Dijkstra runs in $`O((n + m \log n) \log n)`$.

#### D. General Graph Maximum Matching via Tutte Matrix (Tutte 矩阵与随机化代数匹配) — `https://oi-wiki.org/graph/graph-matching/general-match/`

- **Classical Problem:** Maximum matching in a non-bipartite general graph (standard solution: Edmonds' Blossom algorithm with odd-cycle contraction).
- **Weird / Non-Classical Approach:** Algebraic reduction via the **Tutte Matrix** $`T(G)`$, an $`n \times n`$ skew-symmetric matrix over indeterminate variables $`x_{i, j}`$ ($`i < j`$):

```math
T_{i, j} = \begin{cases} x_{i, j} & \text{if } (i, j) \in E \text{ and } i < j \\ -x_{j, i} & \text{if } (i, j) \in E \text{ and } i > j \\ 0 & \text{otherwise} \end{cases}
```

- **Tutte's Theorem (1947) & Lovász's Rank Theorem (1979):**
  - $`G`$ has a perfect matching iff $`\det(T(G)) \not\equiv 0`$ as a multivariate polynomial.
  - More generally, the maximum matching size $`\nu(G)`$ equals half the rank of $`T(G)`$: $`\nu(G) = \frac{1}{2} \operatorname{rank}(T(G))`$.
- **Randomized Algorithm (Schwartz–Zippel Lemma):** Substitute each $`x_{i, j}`$ uniformly at random from a large prime field $`\mathbb{F}_p`$ (e.g., $`p = 998244353`$ or $`10^9 + 7`$). The error probability that the rank drops is at most $`n / p`$. Computing the rank takes $`O(n^3)`$ Gaussian elimination (just ~15 lines of code instead of 100+ lines of Blossom!). Using Mucha–Sankowski / Harvey's matrix-inverse updates, one can also reconstruct the actual matching in $`O(n^3)`$ (detailed in Yang Jiaqi's 2017 Chinese National Team paper).

---

### 1.3 Dynamic Programming & String Algorithms: Bit-Parallelism, Convexity, and Polynomials

#### A. WQS Binary Search / Aliens Trick (WQS 二分 / 带权二分) — `https://oi-wiki.org/dp/opt/wqs/`

- **Classical Problem:** Optimize a score while choosing **exact** $`k`$ items/segments/edges (e.g., partition an array into $`k`$ segments, or choose $`k`$ white edges in an MST). Direct DP is $`O(nk)`$ or $`O(n^2 k)`$.
- **Weird / Non-Classical Approach:** If the optimal value function $`g(x)`$ (optimal cost using $`x`$ items) is convex (or concave), drop the constraint $`x = k`$ and add a Lagrangian penalty/slope $`\lambda`$ to every chosen item:

```math
h(\lambda) = \min_{x} \bigl(g(x) - \lambda x\bigr)
```

- **Geometric Proof (Supporting Tangent Line):** Minimizing $`g(x) - \lambda x`$ finds the $`y`$-intercept of the line with slope $`\lambda`$ tangent to the lower convex hull of $`(x, g(x))`$. Since $`g(x)`$ is convex, the tangency point $`x^*(\lambda)`$ is monotonic in $`\lambda`$. Binary search on $`\lambda`$ to hit $`x^*(\lambda) = k`$, then recover $`g(k) = h(\lambda) + \lambda k`$.
- **Critical Collinearity Pitfall (WRONG_ANSWER Guardrail):** When multiple $`x`$ share the same optimal slope $`\lambda`$ (flat/collinear hull segments), the unconstrained DP might jump over $`k`$. Always break ties consistently (e.g., prefer **minimum** $`x`$ on equal cost) and binary search for the boundary $`\lambda`$ where $`x_{\min}(\lambda) \le k`$, then compute $`g(k) = h(\lambda) + \lambda k`$ using the target $`k`$ (NOT $`x_{\min}(\lambda)`$!).

#### B. Slope Trick (维护分段线性凸函数) — `https://oi-wiki.org/dp/opt/slope-trick/`

- **Classical Problem:** 2D DP $`dp[i][x] = \min_{y \le x} dp[i-1][y] + |a_i - x|`$ (e.g., making an array non-decreasing with minimum $`L_1`$ modification cost). Standard DP is $`O(N^2)`$ after coordinate compression.
- **Weird / Non-Classical Approach:** Observe that $`f_i(x) = dp[i][x]`$ is a **piecewise-linear convex function** whose slope changes only at integer breakpoints. Represent $`f_i(x)`$ implicitly by its minimum value `min_val` and a max-heap `L` storing the breakpoints where slope increases by 1 (and optionally a min-heap `R` for positive slopes).
- **Transition in $`O(\log N)`$:**
  - Taking prefix minimum $`\min_{y \le x} f(y)`$ simply discards the positive-slope heap `R` (clamps slope $`\le 0`$).
  - Adding $`|x - a_i|`$ pushes $`a_i`$ twice into `L` (if $`a_i \le \max(L)`$), pops the largest breakpoint $`t = \max(L)`$ into `R` (or discards it if taking prefix min), and adds $`t - a_i`$ to `min_val`.
- **Complexity:** Reduces $`O(N^2)`$ DP to $`O(N \log N)`$ time and $`O(N)`$ space in ~10 lines of C++.

#### C. Bitset & Bit-Parallel Optimizations (Knapsack, LCS, Dynamic String Matching) — `https://oi-wiki.org/lang/bitset/`, `https://oi-wiki.org/dp/knapsack/`, `https://oi-wiki.org/string/match/`

- **Subset Sum with $`\sum a_i = S`$ in $`O(S \sqrt{S} / w)`$:**
  - *Classical:* $`O(NS)`$ boolean DP.
  - *Weird Approach:* Group identical weights ($`c`$ copies of weight $`v`$) and apply **binary splitting** ($`1, 2, 4, \dots, c - (2^k - 1)`$). Because $`\sum a_i = S`$, the number of distinct weights is at most $`O(\sqrt{S})`$, and after binary splitting the total number of items is strictly $`O(\sqrt{S} \log S)`$ — in fact, a tighter analysis ($`\sum \lfloor \log_2 c_v \rfloor`$ subject to $`\sum v \cdot c_v = S`$) bounds the total item count by $`O(\sqrt{S})`$! Applying `dp |= (dp << w)` on a `std::bitset<S + 1>` runs in $`O(S \sqrt{S} / w)`$.
- **Bit-Parallel LCS (Hyyrö 2004 / Crochemore et al. 2001) in $`O(NM / w)`$:**
  - *Classical:* $`O(NM)`$ DP table.
  - *Weird Approach:* Store the horizontal delta vector $`L_i[j] = \text{LCS}(A[1..i], B[1..j]) - \text{LCS}(A[1..i], B[1..j-1]) \in \{0, 1\}`$ as an $`M`$-bit bitset $`S`$. Precompute for each character $`c`$ its occurrence mask $`P[c]`$ in $`B`$. For each character $`A[i]`$, let $`U = S \mid P[A[i]]`$. Using bit-vector subtraction (borrow propagation simulates carrying the DP maximum across consecutive `0`s!):

```math
S_{\text{new}} = U \mathbin{\&} \neg\bigl(U - ((S \ll 1) \mid 1)\bigr)
```

  - *(Equivalently, Hyyrö's 4-operation form using complemented mask $`V = \neg S`$ and $`X = V \mathbin{\&} P[A[i]]`$: $`V_{\text{new}} = (V + X) \mid (V - X)`$, requiring only 4 bitwise/arithmetic operations per word!)* The final LCS length is `popcount(S)`.
- **Dynamic String Matching via Bitset Shift-And ($`O(NM/w)`$, CF 914F):**
  - *Classical:* KMP/SAM handles static text, but fails when single characters in the text `s` are updated dynamically.
  - *Weird Approach:* Maintain 26 bitsets `pos[c]` where bit `i` is `1` iff `s[i] == c`. A single-character update flips 2 bits in $`O(1)`$. To count occurrences of pattern `p` in substring `s[l..r]`, initialize `ans.set()` and for `j = 0..|p|-1` execute `ans &= (pos[p[j]] >> j)`. Count bits in `[l, r - |p| + 1]` in $`O(N \cdot |p| / w)`$!
- **Wildcard String Matching via FFT ($`O(N \log N)`$) — `https://oi-wiki.org/math/poly/fft/`:**
  - *Classical:* KMP cannot handle wildcards (`*` / `?`) because the equality relation is no longer transitive!
  - *Weird Approach:* Map characters to integers $`1 \dots 26`$ and wildcards to $`0`$. Reverse pattern $`P`$ into $`P'`$ and define the mismatch polynomial:

```math
C(k) = \sum_{j=0}^{m-1} (S_{k+j} - P_j)^2 S_{k+j} P_j = \sum (S^3 P - 2 S^2 P^2 + S P^3)
```

  - Because every term is non-negative, $`C(k) = 0`$ if and only if $`P`$ matches $`S`$ starting at $`k`$ (with `0` matching anything). Compute with 3 FFT/NTT convolutions in $`O((n + m) \log(n + m))`$.

---

## 2. Chinese National Team Papers (国家集训队论文 / NOI & IOI China Papers)

1. **许昊然 (2013), 《浅谈数据结构题的几个非经典解法》** (*On Several Non-Classical Solutions to Data Structure Problems*, IOI 2013 Chinese National Team Paper Collection):
   - Systematized **Parallel Binary Search (整体二分)**, **Binary Grouping (二进制分组)** for turning static data structures into online dynamic ones (amortized $`O(\log N)`$ factor), and **Time Divide & Conquer** as lightweight replacements for heavy 2D/persistent trees.
   - Established the 5 formal conditions for Parallel Binary Search and proved the $`O((N + Q) \log V \log N)`$ bound when rollback/undo is scoped strictly to the active subproblem.

2. **王钦石 (2012), 《浅析一类二分方法》** (*Brief Analysis of a Class of Binary Search Methods*, IOI 2012 Chinese National Team 2nd Homework):
   - Introduced **WQS Binary Search (带权二分 / Aliens Trick)** to the Chinese OI community before IOI 2016 Aliens.
   - Provided the formal geometric proof via supporting tangent lines on the convex hull of $`(k, f(k))`$ and analyzed exact tie-breaking for collinear points.

3. **陈丹琦 (2008), 《从《Cash》谈一类分治算法的应用》** (*On Applications of a Class of Divide-and-Conquer Algorithms from "Cash"*, IOI 2008 / National Team):
   - Originated **CDQ Divide & Conquer (CDQ 分治)**, demonstrating how dynamic convex-hull DP and offline 3D partial order queries can be solved without self-balancing BSTs or nested segment trees.

4. **陈胤伯 (2015), 《浅谈图的匹配算法及其应用》** (*On Graph Matching Algorithms and Their Applications*, IOI 2015 Chinese National Team Paper Collection) & **杨家齐 (2017), 《基于线性代数的一般图匹配》** (*General Graph Matching Based on Linear Algebra*, IOI 2017 Chinese National Team Candidate Paper):
   - Detailed the algebraic **Tutte Matrix** approach to general graph maximum matching, combining Lovász's rank theorem, Schwartz–Zippel randomized evaluation over $`\mathbb{F}_p`$, and dynamic matrix-inverse elimination (Sherman–Morrison / block updates) to construct an actual maximum matching in $`O(n^3)`$ without Edmonds' Blossom algorithm.

5. **袁方舟 (2019), 《浅谈杨氏矩阵在信息学竞赛中的应用》** (*On Applications of Young Tableaux in Competitive Programming*, IOI 2019 Chinese National Team Candidate Paper Collection):
   - Connected classical **LIS / $`k`$-LIS** problems to **Young Tableaux (杨表)** via the **Robinson–Schensted–Knuth (RSK)** correspondence and **Greene's Theorem** (the sum of the lengths of the first $`k`$ rows of the Young tableau equals the maximum size of a union of $`k`$ increasing subsequences). Showed how maintaining only the first $`\sqrt{n}`$ rows of $`P`$ and the first $`\sqrt{n}`$ rows of $`P^T`$ computes the entire Young tableau shape in $`O(n \sqrt{n} \log n)`$.

6. **黄佳旭 (2024), 《浅谈一类基于线段树分治的信息维护算法》** (*On a Class of Information Maintenance Algorithms Based on Segment Tree Divide & Conquer*, IOI 2024 Chinese National Team Paper Collection):
   - Generalized **Segment Tree Divide & Conquer (线段树分治)** beyond simple offline deletions to online/queue-like deletion structures and general non-invertible monoid/rollback maintenance, including amortized **Queue-like Undo** (converting a stack-only rollback structure into a FIFO queue deletion structure in $`O(\log N)`$ amortized overhead per operation).

---

## 3. Verified Problems: Codeforces, Luogu & QOJ

> **Profile Exclusion Check:** Every Codeforces problem ID below has been cross-checked against `solved_problem_ids` in `data/cf_profile.json` (**0 overlaps**).

| Platform & ID | Title & Direct URL | Rating / Difficulty | Classical vs. Weird Approach | Key Constraints / Notes |
| --- | --- | --- | --- | --- |
| **Luogu P1989** | [【模板】无向图三元环计数](https://www.luogu.com.cn/problem/P1989) | 普及+/提高 (~1600 CF eq.) | Naive $`O(n^3)`$ vs. **Degree-Oriented DAG** $`O(m\sqrt{m})`$ | $`n \le 10^5, m \le 2 \cdot 10^5`$ |
| **CF 1695C** | [Zero Path](https://codeforces.com/problemset/problem/1695/C) | 1700 | Bitset subset-sum DP vs. **Parity + Min/Max Continuity Observation** $`O(nm)`$ | $`n, m \le 1000`$, grid values $`\pm 1`$ |
| **CF 1548B** | [Integers Have Friends](https://codeforces.com/problemset/problem/1548/B) | 1800 | Sparse Table / SegTree $`O(n \log n)`$ vs. **Two-Stack Queue (SWAG)** $`O(n)`$ | $`n \le 2 \cdot 10^5`$, difference array GCD $`> 1`$ |
| **CF 1830B** | [The BOSS Can Count Pairs](https://codeforces.com/problemset/problem/1830/B) | 2000 | $`O(n^2)`$ pair counting vs. **Sqrt-Thresholding** on $`\min(a_i, a_j) \le \sqrt{2n}`$ | $`n \le 2 \cdot 10^5`$, $`a_i a_j = b_i + b_j`$ |
| **Luogu P5787** | [【模板】线段树分治 / 二分图](https://www.luogu.com.cn/problem/P5787) | 提高+/省选- (~2100 CF eq.) | Online dynamic graph vs. **Segment Tree Divide + Rollback DSU** | $`n \le 10^5, m \le 2 \cdot 10^5, k \le 10^5`$ |
| **CF 888G** | [Xor-MST](https://codeforces.com/problemset/problem/888/G) | 2300 | Kruskal $`O(n^2 \log n)`$ vs. **Borůvka + 0-1 Trie Recursion** $`O(n \log n \log A)`$ | $`n \le 2 \cdot 10^5, a_i < 2^{30}`$ |
| **CF 755F** | [PolandBall and Gifts](https://codeforces.com/problemset/problem/755/F) | 2300 | $`O(nk)`$ subset sum vs. **Binary-Split Bitset Subset Sum** $`O(n\sqrt{n}/w)`$ | $`n \le 10^6`$, cycle decomposition sum $`= n`$ |
| **CF 713C** | [Sonya and Problem Without a Legend](https://codeforces.com/problemset/problem/713/C) | 2400 | $`O(n^2)`$ DP vs. **Slope Trick (Single Max-Heap)** $`O(n \log n)`$ | $`n \le 3000`$ (works for $`n \le 5 \cdot 10^5`$) |
| **CF 914F** | [Substrings in a String](https://codeforces.com/problemset/problem/914/F) | 2400 | Dynamic Suffix Automaton / Sqrt vs. **Bitset Shift-And** $`O(nq/w)`$ | $`|s| \le 10^5, q \le 10^5, \sum |y| \le 10^5`$ |
| **CF 813F** | [Bipartite Checking](https://codeforces.com/problemset/problem/813/F) | 2500 | Online dynamic bipartiteness vs. **Segment Tree Divide + Rollback DSU** | $`n, q \le 10^5`$, toggle edges |
| **CF 786B** | [Legacy](https://codeforces.com/problemset/problem/786/B) | 2600 | Dense $`O(n^2)`$ Dijkstra vs. **Segment-Tree-Optimized Graph Construction** | $`n, q \le 10^5`$, point-to-range & range-to-point |
| **Luogu P3527** | [[POI2011] MET-Meteors](https://www.luogu.com.cn/problem/P3527) | 省选/NOI- (~2500 CF eq.) | Per-country binary search $`O(nk \log k)`$ vs. **Parallel Binary Search + BIT** | $`n, m, k \le 3 \cdot 10^5`$ |
| **Luogu P4389** | [付公主的背包](https://www.luogu.com.cn/problem/P4389) | 省选/NOI- (~2600 CF eq.) | $`O(nm)`$ unbounded knapsack vs. **Generating Function $`\ln`$ + $`\exp`$ (NTT)** $`O(m \log m)`$ | $`n, m \le 10^5`$, $`\ln(1/(1-x^v)) = \sum_{k \ge 1} \frac{x^{kv}}{k}`$ |
| **QOJ #10706** | [Red-Blue MST](https://qoj.ac/problem/10706) | Universal Cup / ICPC (~2600+ CF eq.) | Constrained MST vs. **WQS Binary Search / Matroid Partition** | 3rd Universal Cup (Kraków) / Osijek Camp |
| **QOJ #7739** | [Knapsack](https://qoj.ac/problem/7739) | ICPC Nanjing 2023 (~2500+ CF eq.) | Standard knapsack vs. **Structural Greedy + Split Knapsack** | 2023 ICPC Asia Nanjing Regional Contest |

---

## 4. International Cross-Checks (CP-Algorithms & Academic Primary Literature)

- **CP-Algorithms — Deleting from a Data Structure in $`O(T(n) \log n)`$:** `https://cp-algorithms.com/data_structures/deleting_from_ds.html`
  - Confirms the Segment Tree on Time + Rollback DSU framework (matching OI Wiki `ds/seg-offline/` and Huang Jiaxu 2024).
- **CP-Algorithms — Minimum Stack / Minimum Queue:** `https://cp-algorithms.com/data_structures/stack_queue_minimum.html`
  - Confirms the Two-Stack Queue (SWAG) amortized $`O(1)`$ construction for arbitrary associative operations without inverses (matching OI Wiki `ds/queue/`).
- **CP-Algorithms — Fast Fourier Transform & String Matching:** `https://cp-algorithms.com/algebra/fft.html`
  - Cross-verifies the FFT wildcard string matching polynomial $`\sum (S_{k+j} - P_j)^2 S_{k+j} P_j = 0`$ in $`O((n+m)\log(n+m))`$.
- **Heikki Hyyrö (2004), *Bit-Parallel LCS-length Computation Revisited* (AWOCA 2004):**
  - Primary academic source for the 4-operation bit-parallel LCS recurrence ($`O(NM/w)`$), improving upon Allison–Dix (1986, 6 ops) and Crochemore et al. (2001, 5 ops).
- **David Pisinger (1999), *Linear Time Algorithms for Knapsack Problems with Bounded Weights* (Journal of Algorithms):**
  - Primary academic source for **Balanced Dynamic Programming**, solving Subset Sum with weights $`w_i \le C`$ in $`O(n \cdot C)`$ time (independent of target $`T`$) by maintaining a balanced break-item state window of width $`2C`$. Closely related to the **Randomized Shuffling Subset Sum** trick: randomly permuting $`n`$ items keeps the optimal subset's prefix sum within $`O(\sqrt{n} \cdot C)`$ of the linear interpolation $`(i/n) T`$ with high probability (Hoeffding/Chernoff bound), reducing state width from $`T`$ to $`O(\sqrt{n} C)`$ (and $`O(n \sqrt{n} C / w)`$ with `bitset`).
