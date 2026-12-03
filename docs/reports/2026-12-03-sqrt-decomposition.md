# Deep Algorithm Report: Sqrt Decomposition (分块 / 根号分治 / 莫队)

> **Prepared for:** `Raiden_Shougun` (Expert, Rating `1764`, Target Band `1800–2000`, Preferred Language `C++23`)  
> **Date:** 2026-12-03  
> **Primary Research Notes:** [sqrt-decomposition.md](../research/sqrt-decomposition.md)

---

## 1. Executive Context & Personalization

### Why Sqrt Decomposition Matters Right Now for `Raiden_Shougun`

Your recent rating trajectory shows rapid momentum—climbing from **1240 → 1764** across five consecutive rated rounds (Codeforces Rounds 1131–1137)—backed by strong instincts in **greedy** (29 solved), **math** (25), **constructive algorithms** (18), **data structures** (14), **brute force** (13), and **two pointers** (7). Notably, you have already solved classic high-rated data-structure problems including **455D** (*Sereja and Fun*, deque-per-block sqrt decomposition) and 3000-rated divide-and-conquer/data-structure problems (**526F**, **997E**), yet your profile still shows gaps in systematic **segment trees** (0 solved), **DSU** (2), and **implementation** (3, max rating 1000).

At the **1800–2200** transition (Div. 2 D/E and Div. 1 B/C), **Sqrt Decomposition (分块思想)** and **Sqrt Balancing / Heavy-Light Threshold Decomposition (根号分治)** act as an unusually high-leverage force multiplier:

1. **Direct Bridge from Your Strengths:** Sqrt techniques directly combine your strongest tags (`brute force`, `math`, `two pointers`, `data structures`) into an $`O(n\sqrt{n})`$ framework that solves problems where $`O(\log n)`$ trees either fail outright (non-mergable queries like online range mode, block-sorted order statistics, dynamic modulo sums) or require disproportionately intricate lazy-propagation machinery.
2. **Low-Boilerplate Contest Insurance:** Because you have 0 solved problems tagged `segment trees` so far, mastering block arrays, step-size thresholding, operation batching, and Mo's algorithm gives you an immediate, low-bug toolkit for range queries and dynamic graph/tree updates while you build out your segment-tree fluency.
3. **Verdict-Specific Guardrails:** Across your last 126 submissions, your non-AC verdicts are heavily concentrated in **`WRONG_ANSWER` (52/126, 41.3%)**, followed by **`RUNTIME_ERROR` (4)**, **`TIME_LIMIT_EXCEEDED` (4)**, and **`MEMORY_LIMIT_EXCEEDED` (1)**. Sqrt decomposition has a small, well-defined set of classic failure modes that map directly to those verdicts:
   - *`WRONG_ANSWER`*: Same-block double counting (`bel[l] == bel[r]`), shrinking before expanding in Mo's algorithm, 64-bit integer overflow in frequency-squared/weighted sums, and prefix-XOR `[l-1, r]` off-by-one errors.
   - *`RUNTIME_ERROR`*: Division by zero when $`B = \lfloor n / \sqrt{m} \rfloor = 0`$, or out-of-bounds block boundaries `R[b] >= n`.
   - *`TIME_LIMIT_EXCEEDED` / `MEMORY_LIMIT_EXCEEDED`*: Using $`B = \sqrt{n}`$ instead of $`n / \sqrt{m}`$ in Mo's algorithm, `/` and `%` inside hot inner loops, and allocating $`O(n\sqrt{n})`$ 2D DP tables (e.g., CF 103D) instead of grouping queries offline.
4. **Language Calibration (`C++23`):** All templates and optimizations in this report are written in idiomatic **C++23 (GCC 14-64)**—your primary language (115/126 submissions)—leveraging `std::bit_width`, `std::ranges`, `constexpr` block sizing, and cache-friendly contiguous storage.

---

## 2. Progressive Intuition (Hint-First Pedagogy)

Rather than treating "sqrt decomposition" as a single data structure, think of it as **the art of balancing two complementary brute-force regimes at a threshold** $B$. Below are three progressive modeling scenarios. Try pausing at each **Observation** before reading the **Mechanism**.

### Scenario A: Range Add & Range Count Less Than $x$ (Why Block Arrays Exist)

*Problem:* Maintain an array $`a[0 \dots n-1]`$ under two operations ($`n, q \le 10^5`$):
1. Add $v$ to every $a[i]$ for $`i \in [l, r]`$.
2. Count how many indices $`i \in [l, r]`$ satisfy $a[i] < x$.

- **Hint 1 (Obstacle):** Why does a standard Segment Tree struggle here? Storing a sorted vector at each node (Merge Sort Tree) handles static queries in $`O(\log^2 n)`$, *but* a range addition forces you to rebuild partial nodes or maintain dynamic order-statistic trees—pushing time/constants too high.
- **Hint 2 (Key Observation):** You only need the elements to be sorted *within* small independent chunks! Adding $v$ to an *entire* chunk preserves its internal sorted order—you just shift a single `lazy[b]` offset and query for `< x - lazy[b]`.
- **Hint 3 (Balancing):** Partition $a$ into chunks of size $B$.
  - **Full chunks (整块):** At most $n/B$ of them. Update in $O(1)$ (`lazy[b] += v`); query in $`O(\log B)`$ via binary search on the sorted copy.
  - **Partial chunks (散块):** At most $2$ boundary chunks (left and right). Update brute-force and re-sort in $O(B)$ (using a two-way merge of updated vs. untouched elements!); query brute-force in $O(B)$.
- **Mechanism:** Balancing $O(B)$ against $`O(\frac{n}{B}\log B)`$ yields $`B^* = \Theta(\sqrt{n \log n})`$ and $`O(\sqrt{n \log n})`$ per operation—no balanced BSTs, ~50 lines of code.

### Scenario B: Dynamic Modulo Sum (Heavy-Light Threshold / 根号分治)

*Problem (CF 1207F):* Maintain an array $`a[1 \dots 5 \cdot 10^5]`$ initialized to $0$ under:
1. `1 x y`: add $y$ to $a[x]$.
2. `2 x y`: output $`\sum_{i \equiv y \pmod x} a[i]`$.

- **Hint 1 (Two Extremes):**
  - If $x$ is **large** (say $`x = 10^5`$), how many indices satisfy $`i \equiv y \pmod x`$? At most $`\lceil n / x \rceil \le 5`$! Direct iteration is practically $O(1)$.
  - If $x$ is **small** (say $x = 3$), direct iteration touches $n/3$ elements (TLE!). *However*, how many distinct small moduli $`x \le B`$ exist? Only $B$ of them!
- **Hint 2 (Threshold Split):** Fix a threshold $B$.
  - Maintain a small 2D table `ans[m][r]` for all $`1 \le m \le B`$ and $`0 \le r < m`$. On point update `a[x] += y`, loop $`m = 1 \dots B`$ and update `ans[m][x % m] += y` in $O(B)$.
  - On query `(x, y)`: if $`x \le B`$, return `ans[x][y]` in $O(1)$; if $x > B$, sum $a[i]$ for $`i = y, y+x, y+2x, \dots \le n`$ in $O(n / B)$.
- **Mechanism:** Setting $`B = \sqrt{n} \approx 707`$ balances $O(B)$ updates and $O(n/B)$ queries into $`O(\sqrt{n})`$ **per operation** with $`O(B^2) = O(n)`$ memory.

### Scenario C: Offline Range Queries via Two Pointers (Mo's Algorithm / 莫队)

*Problem:* Given a static array $`a[1 \dots n]`$ and $m$ offline range queries $`[l_i, r_i]`$, suppose you can update your current answer when extending or shrinking the window $[L, R]$ by 1 index in $O(1)$ time (e.g., maintaining $`\sum c_v^2 \cdot v`$ in CF 86D).

- **Hint 1 (Obstacle):** Sorting queries by $`(l_i, r_i)`$ keeps $L$ moving right in $O(n)$ total, *but* $R$ can ping-pong between $1$ and $n$ on every query, costing $O(nm)$.
- **Hint 2 (Key Observation):** We don't need $L$ to move strictly monotonically—we only need $L$ to stay *within a small leash* of width $B$ while $R$ sweeps monotonically!
- **Hint 3 (Balancing):** Snap $`l_i`$ into blocks of width $B$ and sort queries by $`(\lfloor l_i / B \rfloor,\ r_i)`$.
  - Inside each $L$-block, $R$ only moves right: $`\le n`$ total moves per block $`\implies \le \frac{n^2}{B}`$ total $R$-moves across all $`\lceil n/B \rceil`$ blocks.
  - Between consecutive queries, $L$ moves by at most $B$ inside a block (and $`\le 2B`$ when crossing a block boundary) $`\implies O(mB)`$ total $L$-moves.
- **Mechanism:** Balancing $`\frac{n^2}{B}`$ and $mB$ gives $`B^* = \frac{n}{\sqrt{m}}`$ and $`O(n\sqrt{m})`$ total pointer moves!

---

## 3. Formal Theory & Proofs

### 3.1 Canonical Block Partitioning & Non-Standard Block Sizes (OI Wiki + 徐明宽 2017)

Let $`a[0 \dots n-1]`$ be partitioned into $`K = \lceil n / B \rceil`$ blocks indexed $`0 \dots K-1`$, where:

```math
\text{bel}[i] = \lfloor i / B \rfloor, \qquad L_b = b \cdot B, \qquad R_b = \min(n - 1,\ (b + 1) B - 1).
```

Any query/update interval $[l, r]$ satisfies one of two mutually exclusive cases:
1. **Same-block case ($`\text{bel}[l] = \text{bel}[r]`$):** Contains $`r - l + 1 \le B`$ elements, handled in one contiguous pass.
2. **Multi-block case ($`\text{bel}[l] < \text{bel}[r]`$):** Decomposes cleanly into:
   - Left partial block: $`[l,\ R_{\text{bel}[l]}]`$ (length $`\le B`$),
   - Complete interior blocks: $`b \in [\text{bel}[l] + 1,\ \text{bel}[r] - 1]`$ (at most $`\lfloor n / B \rfloor`$ blocks),
   - Right partial block: $`[L_{\text{bel}[r]},\ r]`$ (length $`\le B`$).

#### Theorem 3.1 (AM-GM & Generalized Non-Standard Block Sizing — 徐明宽, CTSC 2017)

In 《非常规大小分块算法初探》, Xu Mingkuan (2017) proves that fixing $`B = \sqrt{n}`$ is frequently suboptimal when partial-block and full-block costs have asymmetric complexity or exponents. For a general cost function:

```math
T(B) = A \cdot B^\alpha + C \cdot \left(\frac{n}{B}\right)^\beta \qquad (A, C, \alpha, \beta > 0),
```

setting $`\frac{dT}{dB} = \alpha A B^{\alpha - 1} - \beta C n^\beta B^{-\beta - 1} = 0`$ gives the unique global minimizer:

```math
B^* = \left(\frac{\beta C}{\alpha A} \cdot n^\beta\right)^{\frac{1}{\alpha + \beta}} = \Theta\!\left(\left(\frac{C n^\beta}{A}\right)^{\frac{1}{\alpha + \beta}}\right).
```

**Canonical Instantiations:**

| Problem / Technique | Partial / Local Cost | Full / Global Cost | Optimal $`B^*`$ | Resulting Complexity |
| :--- | :---: | :---: | :---: | :---: |
| Standard Block Array (Range Add + Sum) | $O(B)$ | $O(n/B)$ | $`\sqrt{n}`$ | $`O(\sqrt{n})`$ per op |
| Sorted Block Array (Range Add + Count $< x$) | $O(B)$ (merge rebuild) | $`O(\frac{n}{B}\log B)`$ | $`\sqrt{n \log n}`$ | $`O(\sqrt{n \log n})`$ per op |
| Ordinary Mo's Algorithm ($n$ elems, $m$ queries) | $O(mB)$ ($L$-moves) | $`O(n^2/B)`$ ($R$-moves) | $`n / \sqrt{m}`$ | $`O(n\sqrt{m})`$ total |
| 3D Mo's with Point Updates ($n, q, c$) | $O(qB)$ ($L,R$-moves) | $`O(n^2 c / B^2)`$ ($t$-moves) | $`(n^2 c / q)^{1/3}`$ | $`O(n^{5/3})`$ for $`n \approx q \approx c`$ |
| Operation Batching ($`T_{\text{build}}`$, $`T_{\text{check}}`$) | $`O(q B \cdot T_{\text{check}})`$ | $`O(\frac{q}{B} T_{\text{build}})`$ | $`\sqrt{T_{\text{build}} / T_{\text{check}}}`$ | $`O(q\sqrt{T_{\text{build}} T_{\text{check}}})`$ |
| Four Russians / $`\pm 1`$ RMQ Micro-Blocks | $`O(2^B)`$ table build | $O(n/B)$ macro RMQ | $`\frac{1}{2}\log_2 n`$ | $O(n)$ build / $O(1)$ query |

---

### 3.2 Heavy-Light Threshold Decomposition (根号分治 — 王悦同 2014)

In his seminal NOI National Team paper 《根号算法——不只是分块》 (2014), Wang Yuetong unifies threshold algorithms under a single **Counting-Conservation Principle**:

> **Lemma 3.2 (Heavy-Object Bound):** Given $k$ objects with non-negative weights $`w_1, \dots, w_k`$ summing to $`W = \sum_{i=1}^k w_i`$, for any threshold $B > 0$, the number of **heavy** objects ($`w_i > B`$) is strictly less than $W / B$.

#### Proof & Application to Graph Orientation (Triangle Counting / 三元环计数)

Given a simple undirected graph $G = (V, E)$ with $`|V| = n, |E| = m`$:
1. Define a total order $`\prec`$ on vertices: $`u \prec v \iff (\deg(u) < \deg(v)) \lor (\deg(u) = \deg(v) \land u < v)`$.
2. Orient every edge $`\{u, v\} \in E`$ as a directed edge $`u \to v`$ where $`u \prec v`$. The resulting directed graph $D$ is a **DAG**.

**Claim:** Every vertex $`u \in V`$ has out-degree $`\text{outdeg}_D(u) \le \sqrt{2m}`$.

**Proof:**
- *Case 1:* $`\deg_G(u) \le \sqrt{2m}`$. Then trivially $`\text{outdeg}_D(u) \le \deg_G(u) \le \sqrt{2m}`$.
- *Case 2:* $`\deg_G(u) > \sqrt{2m}`$. Every out-neighbor $v$ of $u$ satisfies $`\deg_G(v) \ge \deg_G(u) > \sqrt{2m}`$. By the Handshaking Lemma, $`\sum_{v \in V} \deg_G(v) = 2m`$, so the number of vertices with degree $`> \sqrt{2m}`$ is strictly less than $`\frac{2m}{\sqrt{2m}} = \sqrt{2m}`$. Hence $`\text{outdeg}_D(u) < \sqrt{2m}`$. $`\blacksquare`$

**Consequence (Triangle Enumeration in $`O(m\sqrt{m})`$):** Every triangle $`\{u, v, w\}`$ with $`u \prec v \prec w`$ appears uniquely as $`u \to v`$, $`u \to w`$, $`v \to w`$. For each $`u \in V`$, mark all out-neighbors $v$ of $u$, then iterate over out-neighbors $w$ of $v$ and check if $w$ is marked. Total work:

```math
\sum_{u \in V} \sum_{u \to v} \text{outdeg}_D(v) \le \sum_{(u,v) \in E(D)} \sqrt{2m} = O(m\sqrt{m}).
```

The same heavy-light principle governs:
- **Dynamic Graph Queries (CF 398D):** Updates on light vertices ($`\deg \le \sqrt{m}`$) push to neighbors in $`O(\sqrt{m})`$; updates on heavy vertices ($`\deg > \sqrt{m}`$) only mark themselves, and queries scan at most $`2\sqrt{m}`$ heavy neighbors.
- **Sum-of-Sizes / String Lengths ($`\sum |S_i| = N`$):** At most $`\sqrt{2N}`$ distinct string lengths exist; at most $N/B$ sets/frequencies exceed $B$ (used in CF 1446D2).
- **Time-Axis Threshold / Periodic Rebuilding (定期重构 — 许昊然 2013):** Buffer at most $B$ updates; query the static global structure plus $`\le B`$ buffered updates; rebuild globally every $B$ updates. As Xu Haoran (2013, 《浅谈数据结构题的几个非经典解法》) emphasizes, periodic rebuilding works **strictly online** and handles **non-decomposable** queries where CDQ divide-and-conquer (offline) and binary grouping (requires merging answers across groups) cannot apply.

---

### 3.3 Value-Range Blocking (值域分块) & Asymmetric $`O(1)/O(\sqrt{n})`$ Balancing

When an algorithm performs $U$ updates and $Q$ queries with $`U \gg Q`$ (or $`Q \gg U`$), a Fenwick/Segment Tree pays $`O(\log n)`$ on *both* sides ($`O((U+Q)\log n)`$). **Sqrt Balancing (根号平衡)** pushes the $`\sqrt{n}`$ cost onto the rarer operation:

| Structure | Point Update | Prefix / Range / $k$-th Query | Best Paired With |
| :--- | :---: | :---: | :--- |
| **Value-Range Block** (`cnt[v]`, `bcnt[v/B]`) | $O(1)$ | $`O(\sqrt{V})`$ | Mo's Algorithm ($`U = O(n\sqrt{m}),\ Q = O(m)`$) |
| **Prefix-Sum Block** (`in_pref`, `blk_pref`) | $`O(\sqrt{n})`$ | $O(1)$ | Secondary Offline Mo's ($`U = O(n),\ Q = O(n\sqrt{m})`$) |

**Eliminating $`\log n`$ inside Mo's Algorithm:**
Suppose each Mo's query asks for the $k$-th smallest element (or range value count) in $[l, r]$. Using a Fenwick tree costs $`O(n\sqrt{m}\log n)`$. Replacing it with a **Value-Range Block** gives $O(1)$ per pointer move and $`O(\sqrt{V})`$ per query:

```math
T = O(n\sqrt{m} \cdot 1 + m \cdot \sqrt{V}) = O(n\sqrt{m} + m\sqrt{n}) \quad (\text{after coordinate compression } V \le n).
```

---

### 3.4 Online Range Mode Theorem (区间众数 — 罗剑桥 2013 & 王子昱 2013)

In the 2013 NOI National Team papers (罗剑桥 《浅谈分块思想在一类数据处理问题中的应用》; 王子昱 《分块方法的应用》), online range mode (`[Violet] 蒲公英`, Luogu P4168) is the flagship proof that block decomposition solves **non-mergable** queries (knowing $`\text{mode}(A)`$ and $`\text{mode}(B)`$ gives zero information about $`\text{mode}(A \cup B)`$).

#### Theorem 3.3 (Candidate Mode Lemma)

Let query $[l, r]$ span complete interior blocks $`b_l, \dots, b_r`$ and partial boundary elements $`S_{\text{part}} = [l, R_{\text{bel}[l]}] \cup [L_{\text{bel}[r]}, r]`$. Then the mode of $[l, r]$ (breaking ties by smallest value) satisfies:

```math
\text{mode}([l, r]) \in \bigl\{\text{mode}(b_l, b_r)\bigr\} \cup \{a_i : i \in S_{\text{part}}\}.
```

**Proof:** Let $v$ be any value *not* occurring in $`S_{\text{part}}`$, and let $`m^* = \text{mode}(b_l, b_r)`$. Because $v$ has zero occurrences in $`S_{\text{part}}`$,

```math
\text{freq}_{[l,r]}(v) = \text{freq}_{[b_l, b_r]}(v) \le \text{freq}_{[b_l, b_r]}(m^*) \le \text{freq}_{[l,r]}(m^*),
```

with equality only possible if $v$ already tied $`m^*`$ on $`[b_l, b_r]`$—in which case $`m^* < v`$ by tie-breaking. Thus $v$ can never strictly beat $`m^*`$. $`\blacksquare`$

#### Achieving $`O(n\sqrt{n})`$ Time and $O(n)$ Space (Position-List Upward Scan)

A naive implementation precomputes block-prefix frequencies `pref[b][v]` in $`O(n\sqrt{n})`$ space. To cut space to $O(n)$ (standard in Chinese OI):
1. Coordinate-compress values to $[0, n-1]$. For each value $v$, store a sorted vector `pos[v]` of all indices where $a[i] = v$, and store each index's rank `rk[i]` inside `pos[a[i]]`.
2. Precompute only `mode_cnt[b1][b2]` (the maximum frequency in blocks $`b_1 \dots b_2`$) in $`O(n \cdot (n/B)) = O(n\sqrt{n})`$ time and $`O((n/B)^2) = O(n)`$ space.
3. To answer $[l, r]$: initialize `ans = mode_cnt[bl+1][br-1]`.
   - For each $i$ in the **left partial block**: while `rk[i] + ans < pos[a[i]].size()` and `pos[a[i]][rk[i] + ans] <= r`, increment `ans`.
   - For each $i$ in the **right partial block**: while `rk[i] - ans >= 0` and `pos[a[i]][rk[i] - ans] >= l`, increment `ans`.
4. **Amortized Proof:** `ans` can increase at most $`|S_{\text{part}}| \le 2B`$ times across the entire query! Each `while` iteration either increments `ans` (at most $2B$ times total) or terminates immediately (at most $2B$ times total). Therefore each query runs in $`O(B) = O(\sqrt{n})`$ **worst-case time** and $O(n)$ **total space**. $`\blacksquare`$

---

### 3.5 Mo's Algorithm Complexity & Manhattan MST Equivalence (莫涛 2010)

#### Theorem 3.4 (Ordinary Mo's Optimal Block Size)

Given array length $n$ and $m$ offline queries $`[l_i, r_i]`$, sort queries by $`(\lfloor l_i / B \rfloor,\ r_i)`$. The total number of pointer transitions is:

```math
M(B) = \underbrace{\sum_{b=0}^{\lceil n/B \rceil - 1} n}_{\text{monotonic } r\text{-sweep per block}} + \underbrace{m \cdot B}_{\text{intra-block } l\text{-moves}} + \underbrace{\lceil n/B \rceil \cdot 2B}_{\text{block transitions}} \le \frac{n^2}{B} + mB + 2n.
```

By AM-GM, $`\frac{n^2}{B} + mB \ge 2n\sqrt{m}`$, with equality at:

```math
B^* = \max\!\left(1,\ \left\lfloor \frac{n}{\sqrt{m}} \right\rfloor\right) \implies M(B^*) = O(n\sqrt{m}). \qquad \blacksquare
```

*(Geometric Insight — 莫涛, 2010年国家集训队作业《小Z的袜子》):* Map each query $`[l_i, r_i]`$ to a point $`p_i = (l_i, r_i) \in [1, n]^2`$. Transitioning from query $i$ to query $j$ requires exactly $`|l_i - l_j| + |r_i - r_j| = \|p_i - p_j\|_1`$ pointer moves. Thus, the optimal query ordering is bounded below by the **Manhattan Minimum Spanning Tree (曼哈顿距离最小生成树)** of $`\{p_1, \dots, p_m\}`$. By a classical packing argument in $`[1, n]^2`$, $m$ points on an $`n \times n`$ grid can have minimum pairwise $`L_1`$ distance $`\Omega(n / \sqrt{m})`$, proving $`\Theta(n\sqrt{m})`$ is **asymptotically tight** for any pointer-shifting algorithm.

#### Theorem 3.5 (3D Mo's with Point Updates / 带修改莫队)

Augment each query with timestamp $`t_i`$ (number of point updates before query $i$), and sort by $`(\lfloor l_i / B \rfloor,\ \lfloor r_i / B \rfloor,\ t_i)`$. With $n$ elements, $q$ queries, and $c$ updates:
- $L$-moves: $`\le qB`$; $R$-moves: $`\le qB + \frac{n^2}{B}`$;
- $T$-moves: for each of the $`\le \frac{n}{B} \cdot \frac{n}{B} = \frac{n^2}{B^2}`$ pairs of $`(L\text{-block}, R\text{-block})`$, $t$ sweeps monotonically across $[0, c]$, costing $`\le \frac{n^2 c}{B^2}`$.

Balancing $`qB = \frac{n^2 c}{B^2}`$ gives:

```math
B^* = \left(\frac{n^2 c}{q}\right)^{1/3} \implies T(B^*) = O\!\left(q^{2/3} n^{2/3} c^{1/3}\right).
```

When $`n \approx q \approx c`$, $`B^* = n^{2/3}`$ and total pointer moves are $`O(n^{5/3})`$. $`\blacksquare`$

---

### 3.6 Block Linked List (块状链表 — 苏煜 2008/2009) & Sqrt Tree (OI Wiki)

- **Block Linked List (苏煜, 2008/2009 《对块状链表的一点研究》):** Stores a dynamic sequence as a linked list of fixed-capacity chunks with target size $`B = \Theta(\sqrt{n})`$. Enforcing two invariants—**Split** whenever $`\text{sz}(u) > 2B`$ into two chunks of size $`\approx B`$, and **Merge** adjacent chunks whenever $`\text{sz}(u) + \text{sz}(v) \le B`$—guarantees that at most $`2n/B = O(\sqrt{n})`$ chunks exist at any time (since any two adjacent chunks have combined size $> B$). Therefore positional lookup, range insert, range delete, and substring extraction all run in $`O(\sqrt{n})`$ **worst-case time**, serving as a cache-friendly, zero-rotation alternative to Splay/Treap (NOI 2003 *Editor*).
- **Sqrt Tree (OI Wiki `ds/sqrt-tree`):** Supports any **associative semigroup** $`\oplus`$ (no idempotency or invertibility needed—works for matrix multiplication and modular products).
  - Divide $n$ into $`\sqrt{n}`$ blocks of size $`\sqrt{n}`$; precompute `prefix[i]` and `suffix[i]` inside each block in $O(n)$, plus `between[b1][b2]` across full blocks in $`O((\sqrt{n})^2) = O(n)`$; recurse inside each block to handle intra-block queries.
  - Recurrence $`T(n) = \sqrt{n} \cdot T(\sqrt{n}) + O(n)`$ has depth $`O(\log \log n)`$, giving $`O(n \log \log n)`$ **build time and memory**.
  - Padding $n$ to a power of $2$ lets you find the highest level where $l$ and $r$ lie in different blocks in $O(1)$ via `std::bit_width(static_cast<unsigned>(l ^ r))`, answering static range queries in $O(1)$ (at most 2 merges: `suffix[l] ⊕ between[bl+1][br-1] ⊕ prefix[r]`). Point updates take $`O(\sqrt{n})`$ using an index Sqrt Tree on the $`\sqrt{n}`$ block aggregates.

---

## 4. Variants, Extensions & Constant-Factor Optimizations

### 4.1 The Mo's Algorithm Ecosystem

1. **Odd-Even Parity Sort (奇偶性排序):** Sort queries with odd $`\text{bel}[l]`$ by $r$ ascending and even $`\text{bel}[l]`$ by $r$ descending. When moving from block $b$ to $b+1$, $r$ sweeps *back* instead of jumping across $[1, n]$, cutting runtime by **30–50%** in practice.
2. **Hilbert Curve Ordering:** Sort queries by the 2D Hilbert curve index of $(l, r)$. Achieves $`O(n\sqrt{m})`$ with even tighter locality on clustered/adversarial query distributions (requires rounding $n$ up to a power of $2$).
3. **Rollback Mo's (回滚莫队 / 不删除莫队):** Essential when `add(x)` is $O(1)$ (e.g., max frequency or max gap between equal values) but `del(x)` requires a heap/set.
   - Answer same-block queries ($`r - l \le B`$) by brute force in $O(B)$ and reset.
   - Group remaining queries by $`\text{bel}[l]`$ and sort **strictly by $r$ ascending** (*never* use odd-even parity sort!).
   - Anchor `curR = R[b]`, `curL = R[b] + 1`. Expand `curR` permanently; snapshot `saved_ans = ans`; expand `curL` left to `q.l`; record answer; then undo `curL` back to `R[b] + 1` and restore `ans = saved_ans`.
4. **Tree Mo's (树上莫队):** Flatten the tree with an **Euler Bracket Tour (括号序)** of length $2n$ (`in[u]` on entry, `out[u]` on exit). For path $(u, v)$ with `in[u] <= in[v]`:
   - If $`u = \text{LCA}(u, v)`$: query `[in[u], in[v]]`.
   - Else: query `[out[u], in[v]]` and **temporarily toggle** $`\text{LCA}(u, v)`$ before reading the answer.
   - Maintain `vis[u]` (parity toggle): off-path subtree nodes appear twice and cancel out; path nodes appear once.
5. **Secondary Offline Mo's (莫队二次离线 — lxl, 2018, Ynoi):** When each pointer move $x$ computes a prefix-differentiable contribution $f(x, [l, r]) = f(x, [1, r]) - f(x, [1, l-1])$ in $O(k)$ time, naive Mo's takes $`O(n\sqrt{m}\cdot k)`$. Moving $`r \to r'`$ splits into $`\sum_{x=r+1}^{r'} f(x, [1, x-1])`$ (precomputed in $O(nk)$) minus $`\sum_{x=r+1}^{r'} f(x, [1, l-1])`$ (attached as a single offline interval task `[r+1, r']` at prefix `l-1`). A single left-to-right sweep performs $O(n)$ updates and $`O(n\sqrt{m})`$ $O(1)$-queries (via prefix-sum blocking), dropping complexity to $`O(n\sqrt{m} + nk)`$ **time and $O(n+m)$ memory**.

### 4.2 Tree Block Decomposition & Periodic Rebuilding

- **Royal Federation Tree Blocking (王室联邦分块, SCOI 2005 / OI Wiki `ds/tree-decompose`):** DFS with a stack of unassigned nodes. After visiting each child $v$ of $u$, if the stack grew by $`\ge B`$, pop those nodes into a new block with **capital (省会)** $u$. Merge leftover root nodes into the last block. Guarantees every block has size in $[B, 3B]$ and forms a connected component (with its capital) of diameter $`\le 3B`$.
- **Operation Batching on Trees (CF 342E *Xenia and Tree*):** Buffer up to $`B = \sqrt{q}`$ newly painted red nodes. Query `dist(u)` = $`\min(\text{bfs\_dist}[u],\ \min_{v \in \text{buf}} \text{dist}_{\text{LCA}}(u, v))`$. Every $B$ updates, run one $O(n)$ multi-source BFS from all red nodes and clear the buffer. Using Euler-tour + Sparse Table $O(1)$ LCA yields $`O((n + q)\sqrt{q})`$.
- **Block Jump Pointers (CF 13E *Holes*):** For each index $i$, precompute `next_out[i]` (first index outside `bel[i]`), `steps[i]` (jumps to exit `bel[i]`), and `last[i]` (last valid index before exiting). Point updates rebuild only block `bel[i]` right-to-left in $`O(\sqrt{n})`$; queries hop block-by-block in $`O(\sqrt{n})`$.

### 4.3 Constant-Factor & Cache Optimizations (C++23 / GCC 14)

1. **Kill `/` and `%` in Hot Loops:** Integer division takes ~15–40 CPU cycles on x86-64. Precompute `bel[i]`, `L[b]`, `R[b]` once, or use a compile-time power-of-two `constexpr int B = 256;` (`i >> 8`, `i & 255`) when $`n \approx 10^5`$.
2. $O(B)$ **Merge-Sort Partial Rebuild:** When updating a partial range `[l, r]` inside a sorted block (Template A below), the modified elements preserve their relative order among themselves, and the untouched elements preserve theirs! Partition the sorted block into two already-sorted lists (`touched`, `untouched`) in $O(B)$ and call `std::merge` in $O(B)$ instead of `std::sort` ($`O(B \log B)`$).
3. **Avoid $`O(n\sqrt{n})`$ 2D DP Tables (MLE Guardrail):** In step-size problems like CF 103D ($`n = 3 \cdot 10^5`$), storing `dp[n][B]` in `int64_t` consumes $`\sim 1.3\text{ GB}`$ (MLE). Instead, **group small-step queries offline by step size** $`b \le B`$ and reuse a single 1D array of size $n$ ($O(n)$ memory).
4. **Decision Matrix — When to Use Sqrt vs. Alternatives:**

| Scenario | Best Choice | Why |
| :--- | :--- | :--- |
| Associative monoid + distributive lazy (Range Add + Range Max/Sum) | **Segment Tree / Fenwick** | $`O(\log n)`$ beats $`O(\sqrt{n})`$ cleanly |
| Non-mergable range query (Range Mode, Range Add + Count $< x$, Block Jumps) | **Block Array (分块)** | Segment tree cannot merge in $O(1)$ |
| Offline range query with $O(1)$ endpoint add/remove | **Mo's Algorithm** | $`O(n\sqrt{m})`$, minimal code, handles non-decomposable stats |
| Step-size / Modulo / Degree / Frequency threshold | **Heavy-Light Threshold (根号分治)** | Splits into two trivial $`O(\sqrt{n})`$ regimes |
| Online dynamic updates + expensive global query (e.g., shortest distance on tree) | **Operation Batching (定期重构)** | Avoids dynamic centroid/LCT implementation overhead |
| Static semigroup query (non-idempotent, e.g., matrix product mod $M$) in $O(1)$ | **Sqrt Tree** | $`O(n\log\log n)`$ build, $O(1)$ query |

---

## 5. Idiomatic Reference Implementation (`C++23`) & Pitfall Guardrails

### Template A: Block Array — Range Add & Range Count $< x$ ($O(B)$ Merge Rebuild)

Demonstrates division-free block boundaries, explicit `bl == br` protection, lazy offset shifting, and $O(B)$ two-way `std::merge` partial rebuilds.

```cpp
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <vector>

struct SortedBlockArray {
    int n, B, num_blocks;
    std::vector<int64_t> a, lazy;
    std::vector<int> bel, L, R;
    // Store (value, original_index) sorted by value inside each block
    std::vector<std::vector<std::pair<int64_t, int>>> sorted_blk;

    explicit SortedBlockArray(const std::vector<int64_t>& init)
        : n(static_cast<int>(init.size())), a(init) {
        // Optimal B = sqrt(n * log2(n)) for O(B) rebuild vs O((n/B) log B) query
        double lg = std::max(1.0, std::log2(std::max(2, n)));
        B = std::max(1, static_cast<int>(std::sqrt(n * lg)));
        num_blocks = (n + B - 1) / B;

        bel.resize(n);
        L.resize(num_blocks);
        R.resize(num_blocks);
        lazy.assign(num_blocks, 0);
        sorted_blk.resize(num_blocks);

        for (int b = 0; b < num_blocks; ++b) {
            L[b] = b * B;
            R[b] = std::min(n - 1, (b + 1) * B - 1);
            sorted_blk[b].reserve(R[b] - L[b] + 1);
            for (int i = L[b]; i <= R[b]; ++i) {
                bel[i] = b;
                sorted_blk[b].emplace_back(a[i], i);
            }
            std::ranges::sort(sorted_blk[b]);
        }
    }

    // O(B) merge-rebuild of a single partial block [l, r] += delta
    void add_partial(int b, int l, int r, int64_t delta) {
        for (int i = l; i <= r; ++i) a[i] += delta;
        std::vector<std::pair<int64_t, int>> touched, untouched;
        touched.reserve(r - l + 1);
        untouched.reserve(sorted_blk[b].size() - (r - l + 1));

        for (auto [val, idx] : sorted_blk[b]) {
            if (idx >= l && idx <= r) {
                touched.emplace_back(val + delta, idx);
            } else {
                untouched.emplace_back(val, idx);
            }
        }
        sorted_blk[b].clear();
        std::ranges::merge(touched, untouched, std::back_inserter(sorted_blk[b]));
    }

    // Add delta to a[l..r] (0-indexed, inclusive)
    void range_add(int l, int r, int64_t delta) {
        int bl = bel[l], br = bel[r];
        if (bl == br) { // CRITICAL: prevent double-updating same block
            add_partial(bl, l, r, delta);
            return;
        }
        add_partial(bl, l, R[bl], delta);
        for (int b = bl + 1; b < br; ++b) lazy[b] += delta;
        add_partial(br, L[br], r, delta);
    }

    // Count indices i in [l..r] with true value < x
    int range_count_less(int l, int r, int64_t x) const {
        int bl = bel[l], br = bel[r], res = 0;
        if (bl == br) { // CRITICAL: prevent double-counting same block
            int64_t thresh = x - lazy[bl];
            for (int i = l; i <= r; ++i) res += (a[i] < thresh);
            return res;
        }
        int64_t tl = x - lazy[bl];
        for (int i = l; i <= R[bl]; ++i) res += (a[i] < tl);

        for (int b = bl + 1; b < br; ++b) {
            int64_t tb = x - lazy[b];
            auto it = std::ranges::lower_bound(
                sorted_blk[b], std::pair<int64_t, int>{tb, -1});
            res += static_cast<int>(it - sorted_blk[b].begin());
        }

        int64_t tr = x - lazy[br];
        for (int i = L[br]; i <= r; ++i) res += (a[i] < tr);
        return res;
    }
};
```

### Template B: Ordinary Mo's Algorithm (Odd-Even Parity Sort) + $`O(1)/O(\sqrt{V})`$ Value-Range Block

Demonstrates optimal $`B = \max(1, \lfloor n / \sqrt{m} \rfloor)`$, odd-even parity sorting, strict **expand-before-shrink** pointer order, 64-bit accumulators (CF 86D pattern), and a reusable `ValueRangeBlock` for $k$-th smallest queries without a $`\log n`$ factor.

```cpp
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <vector>

struct ValueRangeBlock {
    int V, B, num_blocks;
    std::vector<int> cnt, bcnt, bel, L, R;

    explicit ValueRangeBlock(int max_val) : V(max_val) {
        B = std::max(1, static_cast<int>(std::sqrt(V)));
        num_blocks = (V + B - 1) / B;
        cnt.assign(V, 0);
        bcnt.assign(num_blocks, 0);
        bel.resize(V);
        L.resize(num_blocks);
        R.resize(num_blocks);
        for (int b = 0; b < num_blocks; ++b) {
            L[b] = b * B;
            R[b] = std::min(V - 1, (b + 1) * B - 1);
            for (int v = L[b]; v <= R[b]; ++v) bel[v] = b;
        }
    }

    // O(1) point update
    void add(int v, int delta) {
        cnt[v] += delta;
        bcnt[bel[v]] += delta;
    }

    // O(sqrt(V)) 1-indexed k-th smallest value
    int kth(int k) const {
        for (int b = 0; b < num_blocks; ++b) {
            if (k > bcnt[b]) {
                k -= bcnt[b];
            } else {
                for (int v = L[b]; v <= R[b]; ++v) {
                    if (k <= cnt[v]) return v;
                    k -= cnt[v];
                }
            }
        }
        return -1;
    }
};

struct MoQuery {
    int l, r, id, blk;
};

// Solves sum(cnt[v]^2 * v) over [l, r] (0-indexed, CF 86D pattern)
std::vector<int64_t> solve_mo_power(
    const std::vector<int>& a,
    const std::vector<std::pair<int, int>>& raw_queries,
    int max_val) {
    int n = static_cast<int>(a.size());
    int m = static_cast<int>(raw_queries.size());
    if (m == 0) return {};

    // Optimal B = max(1, floor(n / sqrt(m)))
    int B = std::max(1, static_cast<int>(n / std::sqrt(static_cast<double>(m))));
    std::vector<MoQuery> qs(m);
    for (int i = 0; i < m; ++i) {
        auto [l, r] = raw_queries[i];
        qs[i] = {l, r, i, l / B};
    }

    // Odd-even parity sort (~30-50% faster r-pointer sweeps)
    std::ranges::sort(qs, [](const MoQuery& x, const MoQuery& y) {
        if (x.blk != y.blk) return x.blk < y.blk;
        return (x.blk & 1) ? (x.r > y.r) : (x.r < y.r);
    });

    std::vector<int64_t> cnt(max_val + 1, 0);
    std::vector<int64_t> ans(m, 0);
    int64_t cur_ans = 0;

    auto add = [&](int idx) {
        int v = a[idx];
        cur_ans += (2 * cnt[v] + 1) * v;
        ++cnt[v];
    };
    auto del = [&](int idx) {
        int v = a[idx];
        --cnt[v];
        cur_ans -= (2 * cnt[v] + 1) * v;
    };

    int curL = 0, curR = -1;
    for (const auto& q : qs) {
        // CRITICAL: Always EXPAND before SHRINKING so curL <= curR + 1 holds
        while (curL > q.l) add(--curL);
        while (curR < q.r) add(++curR);
        while (curL < q.l) del(curL++);
        while (curR > q.r) del(curR--);
        ans[q.id] = cur_ans;
    }
    return ans;
}
```

### Pitfall & Invariant Checklist (Tailored to `Raiden_Shougun`'s Verdict History)

- **`WRONG_ANSWER` Guardrails (52/126 historical verdicts):**
  1. **Same-Block Branch (`if (bl == br)`):** Always handle `bl == br` in a single loop and `return`. Never fall through into both left-partial and right-partial loops.
  2. **Mo's Expand-Before-Shrink Order:** Always run `curL > q.l` and `curR < q.r` *before* `curL < q.l` and `curR > q.r`. Otherwise a transient `curL > curR + 1` drives `cnt[v]` negative and corrupts `cur_ans`.
  3. **Prefix-XOR Indexing (CF 617E):** Subarray $[l, r]$ has XOR $`P_r \oplus P_{l-1}`$, so Mo's queries run on $[l-1, r]$ with `curL = 0, curR = -1` (never forget index `0`!).
  4. **64-bit Overflow:** Always use `int64_t` for `cnt[v] * cnt[v] * v`, weighted sums `k * a[i]`, and lazy tags.
  5. **Rollback Mo's Parity Trap:** Never apply odd-even parity sorting in Rollback Mo's—`r` *must* increase monotonically within every block of `l`.
- **`RUNTIME_ERROR` Guardrails (4/126):**
  1. **Clamp Block Size:** Always write `B = std::max(1, ...)` so `l / B` never divides by zero when $`m > n^2`$ or $n = 1$.
  2. **Coordinate Compression / Value Filtering:** In problems like CF 220B where $`a_i \le 10^9`$ but only $`a_i \le n`$ can ever be valid, skip values $> n$ before indexing `cnt[v]`.
- **`TIME_LIMIT_EXCEEDED` (4/126) & `MEMORY_LIMIT_EXCEEDED` (1/126) Guardrails:**
  1. **Fast I/O:** Always include `std::ios::sync_with_stdio(false); std::cin.tie(nullptr);` and use `'\n'` instead of `std::endl`.
  2. **Offline Step Grouping:** Never allocate `int64_t dp[300005][600]` (~1.4 GB MLE); group small-step queries offline by step size $b$ to stay in $O(n)$ memory.
  3. **5-Minute Stress-Test Protocol:** Before submitting any block array or Mo's solution, run 2,000 random small tests ($`n \in [1, 25], q \in [1, 40]`$) against an $O(nq)$ brute-force oracle, explicitly biasing tests toward `l == r`, `bl == br`, `bl + 1 == br`, and boundary indices `0` and `n - 1`.

---

## 6. Curated Topic Problemset (Personalized Practice Ladder)

All **14 problems** below are verified **unsolved** against `data/cf_profile.json` (`solved_problem_ids` — zero overlap; your already-solved `455D` is explicitly excluded). Work through Tier 1 → Tier 2 → Tier 3 in order.

### Tier 1: Foundational / Warm-up (Below Target Band)

| Problem | Rating | Variant / Sub-Technique | 1-Line Non-Spoiler Starting Hint |
| :--- | :---: | :--- | :--- |
| [1198B — Welfare State](https://codeforces.com/problemset/problem/1198/B) | 1600 | Block lazy-max warm-up (compare against suffix-max) | Maintain a per-block `lazy_max` floor tag, and push it down to elements in a block only before a point assignment. |

### Tier 2: Core Target Band (`1800–2000` + `2100` Upper-Target Bridge)

| Problem | Rating | Variant / Sub-Technique | 1-Line Non-Spoiler Starting Hint |
| :--- | :---: | :--- | :--- |
| [220B — Little Elephant and Array](https://codeforces.com/problemset/problem/220/B) | 1800 | Introductory Mo's algorithm + value filtering | Ignore any $`a_i > n`$ (it can never appear $`a_i`$ times), then maintain `cnt[v] == v` under $O(1)$ Mo's pointer moves. |
| [1921F — Sum of Progression](https://codeforces.com/problemset/problem/1921/F) | 1900 | Step-size sqrt decomposition ($`d \le B`$ vs $d > B$) | For $`d \le \sqrt{n}`$, precompute both plain and step-weighted prefix sums along each residue class mod $d$; brute-force $`d > \sqrt{n}`$. |
| [797E — Array Queries](https://codeforces.com/problemset/problem/797/E) | 2000 | Step-threshold sqrt decomposition + backward DP | Precompute `dp[p][k]` backward for all $`k \le \sqrt{n}`$ in $`O(n\sqrt{n})`$, and simulate jumps directly when $`k > \sqrt{n}`$. |
| [103D — Time to Raid Cowavans](https://codeforces.com/problemset/problem/103/D) | 2100 | Offline step-size sqrt with $O(n)$ memory (anti-MLE) | Sort/group queries with $`b \le \sqrt{n}`$ by $b$ and reuse a single 1D suffix-sum array so memory stays $O(n)$ instead of $`O(n\sqrt{n})`$. |
| [1207F — Remainder Problem](https://codeforces.com/problemset/problem/1207/F) | 2100 | Dynamic modulo-threshold sqrt decomposition | Maintain `ans[m][r]` for all $`m \le \sqrt{n}`$ on every point update, and sum directly in steps of $x$ when $`x > \sqrt{n}`$. |

### Tier 3: Stretch / Olympiad-Level (`2200–3000`)

| Problem | Rating | Variant / Sub-Technique | 1-Line Non-Spoiler Starting Hint |
| :--- | :---: | :--- | :--- |
| [86D — Powerful array](https://codeforces.com/problemset/problem/86/D) | 2200 | Canonical Mo's algorithm (`int64_t` + parity sort) | Observe that $`(c+1)^2 - c^2 = 2c + 1`$, giving an $O(1)$ delta update; use `B = n / sqrt(m)` and odd-even sorting. |
| [617E — XOR and Favorite Number](https://codeforces.com/problemset/problem/617/E) | 2200 | Mo's on prefix XOR array (`[l-1, r]` indexing) | Transform subarray XOR into pairs $(i, j)$ in $[l-1, r]$ with $`P_i \oplus P_j = k`$, and watch the `add`/`del` order when $k = 0$. |
| [1580C — Train Maintenance](https://codeforces.com/problemset/problem/1580/C) | 2200 | Periodic-cycle sqrt decomposition ($`x+y \le B`$ vs $> B$) | Split trains by period $P = x + y$: update a modular bucket `cnt[P][day % P]` for $`P \le B`$, and mark a difference array for $P > B$. |
| [342E — Xenia and Tree](https://codeforces.com/problemset/problem/342/E) | 2400 | Sqrt decomposition on time (batching + multi-source BFS) | Buffer up to $`\sqrt{q}`$ new red nodes, check each query against `bfs_dist[u]` and buffered LCA distances, and rebuild BFS when full. |
| [375D — Tree and Queries](https://codeforces.com/problemset/problem/375/D) | 2400 | Subtree Euler-tour Mo's + frequency-of-frequency | Flatten subtrees into `[tin[v], tout[v]]` and maintain `ge[c]` = count of colors with frequency $`\ge c`$ in $O(1)$ per move. |
| [940F — Machine Learning](https://codeforces.com/problemset/problem/940/F) | 2600 | 3D Mo's with point updates ($`B = n^{2/3}`$) + MEX bound | Coordinate-compress all initial and updated values, run 3D Mo's, and scan MEX linearly—it can never exceed $`\sqrt{2n}`$. |
| [13E — Holes](https://codeforces.com/problemset/problem/13/E) | 2700 | Block jump pointers (`next_out`, `steps`, `last`) | Precompute where each index first exits its block and how many jumps it takes; point updates rebuild only one block right-to-left. |
| [1446D2 — Frequency Problem (Hard)](https://codeforces.com/problemset/problem/1446/D2) | 3000 | Heavy/light frequency threshold ($`\text{freq} > \sqrt{n}`$ vs $`\le \sqrt{n}`$) | Prove the global mode $M$ must be one of the tied modes; handle candidates with $`\text{freq} > \sqrt{n}`$ via prefix sums and $`\le \sqrt{n}`$ via two pointers. |

---

## 7. Primary Source Citations

### 7.1 OI Wiki (Primary Canonical Reference)

1. **Sqrt Decomposition / Block Arrays (分块思想 / 块状数组):** `https://oi-wiki.org/ds/decompose/` and `https://oi-wiki.org/ds/block-array/`
2. **Block Linked List (块状链表):** `https://oi-wiki.org/ds/block-list/`
3. **Sqrt Tree (根号树):** `https://oi-wiki.org/ds/sqrt-tree/`
4. **Tree Block Decomposition (树分块 / 王室联邦分块):** `https://oi-wiki.org/ds/tree-decompose/`
5. **Mo's Algorithm Overview & Ordinary Mo's (莫队算法):** `https://oi-wiki.org/misc/mo-algo/` and `https://oi-wiki.org/misc/mo-algo-intro/`
6. **Mo's Algorithm with Point Updates (带修改莫队):** `https://oi-wiki.org/misc/mo-algo-with-update/`
7. **Rollback Mo's Algorithm (回滚莫队):** `https://oi-wiki.org/misc/mo-algo-rollback/`
8. **Tree Mo's Algorithm (树上莫队):** `https://oi-wiki.org/misc/mo-algo-tree/`
9. **Secondary Offline Mo's Algorithm (莫队二次离线):** `https://oi-wiki.org/misc/mo-algo-secondary-offline/`

### 7.2 Chinese National Team Papers (国家集训队论文 / NOI & IOI China)

1. **王悦同 (Wang Yuetong), 2014:** 《根号算法——不只是分块》, *2014年NOI国家集训队论文* — Unified heavy-light threshold decomposition (step/modulus, graph degree orientation, frequency/size, time batching).
2. **徐明宽 (Xu Mingkuan), 2017:** 《非常规大小分块算法初探》, *2017年IOI中国国家候选队论文集 (CTSC 2017)* — Generalized non-standard block sizes $`B^* = \Theta((C n^\beta / A)^{1/(\alpha+\beta)})`$ and multi-level constant optimization.
3. **苏煜 (Su Yu), 2008/2009:** 《对块状链表的一点研究》, *2008年信息学国家集训队论文* — Formal $[B/2, 2B]$ split/merge invariants and $`O(\sqrt{n})`$ worst-case analysis of Block Linked Lists.
4. **罗剑桥 (Luo Jianqiao), 2013:** 《浅谈分块思想在一类数据处理问题中的应用》, *2013年NOI国家集训队论文* — Online range mode candidate lemma and value-range blocking.
5. **王子昱 (Wang Ziyu), 2013:** 《分块方法的应用》, *2013年NOI国家集训队论文* — Block decomposition applications to range mode and non-mergable sequence queries.
6. **许昊然 (Xu Haoran / Claris), 2013:** 《浅谈数据结构题的几个非经典解法》, *2013年NOI国家集训队论文* — Comparison of periodic rebuilding (定期重构) vs. binary grouping, parallel binary search, and CDQ divide-and-conquer.
7. **莫涛 (Mo Tao), 2010:** *2010年NOI国家集训队作业* (`小Z的袜子`, BZOJ 2038 / Luogu P1494) — Introduction of Mo's algorithm and Manhattan MST geometric equivalence.
8. **lxl (刘承奥), 2018:** *Ynoi / 第十四分块* (Luogu P4887) — Secondary Offline Mo's Algorithm ($`O(n\sqrt{m} + nk)`$ time, $O(n+m)$ space).

### 7.3 Official Codeforces API & Problemset

- **Codeforces API Documentation:** `https://codeforces.com/apiHelp`
- **Problemset Entries:** `1198B`, `220B`, `1921F`, `797E`, `103D`, `1207F`, `86D`, `617E`, `1580C`, `342E`, `375D`, `940F`, `13E`, `1446D2` (all verified unsolved against `data/cf_profile.json`; solved `455D` explicitly excluded).

### 7.4 International Cross-Checks

- **CP-Algorithms — Sqrt Decomposition:** `https://cp-algorithms.com/data_structures/sqrt_decomposition.html`
- **CP-Algorithms — Sqrt Tree:** `https://cp-algorithms.com/data_structures/sqrt_tree.html`
- **USACO Guide — Square Root Decomposition (Platinum):** `https://usaco.guide/plat/sqrt`
