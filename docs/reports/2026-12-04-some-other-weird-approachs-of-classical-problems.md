# Non-Classical ("Weird") Approaches to Classical Competitive Programming Problems

- **Date:** 2026-12-04
- **Target Account:** `Raiden_Shougun` (Rating `1764`, Expert; Recommended Practice Band `1800–2000`; Preferred Language `C++23`)
- **Primary Research Notes:** [some-other-weird-approachs-of-classical-problems.md](../research/some-other-weird-approachs-of-classical-problems.md)

---

## 1. Executive Context & Personalization

### Why Non-Classical Paradigms Matter for `Raiden_Shougun`

Your Codeforces profile (`1764` Expert, climbing `+524` rating across your last five rounds, with solves already reaching `2400–3100` in math and constructive problems) exhibits a distinct structural asymmetry:

- **High mathematical & ad-hoc ceiling:** Your top solved tags are `greedy` (29), `math` (25), `constructive algorithms` (18), `data structures` (14), `brute force` (13), and `dp` (11).
- **Under-practiced algorithmic infrastructure:** Your weakest core tags are `segment trees` (0), `shortest paths` (1), `bitmasks` (2), `dsu` (2), `divide and conquer` (2), `implementation` (3), `strings` (3), and `graphs` (5).
- **Verdict profile:** `WRONG_ANSWER` accounts for `52` of `126` submissions (`41.3%`), far exceeding `TIME_LIMIT_EXCEEDED` (`4`) and `RUNTIME_ERROR` (`4`).

In the `1800–2400` band, many problems are disguised as heavyweight classical data-structure or graph tasks (Persistent Segment Trees, 2D Trees, Dynamic Connectivity, Edmonds' Blossom, Dynamic Suffix Automata, or $`O(n^2)`$ DP/graphs). Implementing those classical structures under contest pressure is both slow and a prime source of `WRONG_ANSWER` bugs.

**Non-classical ("weird") approaches** turn your mathematical strength directly into a weapon against your weak tags: they reframe a classical problem along an alternate axis (time, degree order, bitwise word-parallelism, convex duality, or linear algebra), replacing 120-line structures with 15–45 lines of clean `C++23` code.

### Classical vs. Non-Classical Paradigm Map

| Classical Problem | Standard Heavy Approach | Non-Classical ("Weird") Approach | Complexity Shift | Weak Tags Strengthened |
| --- | --- | --- | --- | --- |
| Dynamic $`k`$-th smallest / multi-threshold | 2D Tree / Persistent SegTree | **Parallel Binary Search (整体二分)** | $`O(N \log^2 N)`$ space $`\to O(N)`$ space | `divide and conquer` |
| 3D partial order / 1D-1D DP | Nested Fenwick / SegTree | **CDQ Divide & Conquer** | $`O(N \log^2 N)`$ space $`\to O(N)`$ space | `divide and conquer` |
| Dynamic graph connectivity / bipartiteness | Online LCT / Euler Tour Tree | **Segment Tree on Time + Rollback DSU** | Complex online $`\to O((Q + M \log T)\log N)`$ offline | `segment trees`, `dsu`, `graphs` |
| Sliding-window non-invertible aggregate (`gcd`, matrix, DP) | Segment Tree / Sparse Table | **Two-Stack Queue (SWAG)** | $`O(N \log N) \to O(N)`$ | `data structures`, `implementation` |
| Triangle ($`C_3`$) & 4-cycle ($`C_4`$) counting | $`O(n^3)`$ or $`O(nm)`$ | **Degree-Oriented DAG** | $`O(nm) \to O(m \sqrt{m})`$ | `graphs` |
| Implicit complete-graph MST (e.g., Xor-MST) | Kruskal $`O(n^2 \log n)`$ | **Borůvka + 0-1 Trie Recursion** | $`O(n^2 \log n) \to O(n \log n \log A)`$ | `dsu`, `bitmasks`, `graphs` |
| Range-edge shortest paths | $`O(n^2)`$ edge expansion | **Segment-Tree-Optimized Graph** | $`O(n^2) \to O((n + m \log n)\log n)`$ | `segment trees`, `shortest paths` |
| General graph maximum matching | Edmonds' Blossom | **Tutte Matrix + Schwartz–Zippel** | 120-line Blossom $`\to`$ 15-line $`O(n^3)`$ rank | `graphs`, `math` |
| Exact-$`k`$ selection / 2D $`L_1`$ DP | $`O(nk)`$ or $`O(n^2)`$ DP | **WQS Binary Search / Slope Trick** | $`O(nk) \to O(n \log V)`$ / $`O(n \log n)`$ | `dp`, `binary search` |
| Subset Sum / LCS / Dynamic Substring Match | $`O(NS)`$, $`O(NM)`$, Dynamic SAM | **Bitset Binary-Split / Hyyrö LCS / Shift-And** | Word-parallel $`1/w`$ ($`w = 64`$) | `bitmasks`, `strings`, `dp` |

---

## 2. Progressive Intuition (Hint-First Paradigm Shifts)

Before formal proofs, build the mental trigger for recognizing when a classical wall collapses under a weird reframing.

### Case Study 1: Dynamic Bipartiteness with Edge Deletions (`CF 813F` / `Luogu P5787`)

- **Problem:** Maintain an undirected graph under edge insertions and deletions; after each update, report whether the graph is bipartite.
- **Classical Wall:** DSU easily tracks bipartiteness under insertions (using a parity-weighted or 2-copy DSU), but DSU cannot delete an arbitrary edge.
- **Hint 1 (Change the Axis):** Instead of asking "which edges exist at time $`t`$?", ask "for which time interval $`[l_e, r_e]`$ does edge $`e`$ exist?"
- **Hint 2 (Decompose Time, Not Graph):** Every interval $`[l_e, r_e]`$ decomposes into at most $`2\lceil \log_2 T \rceil`$ nodes of a Segment Tree built over timestamps $`1 \dots T`$.
- **Paradigm Shift:** A DFS over the time Segment Tree only ever *adds* edges going down and *undoes the most recent edge* (LIFO stack order) going back up. Arbitrary deletions vanish and become simple stack rollbacks!

### Case Study 2: Longest Subarray with Range `gcd > 1` (`CF 1548B`)

- **Problem:** Given $`a_1, \dots, a_n`$, find the longest contiguous subarray where all elements share a common remainder modulo some $`m \ge 2`$ (equivalently, the longest subarray of $`d_i = |a_{i+1} - a_i|`$ with $`\gcd > 1`$).
- **Classical Wall:** Two pointers shrink from the left, but `gcd` has no inverse—you cannot "divide out" $`d_l`$ from $`\gcd(d_l, \dots, d_r)`$, so most contestants default to a Sparse Table or Segment Tree ($`O(n \log n)`$ time, plus $`\log A`$ for GCD).
- **Hint 1 (Split the Window):** If a window $`[l, r]`$ is split at an internal pivot $`p`$ into $`[l, p]`$ and $`[p+1, r]`$, then $`\gcd(d_l, \dots, d_r) = \gcd(\text{suffix\_gcd}(l..p),\ \text{prefix\_gcd}(p+1..r))`$.
- **Hint 2 (Amortized Pivot Rebuild):** Maintain $`[p+1, r]`$ in a back stack `S_in` and $`[l, p]`$ in a front stack `S_out`. Popping $`l`$ just pops `S_out`. Only when `S_out` becomes empty do you pour `S_in` into `S_out`, moving the pivot to $`r`$.
- **Paradigm Shift:** Every element moves from `S_in` to `S_out` at most once. You get a $`O(n)`$-merge sliding window for *any* associative semigroup (GCD, matrix multiplication, 0/1 knapsack DP vector, linear basis).

### Case Study 3: Complete-Graph Xor-MST (`CF 888G`)

- **Problem:** Given $`n \le 2 \cdot 10^5`$ integers $`a_i < 2^{30}`$, find the MST of the complete graph where edge $`(u, v)`$ has weight $`a_u \oplus a_v`$.
- **Classical Wall:** There are $`\binom{n}{2} \approx 2 \cdot 10^{10}`$ edges; Kruskal and Prim cannot even enumerate them.
- **Hint 1 (Switch MST Algorithms):** Borůvka's algorithm never sorts all edges—it only asks each component for its single cheapest outgoing edge, repeating for at most $`\lceil \log_2 n \rceil`$ rounds.
- **Hint 2 (Bitwise Cut Separation):** Insert all $`a_i`$ into a 0-1 Trie. At the highest bit $`b`$ where both the `0`-branch $`L`$ and `1`-branch $`R`$ are non-empty, *every* edge inside $`L`$ or inside $`R`$ has weight $`< 2^b`$, whereas *every* edge crossing between $`L`$ and $`R`$ has weight $`\ge 2^b`$.
- **Paradigm Shift:** By the MST Cut Property, the optimal MST must connect $`L`$ internally, connect $`R`$ internally, and add **exactly one** minimum-weight crossing edge between $`L`$ and $`R`$. Querying the smaller subtree into the larger subtree's Trie solves the entire MST in $`O(n \log n \log A)`$ without even running explicit DSU rounds!

### Case Study 4: Exact-$`k`$ Constraints & Word-Parallel DP

- **WQS Binary Search (Aliens Trick):** When a DP forces "choose *exactly* $`k`$ segments" ($`O(nk)`$), ask: *is the optimal cost $`g(k)`$ convex in $`k`$?* If so, drop the $`k`$-dimension and charge a tax $`\lambda`$ per segment. Binary searching $`\lambda`$ turns an $`O(nk)`$ DP into $`O(n \log V)`$.
- **Bit-Parallelism:** When a DP table has boolean entries or $`\{0, 1\}`$ adjacent differences (Subset Sum, LCS, Dynamic Substring Matching), pack 64 states into a single `uint64_t` and let CPU bitwise/arithmetic instructions (including binary carry/borrow propagation!) transition 64 states in one clock cycle.

---

## 3. Formal Theory & Proofs

### 3.1 Offline Dimension & Deletion Elimination

#### A. Parallel Binary Search (整体二分)

> **Primary Sources:** OI Wiki (`misc/parallel-binsearch/`); 许昊然 (2013), *《浅谈数据结构题的几个非经典解法》* (IOI 2013 Chinese National Team Paper Collection).

**Definition.** Given a sequence of modifications and $`Q`$ offline queries whose answers lie in a value domain $`[L, R]`$, Parallel Binary Search solves all queries simultaneously via a recursive procedure `solve(L, R, ops)` where `ops` contains the subset of operations and queries whose answers are known to lie in $`[L, R]`$.

**Theorem 3.1 (Five Necessary Conditions — 许昊然 2013 / OI Wiki).** Parallel Binary Search is valid if and only if:
1. Each query's decision predicate is monotonic over $`[L, R]`$.
2. Contributions of distinct modifications to a query's predicate are mutually independent.
3. Each modification's contribution is a fixed quantity independent of the current guess `mid`.
4. Contributions are commutative and associative (additive).
5. Queries may be answered offline.

**Complexity Proof & Critical Invariant.** Let `solve(L, R, ops)` process `mid = (L + R) / 2`. We scan `ops` in chronological order:
- Modifications with value $`\le \text{mid}`$ are applied to a 1D Fenwick Tree and placed into `left_ops`; others go into `right_ops`.
- Queries are evaluated against the Fenwick Tree; those satisfied go into `left_ops`, while unsatisfied ones subtract the left-side contribution from their target $`k`$ and go into `right_ops`.
- **Mandatory Undo Invariant:** Before recursing, undo *only* the modifications applied in this call (never `memset` the full Fenwick Tree of size $`N`$!).

Let $`S = |\text{ops}|`$ at a recursion node. The work done at that node is $`O(S \log N)`$. Since every operation/query is partitioned into strictly one of `left_ops` or `right_ops`, the sum of $`S`$ across all nodes at any recursion depth $`d`$ is at most $`N + Q`$. With recursion depth $`\lceil \log_2(V + 1) \rceil`$ (where $`V = R - L + 1`$), total time is:

```math
T(N, Q, V) = \sum_{d=0}^{\lceil \log_2 V \rceil} O\bigl((N + Q) \log N\bigr) = O\bigl((N + Q) \log V \log N\bigr)
```

and space is strictly $`O(N + Q)`$ (compared to $`O(N \log^2 N)`$ for 2D Fenwick-of-Segment-Trees).

#### B. CDQ Divide & Conquer (CDQ 分治)

> **Primary Sources:** OI Wiki (`misc/cdq-divide/`); 陈丹琦 (2008), *《从《Cash》谈一类分治算法的应用》*.

**Mechanism.** To compute contributions of pairs $`(i, j)`$ satisfying $`x_i \le x_j, y_i \le y_j, z_i \le z_j`$ (after sorting by $`x`$ and deduplicating identical points):
1. Divide $`[l, r]`$ at $`m = \lfloor (l + r) / 2 \rfloor`$.
2. For **DP transitions** ($`j`$ depends on already-finalized $`dp[i]`$), strictly enforce **in-order** traversal: solve $`[l, m]`$ $`\to`$ compute cross-contributions $`[l, m] \to [m+1, r]`$ $`\to`$ solve $`[m+1, r]`$. (For static 3D partial order counting, post-order merge-sort on $`y`$ avoids re-sorting.)
3. In the cross step, sort $`[l, m]`$ and $`[m+1, r]`$ by $`y`$, sweep two pointers, insert $`z_i`$ into a 1D Fenwick Tree, query prefix $`\le z_j`$, and roll back inserted entries.

**Complexity.** The recurrence is $`T(n) = 2T(n/2) + O(n \log n)`$, which solves by the Master Theorem to $`O(n \log^2 n)`$ time and $`O(n)`$ space.

#### C. Segment Tree Divide & Conquer on Time + Rollback DSU

> **Primary Sources:** OI Wiki (`ds/seg-offline/`); 黄佳旭 (2024), *《浅谈一类基于线段树分治的信息维护算法》* (IOI 2024 Chinese National Team Paper Collection); CP-Algorithms (`deleting_from_ds.html`).

**Lemma 3.2 (Interval Decomposition).** Any active lifespan interval $`[l_e, r_e] \subseteq [1, T]`$ is partitioned into at most $`2\lceil \log_2 T \rceil`$ canonical nodes of a binary Segment Tree over $`[1, T]`$.

**Lemma 3.3 (Rollback DSU Height Bound).** A Disjoint Set Union using **union-by-size** (attaching the smaller tree under the larger root) **without path compression** maintains tree height $`h \le \lfloor \log_2 N \rfloor`$.
- *Proof:* Every time a vertex's depth increases by $`1`$, the size of its component at least doubles. Since component size cannot exceed $`N`$, depth is bounded by $`\lfloor \log_2 N \rfloor`$. Each `unite(u, v)` mutates at most two array entries (parent and size) and pushes one record onto a history stack, so `find`, `unite`, and `rollback` each execute in $`O(\log N)`$ worst-case time (with `rollback` taking $`O(1)`$ per popped union).

**Theorem 3.4 (Offline Dynamic Connectivity / Bipartiteness).** Performing a single DFS over the time Segment Tree — applying a node's edge list on entry, answering queries at leaves, and rolling back the DSU stack on exit — processes $`M`$ edge lifespans and $`Q`$ queries in:

```math
O\bigl((Q + M \log T) \log N\bigr) \text{ time}, \qquad O(N + M \log T) \text{ space}.
```

*Bipartiteness Extension:* Represent each vertex $`u \in \{1, \dots, N\}`$ either by an extended 2-copy DSU ($`u`$ and $`u + N`$, uniting $`(u, v + N)`$ and $`(v, u + N)`$ for edge $`(u, v)`$, and detecting an odd cycle iff `find(u) == find(v)`) or by storing a 1-bit edge parity `dist[u]` relative to `par[u]`. The 2-copy encoding avoids parity XOR bugs at the cost of $`2N`$ nodes.

#### D. Two-Stack Queue (Sliding Window Aggregation / SWAG)

> **Primary Sources:** OI Wiki (`ds/queue/`); CP-Algorithms (`stack_queue_minimum.html`).

Let $`(S, \oplus)`$ be an associative semigroup (no inverse required, e.g., $`\gcd`$, matrix multiplication, min-plus convolution). Maintain two stacks:
- `S_in`: stores pushed elements $`(x, \text{agg}_{\text{in}})`$ where $`\text{agg}_{\text{in}} = x_1 \oplus x_2 \oplus \dots \oplus x_k`$ (left-to-right).
- `S_out`: stores popped-ready elements $`(y, \text{agg}_{\text{out}})`$ where $`\text{agg}_{\text{out}} = y_m \oplus y_{m-1} \oplus \dots \oplus y_1`$ (top-to-bottom matches chronological left-to-right order).

**Theorem 3.5 (Amortized $`O(1)`$ Semigroup Merges).** Define the potential function $`\Phi = |S_{\text{in}}|`$.
- `push_back(x)`: performs $`1`$ merge and increases $`\Phi`$ by $`1`$. Amortized cost: $`1 + 1 = 2 = O(1)`$.
- `pop_front()`:
  - If `S_out` is non-empty: $`0`$ merges, $`\Delta \Phi = 0`$. Amortized cost: $`O(1)`$.
  - If `S_out` is empty and $`|S_{\text{in}}| = k`$: transfers all $`k`$ elements to `S_out` using $`k - 1`$ merges, then pops the top. Actual cost is $`k`$ operations, while $`\Delta \Phi = -k`$. Amortized cost: $`k + (-k) = 0 = O(1)`$.
- `query()`: combines `S_out.top().agg ⊕ S_in.top().agg` in at most $`1`$ merge ($`O(1)`$).

Thus, $`N`$ sliding-window operations invoke at most $`3N`$ semigroup merges total!

---

### 3.2 Graph Theory: Degree Orientation, Borůvka, Segment-Tree Graphs, and Tutte Matrix

#### A. Degree-Oriented 3-Cycle ($`C_3`$) and 4-Cycle ($`C_4`$) Counting

> **Primary Source:** OI Wiki (`graph/rings-count/`).

Given a simple undirected graph $`G = (V, E)`$ with $`|V| = n, |E| = m`$, define a strict total order $`\prec`$ on vertices:

```math
u \prec v \iff \bigl(\deg(u) < \deg(v)\bigr) \lor \bigl(\deg(u) = \deg(v) \land u < v\bigr)
```

Orient every undirected edge $`\{u, v\} \in E`$ as a directed arc $`u \to v`$ whenever $`u \prec v`$, producing a directed graph $`D = (V, A)`$.

**Lemma 3.6 (DAG & Out-Degree Bound).** $`D`$ is acyclic, and every vertex $`u \in V`$ satisfies $`\deg^+(u) \le \sqrt{2m}`$.
- *Proof:* Acyclicity follows immediately because every directed edge strictly increases rank under $`\prec`$. For any $`u \in V`$, every out-neighbor $`v`$ of $`u`$ satisfies $`\deg(v) \ge \deg(u) \ge \deg^+(u)`$. Summing undirected degrees over all out-neighbors of $`u`$:

```math
\bigl(\deg^+(u)\bigr)^2 \le \sum_{u \to v} \deg(v) \le \sum_{w \in V} \deg(w) = 2m \implies \deg^+(u) \le \sqrt{2m}.
```

**Theorem 3.7 ($`O(m \sqrt{m})`$ Triangle & 4-Cycle Counting).**
- **3-Cycles ($`C_3`$):** Every unordered triangle $`\{u, v, w\}`$ with $`u \prec v \prec w`$ becomes the unique directed configuration $`u \to v, u \to w, v \to w`$. For each $`u`$, mark all out-neighbors $`v`$ of $`u`$, then iterate over $`u \to v`$ and $`v \to w`$ to count marked $`w`$. Total inner-loop iterations:

```math
\sum_{u \in V} \sum_{u \to v} \deg^+(v) = \sum_{(u, v) \in A} \deg^+(v) \le m \sqrt{2m} = O(m \sqrt{m}).
```

- **4-Cycles ($`C_4`$):** Every 4-cycle has a unique vertex $`u`$ of maximum rank under $`\prec`$, opposite a vertex $`w \prec u`$, connected via two distinct paths $`u - v_1 - w`$ and $`u - v_2 - w`$ with $`v_1, v_2 \prec u`$. Iterating over $`u \in V`$, undirected neighbors $`v`$ with $`v \prec u`$, and oriented out-neighbors $`v \to w`$ with $`w \prec u`$ visits each $`(u, v, w)`$ triple in $`\sum_{u} \sum_{v: \{u,v\}\in E} \deg^+(v) \le 2m \sqrt{2m} = O(m \sqrt{m})`$. Maintaining a count `cnt[w]` per $`u`$ adds $`\binom{\text{cnt}[w]}{2}`$ to the total $`C_4`$ count (each 4-cycle is counted exactly once at its unique maximum-rank vertex $`u`$, provided we carefully handle the two cases of orientation between $`v`$ and $`w`$, specifically enumerating $`u - v \to w`$ with $`w \prec u`$ where $`u`$ is the maximum-rank vertex of the cycle!).

#### B. Borůvka's Algorithm & 0-1 Trie Xor-MST

> **Primary Source:** OI Wiki (`graph/mst/`).

**Theorem 3.8 (Borůvka Round Bound & Acyclicity).** Suppose edge weights are made strictly distinct by breaking ties using the deterministic tuple $`(w(u, v), \min(u, v), \max(u, v))`$. In each round, every connected component selects its minimum-weight outgoing edge.
1. **Acyclicity:** By the MST Cut Property, every selected edge belongs to the unique MST; hence the union of selected edges contains no cycles.
2. **Round Bound:** Each connected component merges with at least one other component per round (each tree of $`c \ge 2`$ merged components reduces the component count by $`c - 1 \ge c / 2`$). Therefore, the number of components at least halves per round, terminating in at most $`\lceil \log_2 n \rceil`$ rounds.

**Corollary 3.9 (0-1 Trie Top-Down Recursion for Xor-MST).** In a complete graph with $`w(u, v) = a_u \oplus a_v`$, consider any node at bit level $`b`$ of the 0-1 Trie whose `0`-subtree $`L`$ and `1`-subtree $`R`$ are both non-empty. Every intra-subtree edge has weight $`< 2^b`$, while every crossing edge between $`L`$ and $`R`$ has weight $`\ge 2^b`$. Thus, all vertices within $`L`$ (and within $`R`$) merge completely before any crossing edge is considered; the MST contains **exactly one** crossing edge between $`L`$ and $`R`$, namely $`\min_{x \in L, y \in R} (x \oplus y)`$. Querying each element of the smaller subtree into the larger subtree's Trie takes $`O(\min(|L|, |R|) \cdot b)`$. By small-to-large accounting, each element is queried at most $`\log_2 n`$ times, yielding $`O(n \log n \log A)`$ total time.

#### C. Segment-Tree-Optimized Graph Construction (线段树优化建图)

> **Primary Source:** OI Wiki (`ds/seg/`).

To support directed edges $`u \to [l, r]`$ (weight $`w`$), $`[l, r] \to u`$ (weight $`w`$), and $`[l_1, r_1] \to [l_2, r_2]`$ (weight $`w`$) on $`n`$ vertices:
- Build two Segment Trees sharing the $`n`$ original vertices as leaves:
  - **Out-tree (downward):** add $`0`$-weight edges `parent -> left_child` and `parent -> right_child`.
  - **In-tree (upward):** add $`0`$-weight edges `left_child -> parent` and `right_child -> parent`.
- A point-to-range edge $`u \to [l, r]`$ adds $`O(\log n)`$ edges of weight $`w`$ from $`u`$ to the canonical out-tree nodes covering $`[l, r]`$.
- A range-to-range edge $`[l_1, r_1] \to [l_2, r_2]`$ creates **one** virtual auxiliary vertex $`v_{\text{aux}}`$, links the $`O(\log n)`$ canonical in-tree nodes of $`[l_1, r_1]`$ to $`v_{\text{aux}}`$ with weight $`w`$, and links $`v_{\text{aux}}`$ to the $`O(\log n)`$ canonical out-tree nodes of $`[l_2, r_2]`$ with weight $`0`$.

**Complexity:** $`m`$ range-edge operations generate $`O(n + m)`$ vertices and $`O(n + m \log n)`$ edges, reducing Dijkstra from $`O(n^2)`$ to $`O((n + m \log n) \log n)`$.

#### D. General Graph Maximum Matching via Tutte Matrix

> **Primary Sources:** OI Wiki (`graph/graph-matching/general-match/`); 陈胤伯 (2015), *《浅谈图的匹配算法及其应用》*; 杨家齐 (2017), *《基于线性代数的一般图匹配》*.

**Definition.** For an undirected graph $`G = (V, E)`$ on $`n`$ vertices, the **Tutte Matrix** $`T(G)`$ is the $`n \times n`$ skew-symmetric matrix over indeterminates $`\{x_{i, j}\}_{i < j}`$:

```math
T_{i, j} = \begin{cases} x_{i, j} & \text{if } (i, j) \in E \text{ and } i < j \\ -x_{j, i} & \text{if } (i, j) \in E \text{ and } i > j \\ 0 & \text{otherwise} \end{cases}
```

**Theorem 3.10 (Tutte 1947; Lovász 1979).** The maximum matching size $`\nu(G)`$ of a general (possibly non-bipartite) graph $`G`$ satisfies:

```math
\nu(G) = \frac{1}{2} \operatorname{rank}\bigl(T(G)\bigr)
```

where the rank is taken over the rational function field $`\mathbb{Q}(\{x_{i, j}\})`$.

**Theorem 3.11 (Schwartz–Zippel Randomized Evaluation).** Let $`p`$ be a large prime (e.g., $`p = 998244353`$) and assign each $`x_{i, j}`$ independently and uniformly at random from $`\mathbb{F}_p`$. Let $`M`$ be a $`2\nu(G) \times 2\nu(G)`$ non-singular principal submatrix of $`T(G)`$; its determinant $`\det(M)`$ is a non-zero multivariate polynomial of total degree $`2\nu(G) \le n`$. By the Schwartz–Zippel Lemma:

```math
\Pr\bigl[\operatorname{rank}(T_{\mathbb{F}_p}(G)) < 2\nu(G)\bigr] \le \Pr\bigl[\det(M_{\mathbb{F}_p}) = 0\bigr] \le \frac{2\nu(G)}{p} \le \frac{n}{p}.
```

For $`n \le 500`$ and $`p \approx 10^9`$, the failure probability is $`< 5 \cdot 10^{-7}`$ (and $`< 10^{-13}`$ with two independent runs). Thus, computing the exact maximum matching size of any general graph reduces to 15 lines of $`O(n^3)`$ modular Gaussian elimination! As shown in 杨家齐 (2017), maintaining $`T^{-1}`$ via rank-1 Sherman–Morrison / block updates also reconstructs an explicit maximum matching in $`O(n^3)`$ without implementing Edmonds' Blossom algorithm.

---

### 3.3 Convexity & Duality in Dynamic Programming

#### A. WQS Binary Search (Aliens Trick / 带权二分)

> **Primary Sources:** OI Wiki (`dp/opt/wqs/`); 王钦石 (2012), *《浅析一类二分方法》* (IOI 2012 Chinese National Team Homework).

**Theorem 3.12 (Lagrangian Convex Duality).** Let $`g(x)`$ be the minimum cost of a solution using exactly $`x`$ items, and suppose $`g(x)`$ is discrete-convex:

```math
g(x + 1) - g(x) \ge g(x) - g(x - 1) \quad \forall x.
```

Define the penalized unconstrained problem with slope (per-item reward/penalty) $`\lambda`$:

```math
h(\lambda) = \min_{x} \bigl(g(x) - \lambda x\bigr).
```

Geometrically, $`h(\lambda)`$ is the $`y`$-intercept of the supporting line of slope $`\lambda`$ tangent to the lower convex hull of points $`(x, g(x))`$. Because $`g`$ is convex, the set of optimal tangency counts $`X^*(\lambda) = \arg\min_x (g(x) - \lambda x)`$ is a contiguous integer interval $`[x_{\min}(\lambda), x_{\max}(\lambda)]`$ that shifts monotonically rightward as $`\lambda`$ increases.

**Exact Recovery on Collinear Segments (王钦石 2012).** Even if $`(k, g(k))`$ lies strictly inside a collinear segment where $`x_{\min}(\lambda^*) < k < x_{\max}(\lambda^*)`$, every point on that segment lies on the **exact same tangent line** $`y = \lambda^* x + h(\lambda^*)`$. Therefore:
1. Break ties in the unconstrained DP consistently (e.g., always prefer **minimum** $`x`$ on equal penalized cost, returning $`x_{\min}(\lambda)`$).
2. Binary search for the largest $`\lambda^*`$ such that $`x_{\min}(\lambda^*) \le k`$.
3. Recover the exact answer using the target $`k`$ (never $`x_{\min}(\lambda^*)`$!):

```math
g(k) = h(\lambda^*) + \lambda^* \cdot k.
```

*(For integer-valued $`g(x)`$, integer slopes $`\lambda \in \mathbb{Z}`$ suffice because every convex hull edge between integer points $`(x_1, g(x_1))`$ and $`(x_2, g(x_2))`$ has a rational slope, and by discrete convexity every point $`k`$ is supported by an integer slope $`\lambda \in [g(k) - g(k-1),\ g(k+1) - g(k)]`$.)*

#### B. Slope Trick (维护分段线性凸函数)

> **Primary Source:** OI Wiki (`dp/opt/slope-trick/`).

Consider the classical DP for making an array non-decreasing with minimum $`L_1`$ cost:

```math
f_i(x) = \min_{y \le x} f_{i-1}(y) + |x - a_i|.
```

**Invariant.** Every $`f_i(x)`$ is a continuous, piecewise-linear convex function with integer slopes. Taking the prefix minimum $`\tilde{f}_{i-1}(x) = \min_{y \le x} f_{i-1}(y)`$ clamps all positive slopes to $`0`$, so $`\tilde{f}_{i-1}(x)`$ has non-positive slopes everywhere, reaching slope $`0`$ at its rightmost minimizer $`x^*`$.

Represent $`\tilde{f}_i(x)`$ by `(min_val, L)` where `L` is a max-heap storing the multiset of breakpoints where the slope increases by $`+1`$ (so $`x^* = \max(L)`$). Adding $`|x - a_i|`$ decreases the slope by $`1`$ for $`x < a_i`$ and increases it by $`1`$ for $`x > a_i`$:
- If $`a_i \ge \max(L)`$: pushing $`a_i`$ into `L` leaves `min_val` unchanged and shifts the minimizer to $`a_i`$.
- If $`a_i < \max(L)`$: pushing $`a_i`$ **twice** into `L` creates a positive slope $`+1`$ to the right of $`t = \max(L)`$. Taking the prefix minimum immediately discards the rightmost breakpoint $`t = \max(L)`$ from `L` and increases `min_val` by $`t - a_i`$.

Total complexity: $`O(N \log N)`$ time and $`O(N)`$ space.

#### C. Theoretical Extension: Young Tableaux & Greene's Theorem for $`k`$-LIS

> **Primary Source:** 袁方舟 (2019), *《浅谈杨氏矩阵在信息学竞赛中的应用》* (IOI 2019 Chinese National Team Candidate Paper Collection).

Via the **Robinson–Schensted–Knuth (RSK)** correspondence, inserting a permutation $`\pi`$ into a Young tableau $`P`$ yields row lengths $`\lambda_1 \ge \lambda_2 \ge \dots`$. By **Greene's Theorem**, $`\sum_{i=1}^k \lambda_i`$ equals the maximum size of a union of $`k`$ increasing subsequences ($`k`$-LIS), and $`\sum_{i=1}^k \lambda_i'`$ (column lengths) equals the maximum size of a union of $`k`$ decreasing subsequences. Because every cell $`(r, c)`$ of an $`n`$-cell Young tableau satisfies $`\min(r, c) \le \sqrt{n}`$, maintaining only the first $`\lceil \sqrt{n} \rceil`$ rows of $`P`$ (using increasing RSK) and the first $`\lceil \sqrt{n} \rceil`$ rows of $`P^T`$ (using decreasing RSK) computes the *entire* tableau shape—and thus $`k`$-LIS for all $`k \in [1, n]`$ simultaneously—in $`O(n \sqrt{n} \log n)`$ time!

---

### 3.4 Bit-Parallelism & Polynomial String Matching

#### A. Binary-Split Bitset Subset Sum with $`\sum a_i = S`$

> **Primary Source:** OI Wiki (`dp/knapsack/`, `lang/bitset/`).

**Theorem 3.13 ($`O(S \sqrt{S} / w)`$ Subset Sum).** Given positive integers $`a_1, \dots, a_n`$ with $`\sum_{i=1}^n a_i = S`$, group equal values so value $`v`$ appears $`c_v`$ times, and apply binary splitting to each $`c_v`$ into $`\lfloor \log_2 c_v \rfloor + 1`$ items. Then the total number of split items $`K`$ satisfies $`K = O(\sqrt{S})`$ (tighter than the naive $`O(\sqrt{S} \log S)`$ bound!).

*Proof:* Split the distinct values $`v`$ into two classes:
- **Large values ($`v > \sqrt{S}`$):** Since $`\sum_{v > \sqrt{S}} v \cdot c_v \le S`$, the total *unsplit* count of items with $`v > \sqrt{S}`$ is already at most $`S / \sqrt{S} = \sqrt{S}`$.
- **Small values ($`v \le \sqrt{S}`$):** Each value $`v`$ contributes at most $`1 + \log_2 c_v`$ split items. By concavity of $`\log_2`$ (Jensen's inequality) over the $`m \le \sqrt{S}`$ values $`1 \dots \lfloor \sqrt{S} \rfloor`$:

```math
\sum_{v=1}^{\lfloor \sqrt{S} \rfloor} (1 + \log_2 c_v) \le \sqrt{S} + \sum_{v=1}^{\lfloor \sqrt{S} \rfloor} \log_2\!\left(\frac{S}{v}\right)
```

Wait—even tighter: using $`\sum_{v=1}^{\sqrt{S}} v c_v \le S`$, by AM-GM on $`v c_v`$, we have $`\prod_{v=1}^m c_v \le \frac{1}{m!} (S / m)^m`$, and by Stirling's approximation $`m! \ge (m/e)^m`$, so $`\sum_{v=1}^m \log_2 c_v \le m \log_2\bigl(\frac{e S}{m^2}\bigr)`$. For $`m \le \sqrt{S}`$, the function $`f(m) = m \log_2(e S / m^2)`$ is maximized at $`m = \sqrt{S / e}`$, giving:

```math
K \le \sqrt{S} + \sqrt{S} + O(\sqrt{S}) = O(\sqrt{S}).
```

Running `dp |= (dp << weight)` on a `std::bitset<S + 1>` for each of the $`O(\sqrt{S})`$ items therefore takes strictly $`O(S \sqrt{S} / w)`$ time ($`w = 64`$).

#### B. Bit-Parallel LCS (Hyyrö 2004)

> **Primary Sources:** Heikki Hyyrö (2004), *Bit-Parallel LCS-length Computation Revisited* (AWOCA 2004); OI Wiki (`lang/bitset/`).

Let $`L[i][j] = \text{LCS}(A[1..i], B[1..j])`$. Define the horizontal difference bit $`S_i[j] = L[i][j] - L[i][j-1] \in \{0, 1\}`$ (so $`L[i][m] = \operatorname{popcount}(S_i)`$), and its complement $`V_i = \neg S_i`$. Precompute for each alphabet character $`c`$ the bitmask $`P[c]`$ where bit $`j`$ is `1` iff $`B[j] = c`$.

When processing $`A[i]`$, let $`U = S_{i-1} \mid P[A[i]]`$. A position $`j`$ has $`S_i[j] = 1`$ iff it is the *first* `1`-bit of $`U`$ strictly after each `1`-bit of $`S_{i-1}`$ (or the first `1`-bit of $`U`$ overall). Binary subtraction performs this exact "find next `1`-bit and propagate borrow across `0`s" in hardware:

```math
S_i = U \mathbin{\&} \neg\bigl(U - ((S_{i-1} \ll 1) \mid 1)\bigr).
```

Equivalently, Hyyrö (2004) showed that working with the complemented vector $`V_i = \neg S_i`$ (initialized to all `1`s) reduces the recurrence to **4 bitwise/arithmetic operations per 64-bit word**:

```math
X = V_{i-1} \mathbin{\&} P[A[i]], \qquad V_i = (V_{i-1} + X) \mid (V_{i-1} - X).
```

*(Note: Because $`X \subseteq V_{i-1}`$, the subtraction $`V_{i-1} - X`$ never borrows across words, leaving only the addition carry in $`V_{i-1} + X`$ to propagate across 64-bit words!)* At the end, $`\text{LCS}(A, B) = m - \operatorname{popcount}(V_n)`$, running in $`O(nm / w)`$ time.

#### C. Wildcard String Matching via FFT

> **Primary Sources:** OI Wiki (`math/poly/fft/`); CP-Algorithms (`algebra/fft.html`).

Classical KMP fails when pattern $`P`$ or text $`S`$ contains wildcards (`*` / `?`) because character matching is no longer transitive. Map `'a'..'z'` to $`1 \dots 26`$ and wildcards to $`0`$. Define the non-negative mismatch function at alignment $`k`$:

```math
C(k) = \sum_{j=0}^{m-1} (S_{k+j} - P_j)^2 \, S_{k+j} P_j.
```

Every summand is $`\ge 0`$, and equals $`0`$ iff $`S_{k+j} = 0`$, $`P_j = 0`$, or $`S_{k+j} = P_j`$. Thus $`C(k) = 0`$ iff $`P`$ matches $`S[k \dots k+m-1]`$. Reversing $`P`$ into $`P'_t = P_{m-1-t}`$ expands $`C(k)`$ into three convolutions:

```math
C(k) = \bigl(S^3 * P' - 2 S^2 * P'^2 + S * P'^3\bigr)[k + m - 1]
```

which evaluates in $`O((n + m) \log(n + m))`$ via 3 FFT/NTTs.

---

## 4. Variants, Extensions & Constant-Factor Optimizations

1. **Randomized Shuffling Subset Sum & Pisinger's Balanced DP (1999):**
   - For Subset Sum with weights $`w_i \le C`$ and large target $`T`$, Pisinger (1999) proved an $`O(n C)`$ deterministic **Balanced DP** by starting from the greedy break item and maintaining a state window of width $`2C`$.
   - A 10-line randomized alternative: `std::shuffle` the $`n`$ items uniformly at random. By Hoeffding's inequality (sampling without replacement), the prefix sum of any optimal subset of sum $`T`$ stays within $`O(\sqrt{n} \cdot C)`$ of the linear interpolation $`\frac{i}{n} T`$ with high probability. Restricting the DP window to $`[\frac{i}{n}T - \Delta, \frac{i}{n}T + \Delta]`$ with $`\Delta \approx 2 C \sqrt{n}`$ solves Subset Sum in $`O(n \sqrt{n} C / w)`$ with a bitset!

2. **Binary Grouping (二进制分组 — 许昊然 2013) & Queue-like Undo (黄佳旭 2024):**
   - *Binary Grouping:* Converts any static decomposable query structure (e.g., Aho-Corasick Automaton, Convex Hull) into an **online insertion-only** dynamic structure by maintaining $`O(\log N)`$ blocks of power-of-two sizes $`2^{k_1}, 2^{k_2}, \dots`$, merging equal-sized blocks like binary carry addition ($`O(\log N)`$ amortized insertion overhead, $`O(\log N)`$ query factor).
   - *Queue-like Undo (黄佳旭 2024):* Upgrades any LIFO rollback structure (like Rollback DSU) to support **online FIFO deletions** (deleting the oldest element) in $`O(\log N)`$ amortized overhead without needing offline Segment Tree Divide & Conquer, by assigning `A`/`B` labels to stack elements and rebuilding only when the oldest `B`-block is exhausted.

3. **Generating Functions (`ln` + `exp`) for Unbounded Knapsack (`Luogu P4389`):**
   - Counting ways to form every sum $`s \in [1, m]`$ from $`n`$ item types with weights $`v_i`$ has OGF $`F(x) = \prod_{i=1}^n (1 - x^{v_i})^{-1}`$. Taking the formal logarithm turns the product into a harmonic sum:

```math
\ln F(x) = \sum_{v=1}^m c_v \sum_{k=1}^{\lfloor m/v \rfloor} \frac{x^{kv}}{k} \pmod{x^{m+1}}
```

   - Computing $`\ln F(x)`$ takes $`O(m \log m)`$ harmonic time, and a single polynomial $`\exp`$ (via Newton's method + NTT) recovers all $`m`$ knapsack counts in $`O(m \log m)`$ total!

4. **`C++23` Constant-Factor & Cache Guardrails:**
   - **Template-Doubling Dynamic Bitset:** Instead of always allocating `std::bitset<1000001>` when $`S`$ may be small, dispatch via a recursive template (`if constexpr (B < MAX_B) if (S < B) solve<B>(); else dispatch<B * 2>();`), cutting bitset runtime proportionally to $`S`$ instead of $`S_{\max}`$.
   - **Flat CSR Adjacency for Degree-Oriented $`C_3 / C_4`$:** Replacing `vector<vector<int>>` with a flat array + offset vector improves L1/L2 cache locality by 2–3x on $`m = 2 \cdot 10^5`$ graphs.
   - **Manual `uint64_t` Words for Hyyrö LCS:** `std::bitset` does not support `+` or `-` arithmetic; use `std::vector<uint64_t>` with explicit `carry` propagation and `<bit>`'s `std::popcount`.

---

## 5. Idiomatic Reference Implementations (`C++23`) & Pitfall Guardrails

The following four self-contained `C++23` templates cover your highest-priority weak tags (`segment trees`, `dsu`, `bitmasks`, `graphs`, `dp`) and are compiled cleanly with `-std=c++23`.

### 5.1 Two-Stack Queue (SWAG) — $`O(N)`$ Sliding Window Semigroup (`CF 1548B` Pattern)

```cpp
#include <algorithm>
#include <cstdint>
#include <numeric>
#include <utility>
#include <vector>

template <typename T, typename Op>
struct TwoStackQueue {
    struct Node {
        T val;
        T agg;
    };

    std::vector<Node> in_st, out_st;
    Op op;
    T id;

    explicit TwoStackQueue(Op op_fn, T identity) : op(std::move(op_fn)), id(identity) {}

    void push_back(T x) {
        T new_agg = in_st.empty() ? x : op(in_st.back().agg, x);
        in_st.push_back({x, new_agg});
    }

    void pop_front() {
        if (out_st.empty()) {
            while (!in_st.empty()) {
                T x = in_st.back().val;
                in_st.pop_back();
                T new_agg = out_st.empty() ? x : op(x, out_st.back().agg);
                out_st.push_back({x, new_agg});
            }
        }
        if (!out_st.empty()) out_st.pop_back();
    }

    [[nodiscard]] T query() const {
        if (in_st.empty() && out_st.empty()) return id;
        if (in_st.empty()) return out_st.back().agg;
        if (out_st.empty()) return in_st.back().agg;
        return op(out_st.back().agg, in_st.back().agg);
    }

    [[nodiscard]] bool empty() const { return in_st.empty() && out_st.empty(); }
};

// Example: Longest subarray of a[0..n-1] whose pairwise differences have GCD > 1 (CF 1548B)
inline int longest_gcd_friends(const std::vector<int64_t>& a) {
    int n = static_cast<int>(a.size());
    if (n <= 1) return n;
    auto gcd_op = [](int64_t x, int64_t y) { return std::gcd(x, y); };
    TwoStackQueue<int64_t, decltype(gcd_op)> q(gcd_op, 0LL);

    int best = 1;
    int l = 0;
    for (int r = 0; r < n - 1; ++r) {
        int64_t diff = std::abs(a[r + 1] - a[r]);
        q.push_back(diff);
        while (l <= r && q.query() == 1) {
            q.pop_front();
            ++l;
        }
        best = std::max(best, (r - l + 1) + 1);
    }
    return best;
}
```

### 5.2 Segment Tree Divide & Conquer on Time + Rollback Bipartite DSU (`CF 813F` / `Luogu P5787`)

```cpp
#include <utility>
#include <vector>

struct RollbackBipartiteDSU {
    std::vector<int> par; // negative = -size of component
    std::vector<std::pair<int, int>> history;
    int n;

    explicit RollbackBipartiteDSU(int n_nodes) : par(2 * n_nodes, -1), n(n_nodes) {}

    [[nodiscard]] int find(int x) const {
        // CRITICAL: NO path compression in Rollback DSU!
        while (par[x] >= 0) x = par[x];
        return x;
    }

    void unite_raw(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return;
        if (par[a] > par[b]) std::swap(a, b); // ensure a has larger size (more negative)
        history.emplace_back(b, par[b]);
        par[a] += par[b];
        par[b] = a;
    }

    // Adds undirected edge (u, v) (0-indexed); returns false if an odd cycle is formed.
    bool add_edge(int u, int v) {
        if (find(u) == find(v)) return false;
        unite_raw(u, v + n);
        unite_raw(v, u + n);
        return true;
    }

    [[nodiscard]] int snapshot() const { return static_cast<int>(history.size()); }

    void rollback(int snap) {
        while (static_cast<int>(history.size()) > snap) {
            auto [b, old_sz] = history.back();
            history.pop_back();
            int a = par[b];
            par[a] -= old_sz;
            par[b] = old_sz;
        }
    }
};

struct TimeSegTree {
    int T;
    std::vector<std::vector<std::pair<int, int>>> tree;
    RollbackBipartiteDSU dsu;
    std::vector<bool> ans;

    TimeSegTree(int n_nodes, int time_slots)
        : T(time_slots), tree(4 * time_slots + 4), dsu(n_nodes), ans(time_slots + 1, false) {}

    void add_interval(int node, int l, int r, int ql, int qr, int u, int v) {
        if (ql > r || qr < l) return;
        if (ql <= l && r <= qr) {
            tree[node].emplace_back(u, v);
            return;
        }
        int mid = l + (r - l) / 2;
        add_interval(node * 2, l, mid, ql, qr, u, v);
        add_interval(node * 2 + 1, mid + 1, r, ql, qr, u, v);
    }

    void dfs(int node, int l, int r) {
        int snap = dsu.snapshot();
        bool ok = true;
        for (auto [u, v] : tree[node]) {
            if (!dsu.add_edge(u, v)) {
                ok = false;
                break;
            }
        }
        if (ok) {
            if (l == r) {
                ans[l] = true;
            } else {
                int mid = l + (r - l) / 2;
                dfs(node * 2, l, mid);
                dfs(node * 2 + 1, mid + 1, r);
            }
        }
        dsu.rollback(snap);
    }
};
```

### 5.3 Degree-Oriented 3-Cycle ($`C_3`$) Counter — $`O(m \sqrt{m})`$ (`Luogu P1989`)

```cpp
#include <cstdint>
#include <utility>
#include <vector>

inline int64_t count_triangles(int n, const std::vector<std::pair<int, int>>& edges) {
    std::vector<int> deg(n, 0);
    for (auto [u, v] : edges) {
        ++deg[u];
        ++deg[v];
    }

    // Orient from lower (deg, id) to higher (deg, id)
    std::vector<std::vector<int>> dag(n);
    for (auto [u, v] : edges) {
        if (deg[u] < deg[v] || (deg[u] == deg[v] && u < v)) {
            dag[u].push_back(v);
        } else {
            dag[v].push_back(u);
        }
    }

    std::vector<int> vis(n, -1);
    int64_t triangles = 0;
    for (int u = 0; u < n; ++u) {
        for (int v : dag[u]) vis[v] = u;
        for (int v : dag[u]) {
            for (int w : dag[v]) {
                if (vis[w] == u) ++triangles;
            }
        }
    }
    return triangles;
}
```

### 5.4 Hyyrö Bit-Parallel LCS ($`O(nm/w)`$) & Slope Trick ($`O(n \log n)`$)

```cpp
#include <bit>
#include <cstdint>
#include <queue>
#include <string_view>
#include <vector>

// Hyyro (2004) 4-op Bit-Parallel LCS for ASCII lowercase strings
inline int bit_parallel_lcs(std::string_view a, std::string_view b) {
    const int m = static_cast<int>(b.size());
    if (a.empty() || m == 0) return 0;

    const int W = (m + 63) / 64;
    const uint64_t last_mask = (m % 64 == 0) ? ~0ULL : ((1ULL << (m % 64)) - 1ULL);

    std::vector<std::vector<uint64_t>> P(26, std::vector<uint64_t>(W, 0));
    for (int j = 0; j < m; ++j) {
        P[b[j] - 'a'][j / 64] |= (1ULL << (j % 64));
    }

    // V = ~S, initialized to all 1s (masked to m valid bits)
    std::vector<uint64_t> V(W, ~0ULL);
    V.back() &= last_mask;

    for (char ch : a) {
        const auto& mask = P[ch - 'a'];
        uint64_t carry = 0;
        for (int w = 0; w < W; ++w) {
            uint64_t v = V[w];
            uint64_t x = v & mask[w];
            uint64_t sum = v + x;
            uint64_t c1 = (sum < v) ? 1ULL : 0ULL;
            uint64_t sum2 = sum + carry;
            uint64_t c2 = (sum2 < sum) ? 1ULL : 0ULL;
            carry = c1 | c2;
            // Since x is a subset of v, (v - x) never borrows!
            V[w] = sum2 | (v - x);
        }
        V.back() &= last_mask;
    }

    int ones_in_V = 0;
    for (uint64_t word : V) ones_in_V += std::popcount(word);
    return m - ones_in_V;
}

// Slope Trick: minimum L1 cost to make array strictly increasing (CF 713C)
// Shift b[i] = a[i] - i to reduce strictly increasing -> non-decreasing!
inline int64_t min_cost_strictly_increasing(const std::vector<int64_t>& a) {
    std::priority_queue<int64_t> L;
    int64_t min_cost = 0;
    for (int i = 0; i < static_cast<int>(a.size()); ++i) {
        int64_t x = a[i] - i;
        L.push(x);
        if (L.top() > x) {
            min_cost += L.top() - x;
            L.pop();
            L.push(x);
        }
    }
    return min_cost;
}
```

### Targeted Pitfall Guardrail Checklist (Calibrated to `52 WRONG_ANSWER` Verdicts)

1. **WQS Collinearity Recovery:** Always compute `ans = best_penalized_cost + lambda * k` using the **target** `k`, never the DP's returned `count(lambda)`. Break equal-cost ties consistently (preferring either strictly minimum or strictly maximum item count).
2. **Scoped Rollback Discipline (Parallel Binary Search & CDQ):** Never call `std::fill` or `memset` on the entire Fenwick Tree inside recursion—undo only the operations applied at the current node, or $`O(N \log^2 N)`$ degrades to $`O(N^2)`$ TLE.
3. **Rollback DSU Path Compression Trap:** Adding `par[x] = find(par[x])` inside a Rollback DSU silently corrupts undo history and produces intermittent `WRONG_ANSWER` / `RUNTIME_ERROR`. Always mark `find()` `const` so the compiler forbids mutating `par`.
4. **Borůvka Tie-Breaking:** If two edges share the same weight, components can form a directed cycle of equal-weight edges. Always compare `(weight, min(u, v), max(u, v))` so every edge has a globally unique rank.
5. **Bit-Parallel Unused High Bits:** In both Hyyrö LCS and Bitset Shift-And, always mask the top word with `last_mask` after shifts/additions; stray `1`-bits above bit $`m - 1`$ corrupt `std::popcount`.
6. **64-bit Overflow:** Triangle/4-cycle counts (`int64_t`), Xor-MST weights, and WQS slopes (`int64_t` / `__int128` for $`\lambda \cdot k`$) easily overflow 32-bit `int`.
7. **Deterministic Stress-Testing:** Every weird algorithm has a trivial $`O(n^2)`$ or $`O(n^3)`$ brute-force twin. Before submitting, fuzz your weird solution against the brute force on 1,000 small random cases ($`n \le 10`$) to eliminate off-by-one and tie-breaking `WRONG_ANSWER`s.

---

## 6. Curated Topic Problemset (Personalized Practice Ladder)

> **Profile Verification:** Every Codeforces problem ID below has been programmatically verified to have **zero overlap** with `solved_problem_ids` in `data/cf_profile.json`.

### Tier 1: Foundational / Warm-up (Lock In Core Mechanics)

| Platform & ID | Problem & URL | Rating / Difficulty | Variant / Sub-Technique Tested | 1-Line Non-Spoiler Starting Hint |
| --- | --- | --- | --- | --- |
| **Luogu P1989** | [【模板】无向图三元环计数](https://www.luogu.com.cn/problem/P1989) | 普及+/提高 (~1600 CF eq.) | Degree-Oriented DAG ($`C_3`$ in $`O(m\sqrt{m})`$) | Direct every edge from lower degree to higher degree and prove the max out-degree is $`\le \sqrt{2m}`$. |
| **CF 1695C** | [Zero Path](https://codeforces.com/problemset/problem/1695/C) | 1700 | Continuity + Parity replacing Bitset DP | Instead of tracking the full set of reachable sums, check if adjacent path sums can skip a value of the same parity. |
| **CF 1548B** | [Integers Have Friends](https://codeforces.com/problemset/problem/1548/B) | 1800 | Two-Stack Queue (SWAG) for $`O(n)`$ sliding-window GCD | Rewrite the congruence condition on the adjacent difference array and maintain a non-invertible two-pointer window with two stacks. |

### Tier 2: Core Target Band (`1800–2300`, Closing Weak-Tag Gaps)

| Platform & ID | Problem & URL | Rating / Difficulty | Variant / Sub-Technique Tested | 1-Line Non-Spoiler Starting Hint |
| --- | --- | --- | --- | --- |
| **CF 1830B** | [The BOSS Can Count Pairs](https://codeforces.com/problemset/problem/1830/B) | 2000 | Sqrt-Thresholding on $`\min(a_i, a_j)`$ | Since $`b_i + b_j \le 2n`$, bound the smaller of $`a_i, a_j`$ and group pairs by that small value. |
| **Luogu P5787** | [【模板】线段树分治 / 二分图](https://www.luogu.com.cn/problem/P5787) | 提高+/省选- (~2100 CF eq.) | Segment Tree on Time + Rollback Bipartite DSU | Map each edge's active interval $`[l, r]`$ onto $`O(\log k)`$ time-tree nodes and DFS with a 2-copy Rollback DSU. |
| **CF 888G** | [Xor-MST](https://codeforces.com/problemset/problem/888/G) | 2300 | Borůvka + 0-1 Trie Top-Down Recursion | At any Trie node with both children non-empty, ask how many MST edges can possibly cross between the `0`- and `1`-subtrees. |
| **CF 755F** | [PolandBall and Gifts](https://codeforces.com/problemset/problem/755/F) | 2300 | Binary-Split Bitset Subset Sum ($`O(n\sqrt{n}/w)`$) | Decompose the permutation into disjoint cycles whose lengths sum to $`n`$, then check exact sum $`k`$ via grouped binary-split bitset DP. |

### Tier 3: Stretch / Olympiad-Level (`2400+` CF, Luogu 省选/NOI, QOJ ICPC)

| Platform & ID | Problem & URL | Rating / Difficulty | Variant / Sub-Technique Tested | 1-Line Non-Spoiler Starting Hint |
| --- | --- | --- | --- | --- |
| **CF 713C** | [Sonya and Problem Without a Legend](https://codeforces.com/problemset/problem/713/C) | 2400 | Slope Trick (Single Max-Heap $`O(n \log n)`$) | Substitute $`b_i = a_i - i`$ to turn strictly increasing into non-decreasing, then track the breakpoints of the convex DP curve. |
| **CF 914F** | [Substrings in a String](https://codeforces.com/problemset/problem/914/F) | 2400 | Dynamic String Matching via Bitset Shift-And | Store 26 character-occurrence bitsets and intersect shifted masks across the pattern characters. |
| **CF 813F** | [Bipartite Checking](https://codeforces.com/problemset/problem/813/F) | 2500 | Offline Dynamic Bipartiteness (Time SegTree + Rollback DSU) | Pair each edge's insertion timestamp with its deletion timestamp (or $`q`$) into intervals before building the time Segment Tree. |
| **CF 786B** | [Legacy](https://codeforces.com/problemset/problem/786/B) | 2600 | Segment-Tree-Optimized Graph Construction + Dijkstra | Build one downward and one upward Segment Tree sharing the $`n`$ leaves so every range edge expands into $`O(\log n)`$ arcs. |
| **Luogu P3527** | [[POI2011] MET-Meteors](https://www.luogu.com.cn/problem/P3527) | 省选/NOI- (~2500 CF eq.) | Parallel Binary Search (整体二分) + Fenwick Tree | Binary search the completion time of all countries simultaneously while sweeping meteor showers with a range-add BIT. |
| **Luogu P4389** | [付公主的背包](https://www.luogu.com.cn/problem/P4389) | 省选/NOI- (~2600 CF eq.) | Generating Function $`\ln`$ + $`\exp`$ (NTT) Unbounded Knapsack | Take the formal logarithm of $`\prod (1 - x^{v_i})^{-1}`$ to convert the knapsack product into a harmonic series sum. |
| **QOJ #10706** | [Red-Blue MST](https://qoj.ac/problem/10706) | Universal Cup / ICPC (~2600+ CF eq.) | WQS Binary Search / Matroid Partition | Add a uniform penalty $`\lambda`$ to all edges of one color and prove the resulting MST weight is convex in the chosen color count. |
| **QOJ #7739** | [Knapsack](https://qoj.ac/problem/7739) | ICPC Nanjing 2023 (~2500+ CF eq.) | Structural Greedy + Split Knapsack | Sort items by weight and observe that the optimal solution splits cleanly into a prefix knapsack and a suffix of highest-value free items. |

---

## 7. Primary Source Citations

### 7.1 OI Wiki (`https://oi-wiki.org/`)

1. Parallel Binary Search (整体二分): `https://oi-wiki.org/misc/parallel-binsearch/`
2. CDQ Divide & Conquer (CDQ 分治): `https://oi-wiki.org/misc/cdq-divide/`
3. Segment Tree Divide & Conquer on Time (线段树分治): `https://oi-wiki.org/ds/seg-offline/`
4. Two-Stack Queue / Sliding Window Aggregation (双栈模拟队列): `https://oi-wiki.org/ds/queue/`
5. Degree-Oriented 3-Cycle & 4-Cycle Counting (三元环 / 四元环计数): `https://oi-wiki.org/graph/rings-count/`
6. Borůvka's Algorithm & Minimum Spanning Trees: `https://oi-wiki.org/graph/mst/`
7. Segment-Tree-Optimized Graph Construction (线段树优化建图): `https://oi-wiki.org/ds/seg/`
8. General Graph Maximum Matching & Tutte Matrix: `https://oi-wiki.org/graph/graph-matching/general-match/`
9. WQS Binary Search / Aliens Trick (WQS 二分): `https://oi-wiki.org/dp/opt/wqs/`
10. Slope Trick (维护分段线性凸函数): `https://oi-wiki.org/dp/opt/slope-trick/`
11. Bitset & Bit-Parallelism: `https://oi-wiki.org/lang/bitset/`
12. Knapsack DP & Binary-Split Optimizations: `https://oi-wiki.org/dp/knapsack/`
13. String Matching & Shift-And: `https://oi-wiki.org/string/match/`
14. Fast Fourier Transform & Wildcard Matching: `https://oi-wiki.org/math/poly/fft/`

### 7.2 Chinese National Team Papers (国家集训队论文 / NOI & IOI China)

1. **许昊然 (2013)**, *《浅谈数据结构题的几个非经典解法》* (*On Several Non-Classical Solutions to Data Structure Problems*), IOI 2013 Chinese National Team Paper Collection.
2. **王钦石 (2012)**, *《浅析一类二分方法》* (*Brief Analysis of a Class of Binary Search Methods*), IOI 2012 Chinese National Team Homework.
3. **陈丹琦 (2008)**, *《从《Cash》谈一类分治算法的应用》* (*On Applications of a Class of Divide-and-Conquer Algorithms from "Cash"*), IOI 2008 Chinese National Team.
4. **陈胤伯 (2015)**, *《浅谈图的匹配算法及其应用》* (*On Graph Matching Algorithms and Their Applications*), IOI 2015 Chinese National Team Paper Collection.
5. **杨家齐 (2017)**, *《基于线性代数的一般图匹配》* (*General Graph Matching Based on Linear Algebra*), IOI 2017 Chinese National Team Candidate Paper.
6. **袁方舟 (2019)**, *《浅谈杨氏矩阵在信息学竞赛中的应用》* (*On Applications of Young Tableaux in Competitive Programming*), IOI 2019 Chinese National Team Candidate Paper Collection.
7. **黄佳旭 (2024)**, *《浅谈一类基于线段树分治的信息维护算法》* (*On a Class of Information Maintenance Algorithms Based on Segment Tree Divide & Conquer*), IOI 2024 Chinese National Team Paper Collection.

### 7.3 International Cross-Checks & Academic Literature

1. **CP-Algorithms — Deleting from a Data Structure in $`O(T(n) \log n)`$:** `https://cp-algorithms.com/data_structures/deleting_from_ds.html`
2. **CP-Algorithms — Minimum Stack / Minimum Queue:** `https://cp-algorithms.com/data_structures/stack_queue_minimum.html`
3. **CP-Algorithms — Fast Fourier Transform & String Matching:** `https://cp-algorithms.com/algebra/fft.html`
4. **Heikki Hyyrö (2004)**, *Bit-Parallel LCS-length Computation Revisited*, Proceedings of the 15th Australasian Workshop on Combinatorial Algorithms (AWOCA 2004).
5. **David Pisinger (1999)**, *Linear Time Algorithms for Knapsack Problems with Bounded Weights*, Journal of Algorithms, 33(1), 1–14.

### 7.4 Repository Research Notes

- Full raw verified research notes: [some-other-weird-approachs-of-classical-problems.md](../research/some-other-weird-approachs-of-classical-problems.md)
