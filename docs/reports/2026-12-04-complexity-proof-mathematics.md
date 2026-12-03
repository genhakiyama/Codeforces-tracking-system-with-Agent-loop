# Mathematics for Proving Algorithm Complexity: Deep Theory, Potential Proofs & Contest Practice

- **Date:** 2026-12-04
- **Topic:** Mathematics — Fundamental Mathematical Tools for Proving Algorithm Complexity (算法复杂度证明的数学基础)
- **Research Companion:** [Primary Source Research Notes](../research/complexity-proof-mathematics.md)
- **Target Profile:** `Raiden_Shougun` (Codeforces Rating `1764` · Expert · Practice Band `1800–2000` · Preferred Language `C++23`)

---

## 1. Executive Context & Personalization

### 1.1 Why Complexity-Proof Mathematics Is Your Highest-Leverage Upgrade

Your Codeforces profile (`Raiden_Shougun`, currently **1764 Expert**, climbing +524 rating across your last five rounds from 1240 to 1764) shows an asymmetric strength profile:

- **Core Strengths:** `greedy` (29), `math` (25), `constructive algorithms` (18), `data structures` (14), `dp` (11), and `number theory` (9). You have already solved high-rating complexity-proof classics including `438D` (modulo potential), `455D` (sqrt decomposition), `484B` (Harmonic series), `526F` (divide-and-conquer / segment tree), and `997E` (historical sum segment tree), as well as 3000-rated divide-and-conquer problems.
- **High-Priority Weak / Under-Practiced Core Tags:** `segment trees` (0 solved), `shortest paths` (1), `bitmasks` (2), `dsu` (2), `divide and conquer` (2), `implementation` (3), `strings` (3), and `graphs` (5).
- **Dominant Failure Modes:** Across 126 analyzed submissions, your non-AC verdicts are heavily dominated by **`WRONG_ANSWER` (52)**, followed by **`RUNTIME_ERROR` (4)** and **`TIME_LIMIT_EXCEEDED` (4)**.

At the **1800–2400** boundary, the bottleneck is rarely knowing *how* to code a loop—it is knowing whether a seemingly quadratic or cubic brute-force step is actually $`O(n \log n)`$ or $`O(n^2)`$, and **preserving the exact invariant that makes the proof valid** while coding in `C++23`. Mastering the mathematical proof toolkit below directly unlocks your weakest core tags:

| Weak Core Tag | Complexity-Proof Mechanism That Unlocks It |
| --- | --- |
| `segment trees` (0 solved) | Potential functions for lazy/tag-merging trees (Segment Tree Beats — 吉如一, 2016) |
| `dsu` (2 solved) | Ackermann potential $`O(m\alpha(n))`$ & small-to-large doubling $`O(n \log n)`$ |
| `divide and conquer` (2 solved) | Master Theorem polylog extension & Akra-Bazzi for CDQ / unequal splits (陈丹琦, 2008) |
| `graphs` (5 solved) | Degree orientation $`O(m\sqrt{m})`$ arboricity & Tree Knapsack $`O(n^2)`$ / $`O(nk)`$ LCA counting |
| `implementation` (3 solved) | Avoiding proof-breaking bugs (`std::swap` vs copy, `sz` update order, `n / 0` division guards) |

### 1.2 Map of the Seven Mathematical Pillars

Every competitive programming time-complexity proof reduces to one (or a composition) of seven mathematical engines:

1. **Asymptotics & Recurrences:** Master Theorem, Akra-Bazzi Theorem, substitution with lower-order subtraction, and variable transformation.
2. **Amortized & Potential Analysis:** Aggregate, Accounting, and Potential methods (telescoping sums $`\sum \hat{c}_i + \Phi(D_0) - \Phi(D_m)`$).
3. **Number-Theoretic Sums:** Harmonic series $`H_n`$, Mertens' second theorem $`\sum_{p \le n} 1/p`$, floor-division $`2\sqrt{n}`$ distinct quotients, and divisor bounds $`d(n)`$.
4. **Structural & Combinatorial Counting:** Small-to-large doubling, unique-LCA pair counting, distinct-sum $`\sqrt{2S}`$ lemma, and graph degree orientation.
5. **Inequality & Threshold Balancing:** AM-GM, Cauchy-Schwarz, and asymmetric constant-factor block sizing.
6. **Probabilistic & Randomized Analysis:** Linearity of expectation (no independence needed), Seidel's backward analysis, and Chernoff concentration.
7. **Information-Theoretic Lower Bounds:** Decision-tree leaf counting and Stirling's approximation.

---

## 2. Progressive Intuition (Hint-First Diagnostic Framework)

When you encounter a problem in a Div. 2 D/E or Div. 1 B/C round and suspect an algorithm looks "too slow" (e.g., nested loops, recursive subtree merges, or brute-force range descents), resist guessing blindly. Use this **3-tier hint-first diagnostic** before looking at the full proof.

### Tier 1 — Structural Observation (What Cannot Happen Often?)

Before writing any algebra, ask one of four diagnostic questions about the innermost expensive operation:

- **Monotonicity / Potential Check:** Does every expensive step strictly reduce a non-negative integer measure of "disorder" (e.g., number of distinct values in a segment, number of monochromatic runs, or sum of $`\log_2 a_i`$)?
- **Doubling Check:** Every time an element is touched, does the size of the structure containing it at least double?
- **Pair-Charging Check:** Can each inner-loop iteration be bijectively charged to a unique pair $(x, y)$ of vertices/elements that will **never** meet again?
- **Value-Counting Check:** Even if there are $n$ items, can there be at most $`O(\sqrt{S})`$ *distinct* values or quotients?

### Tier 2 — Proof Engine Selection Table

Match the code pattern you are staring at to its exact mathematical proof engine:

| Observed Code Pattern | Naive (Wrong) Bound | True Tight Bound | Mathematical Proof Engine |
| --- | --- | --- | --- |
| `for (i = 1..n) for (j = i; j <= n; j += i)` | $`O(n^2)`$ | $`O(n \log n)`$ | Harmonic sum $`\sum_{i=1}^n \lfloor n/i \rfloor = n H_n`$ |
| `for (prime p <= n) for (j = p*p; j <= n; j += p)` | $`O(n \log n)`$ | $`O(n \log\log n)`$ | Mertens' second theorem $`\sum_{p \le n} 1/p \approx \ln\ln n`$ |
| Merging child DP `dp[u]` and `dp[v]` up to `min(sz, k)` | $`O(n k^2)`$ | $`O(nk)`$ | Exact LCA pair counting + 3-case subtree threshold |
| `while` loop recursing into Segment Tree when `se < v < mx` | $`O(nq)`$ | $`O((n+q)\log n)`$ | Tag-class potential $`\Phi`$ (吉如一, 2016) |
| Merging smaller `std::map` into larger via `std::swap` | $`O(n^2 \log n)`$ | $`O(n \log^2 n)`$ | Doubling lemma (each key moves $`\le \log_2 n`$ times) |
| Enumerating triangles via `u -> v -> w` on degree-oriented DAG | $`O(nm)`$ | $`O(m\sqrt{m})`$ | Out-degree cap $`\text{deg}^+(v) \le \sqrt{2m}`$ |
| Randomly permuting points for Minimum Enclosing Circle | $`O(n^3)`$ | Expected $`O(n)`$ | Seidel's backward analysis ($`3/i`$ boundary probability) |

### Tier 3 — Worked Hint-First Mini-Case: "Why Does Brute-Force Range Update Pass?"

Consider a classic 1900-rated setup: an array of length $`n \le 3 \times 10^5`$ with values $`a_i \le 10^6`$, supporting two queries: (1) replace every $`a_i`$ in $[l, r]$ with $`d(a_i)`$ (its number of divisors), and (2) output $`\sum_{i=l}^r a_i`$.

- **Hint 1 (Observation):** What happens when you apply $`x \mapsto d(x)`$ repeatedly to any $`x \le 10^6`$? Compute a few chains: $`720720 \to 240 \to 20 \to 6 \to 4 \to 3 \to 2 \to 2`$. Once $`a_i \le 2`$, $`d(a_i) = a_i`$ is a fixed point!
- **Hint 2 (Potential Function):** Define $`\Phi = \sum_{i=1}^n \text{steps}(a_i)`$, where $`\text{steps}(x)`$ is the number of $`d(\cdot)`$ applications needed to reach a fixed point ($`\le 6`$ for all $`x \le 10^6`$).
- **Hint 3 (Pruning Mechanism):** Maintain `max_val` on each segment tree node (or a DSU "next active index" pointer). Whenever a segment has `max_val <= 2`, return in $O(1)$ without recursing.
- **Hint 4 (Complexity Closure):** Every leaf visit strictly reduces $`\Phi`$ by $1$. Since $`\Phi(D_0) \le 6n`$ and $`\Phi \ge 0`$, the total number of leaf updates across **all** $q$ queries is at most $`6n`$, yielding $`O((n + q)\log n)`$ deterministic time!

---

## 3. Formal Theory & Proofs

### 3.1 Asymptotic Foundations & Recurrence Theorems

Source: [OI Wiki — Complexity](https://oi-wiki.org/basic/complexity/) and 陈丹琦 (2008).

#### A. Formal Asymptotic Definitions

For non-negative functions $`f(n), g(n)`$ on $`\mathbb{N}`$:

- **Big-O:** $`f(n) = O(g(n))`$ iff $`\exists c > 0, n_0 \in \mathbb{N}`$ such that $`0 \le f(n) \le c \cdot g(n)`$ for all $`n \ge n_0`$ (equivalently $`\limsup_{n \to \infty} f(n)/g(n) < \infty`$).
- **Big-Omega:** $`f(n) = \Omega(g(n))`$ iff $`\exists c > 0, n_0 \in \mathbb{N}`$ such that $`f(n) \ge c \cdot g(n) \ge 0`$ for all $`n \ge n_0`$.
- **Big-Theta:** $`f(n) = \Theta(g(n))`$ iff $`f(n) = O(g(n))`$ and $`f(n) = \Omega(g(n))`$.
- **Little-o / Little-omega:** $`f(n) = o(g(n))`$ iff $`\lim_{n \to \infty} f(n)/g(n) = 0`$; $`f(n) = \omega(g(n))`$ iff $`\lim_{n \to \infty} f(n)/g(n) = \infty`$.

Standard asymptotic growth hierarchy:

```math
1 \prec \alpha(n) \prec \log^* n \prec \log\log n \prec \log n \prec \log^k n \prec n^\varepsilon \prec \sqrt{n} \prec n \prec n \log n \prec n^2 \prec 2^n \prec n! \prec n^n
```

#### B. The Master Theorem (主定理)

For divide-and-conquer recurrences with equal-sized subproblems:

```math
T(n) = a T\!\left(\frac{n}{b}\right) + f(n), \qquad a \ge 1,\; b > 1
```

Let the critical exponent be $`c_{\text{crit}} = \log_b a`$. Expanding the recursion tree of depth $`L = \log_b n`$ yields total work $`T(n) = \Theta(n^{c_{\text{crit}}}) + \sum_{j=0}^{L-1} a^j f(n / b^j)`$, which partitions into three regimes:

1. **Case 1 (Leaf-Dominated):** If $`f(n) = O(n^{c_{\text{crit}} - \varepsilon})`$ for some constant $`\varepsilon > 0`$, the geometric sum is dominated by the leaves: $`T(n) = \Theta(n^{\log_b a})`$.
2. **Case 2 (Balanced — Polylogarithmic Extension):** If $`f(n) = \Theta(n^{c_{\text{crit}}} \log^k n)`$ for some constant $k$, then:

```math
T(n) = \begin{cases}
\Theta\!\left(n^{\log_b a} \log^{k+1} n\right), & k > -1 \\
\Theta\!\left(n^{\log_b a} \log\log n\right), & k = -1 \\
\Theta\!\left(n^{\log_b a}\right), & k < -1
\end{cases}
```

3. **Case 3 (Root-Dominated):** If $`f(n) = \Omega(n^{c_{\text{crit}} + \varepsilon})`$ for some $`\varepsilon > 0`$ **and** the **regularity condition** $`a f(n/b) \le c f(n)`$ holds for some constant $c < 1$ and sufficiently large $n$, then $`T(n) = \Theta(f(n))`$.

> **Application — CDQ Divide and Conquer (陈丹琦, 2008, 《从《Cash》谈一类分治算法的应用》):** Splitting $n$ time-ordered operations at `mid`, recursing on `[l, mid]` and `[mid+1, r]`, and computing cross-contributions in $`O(n \log n)`$ gives:
>
> ```math
> T(n) = 2 T\!\left(\frac{n}{2}\right) + O(n \log n)
> ```
>
> Here $`a = 2, b = 2, c_{\text{crit}} = 1, k = 1`$, so Case 2 immediately proves $`T(n) = O(n \log^2 n)`$—replacing dynamic balanced BSTs at the cost of one extra $`\log n`$ factor.

#### C. Akra-Bazzi Theorem (Unequal-Split Recurrences)

When subproblems have unequal sizes, the Master Theorem fails. For:

```math
T(x) = g(x) + \sum_{i=1}^{k} a_i T(b_i x + h_i(x)), \qquad a_i > 0,\; 0 < b_i < 1,\; |h_i(x)| = O\!\left(\frac{x}{\log^2 x}\right)
```

let $p$ be the unique real solution of:

```math
\sum_{i=1}^{k} a_i b_i^p = 1
```

Then:

```math
T(x) = \Theta\!\left(x^p \left(1 + \int_1^x \frac{g(u)}{u^{p+1}}\,du\right)\right)
```

- **Worked Proof 1 (Median-of-Medians Selection):** $`T(n) = T(n/5) + T(7n/10) + \Theta(n)`$. Since $`1/5 + 7/10 = 9/10 < 1`$, the unique root satisfies $p < 1$. Integrating $`g(u) = \Theta(u)`$ yields $`\int_1^x u^{-p}\,du = \Theta(x^{1-p})`$, so $`T(x) = \Theta(x^p \cdot x^{1-p}) = \Theta(x)`$.
- **Worked Proof 2 (Unbalanced 1/3 vs 2/3 Quicksort):** $`(1/3)^p + (2/3)^p = 1 \implies p = 1`$. Integrating gives $`\int_1^x \frac{u}{u^2}\,du = \ln x`$, so $`T(x) = \Theta(x \log x)`$ (not $O(x)$!).

#### D. Substitution Method & Variable Transformation

- **Subtracting a Lower-Order Term:** To prove $`T(n) = 2T(\lfloor n/2 \rfloor) + 1 = O(n)`$ by induction, guessing $`T(n) \le cn`$ fails because $`2c(n/2) + 1 = cn + 1 > cn`$. Strengthening the induction hypothesis to $`T(n) \le cn - d`$ gives $`2(cn/2 - d) + 1 = cn - 2d + 1 \le cn - d`$ for any $`d \ge 1`$.
- **Change of Variables:** For $`T(n) = 2T(\sqrt{n}) + \log_2 n`$, substitute $`m = \log_2 n`$ ($`n = 2^m`$) and $`S(m) = T(2^m)`$:

```math
S(m) = 2S\!\left(\frac{m}{2}\right) + m \implies S(m) = \Theta(m \log m) \implies T(n) = \Theta(\log n \log\log n)
```

---

### 3.2 Amortized & Potential Analysis

Source: [OI Wiki — Amortized Complexity](https://oi-wiki.org/basic/amortized-complexity/), [DSU Complexity](https://oi-wiki.org/ds/dsu-complexity/), [Splay](https://oi-wiki.org/ds/splay/), [ODT](https://oi-wiki.org/ds/odt/), and Chinese National Team Papers.

Amortized analysis proves a **deterministic worst-case** bound over *any* sequence of $m$ operations (zero randomness involved).

#### A. The Potential Method (Telescoping Sum Theorem)

Let $`D_0, D_1, \dots, D_m`$ be the sequence of data structure states with actual operation costs $`c_1, \dots, c_m`$. Choose a potential function $`\Phi: \mathcal{S} \to \mathbb{R}`$ and define the amortized cost of operation $i$ as:

```math
\hat{c}_i = c_i + \Phi(D_i) - \Phi(D_{i-1})
```

Summing from $i = 1$ to $m$ telescopes:

```math
\sum_{i=1}^{m} c_i = \sum_{i=1}^{m} \hat{c}_i + \Phi(D_0) - \Phi(D_m)
```

Whenever $`\Phi(D_m) \ge \Phi(D_0)`$ (typically ensured by $`\Phi(D_0) = 0`$ and $`\Phi(D_i) \ge 0`$ for all $i$), we obtain the deterministic upper bound $`\sum_{i=1}^m c_i \le \sum_{i=1}^m \hat{c}_i`$.

#### B. Disjoint Set Union: Tarjan-Seidel $`O(m \alpha(n))`$ Proof

Define the Ackermann function $`A_0(j) = j + 1`$ and $`A_k(j) = A_{k-1}^{(j+1)}(j)`$, and the inverse Ackermann function $`\alpha(n) = \min\{k \ge 1 : A_k(1) \ge n\}`$ (so $`\alpha(n) \le 4`$ for all $`n \le 2^{65536}`$).

With **Union by Rank + Path Compression**, every node $x$ has rank $`r(x)`$ with $`r(p(x)) > r(x)`$ strictly increasing along parent pointers. For every non-root node $x$ with $`r(x) \ge 1`$, define:

```math
\text{level}(x) = \max\{k \ge 0 : r(p(x)) \ge A_k(r(x))\}, \qquad \text{iter}(x) = \max\{i \ge 1 : r(p(x)) \ge A_{\text{level}(x)}^{(i)}(r(x))\}
```

Assign each node potential:

```math
\phi(x) = \begin{cases}
\alpha(n) \cdot r(x), & \text{if } x \text{ is a root or } r(x) = 0 \\
(\alpha(n) - \text{level}(x)) \cdot r(x) - \text{iter}(x), & \text{otherwise}
\end{cases}
```

and total potential $`\Phi = \sum_{x=1}^n \phi(x) \ge 0`$.

- **Union Cost:** Linking root $x$ under root $y$ only increases the potential of $y$ (if $`r(y)`$ increments by $1$, $`\Delta \Phi \le \alpha(n)`$), so amortized union cost is $`O(\alpha(n))`$.
- **Find Cost:** Along a compressed find-path of length $`\ell`$, partition nodes into those that are the *last* node of their `level` on the path (at most $`\alpha(n) + 1`$ such nodes) and all remaining nodes. For any non-last node $x$ with ancestor $y$ of the same level $k$:
  - $`r(p(x)) \ge A_k^{(\text{iter}(x))}(r(x))`$ and $`r(p(y)) \ge A_k(r(y)) \ge A_k(r(p(x)))`$, so after path compression sets $`p'(x)`$ to the root, $`r(p'(x)) \ge A_k^{(\text{iter}(x)+1)}(r(x))`$.
  - Thus either `iter(x)` increases by at least $1$ (dropping $`\phi(x)`$ by $1$), or `iter(x)` reaches $`r(x) + 1`$, which forces `level(x)` to increase by at least $1$ (dropping $`\phi(x)`$ by at least $1$).
- Therefore, every step beyond the $`\alpha(n) + 1`$ level-last nodes is paid for by a $`-1`$ drop in $`\Phi`$, proving total time $`O(m \alpha(n))`$. *(Without union by rank, path compression alone degrades to $`O(m \log_{1+m/n} n)`$ amortized.)*

#### C. Splay Tree Access Lemma (Sleator-Tarjan 1985 & 董炜隽 2018)

Let $`s(x)`$ be the subtree size of $x$, $`r(x) = \lfloor \log_2 s(x) \rfloor`$, and $`\Phi(T) = \sum_{x \in T} r(x)`$. Using the concavity of $`\log_2`$: for positive reals $`a + b \le c`$, AM-GM yields $`ab \le (c/2)^2`$, hence:

```math
\log_2 a + \log_2 b \le 2 \log_2 c - 2
```

In a **Zig-Zig** rotation (lifting $x$ past parent $p$ and grandparent $g$), only $`r(x), r(p), r(g)`$ change, with $`r'(x) = r(g)`$, $`r'(p) \le r'(x)`$, and $`s(x) + s'(g) \le s'(x)`$. Applying the concavity inequality to $`a = s(x), b = s'(g), c = s'(x)`$ gives $`r(x) + r'(g) \le 2r'(x) - 2`$. The actual rotation cost of $2$ is **exactly canceled** by the $-2$ term:

```math
\hat{c}_{\text{zig-zig}} = 2 + (r'(x) + r'(p) + r'(g)) - (r(x) + r(p) + r(g)) \le 3(r'(x) - r(x))
```

A similar cancellation holds for **Zig-Zag**, while **Zig** (occurring at most once) satisfies $`\hat{c}_{\text{zig}} \le 1 + 3(r'(x) - r(x))`$. Summing along the entire splay path to root $t$ telescopes to:

```math
\hat{c}_{\text{splay}}(x) \le 3(r(t) - r(x)) + 1 = O(\log n)
```

In 《浅谈Splay与Treap的性质及其应用》 (IOI 2018 中国国家集训队论文集), **董炜隽 (2018)** contrasts this deterministic amortized potential proof with the **Treap**, whose $`O(\log n)`$ bound is *expected* via linearity of expectation (Section 3.5).

#### D. Color-Segment Amortization / ODT (颜色段均摊)

Maintain maximal monochromatic intervals in a `std::set`, with potential $`\Phi`$ equal to the number of intervals. Each `assign(l, r, v)` splits at most $2$ boundary intervals ($`\Delta\Phi \le +2`$), deletes $k$ interior intervals ($`\Delta\Phi = -k`$, paying for $`O(k \log n)`$ deletions), and inserts $1$ interval. Thus **range-assign-only** sequences run in deterministic $`O((n + q)\log n)`$. *(Warning: adding non-collapsing queries like range-add breaks the potential bound on adversarial inputs, leaving ODT valid only on uniformly random data where expected time is $`O(q \log\log n)`$.)*

#### E. Chinese National Team Paper Potential Breakthroughs

1. **Segment Tree Beats — 吉如一 (2016), 《区间最值操作与历史最值问题》 (IOI 2016 国家集训队论文集):**
   - Operation: range `chmin(l, r, v)` setting $`a_i \leftarrow \min(a_i, v)`$. Each node stores maximum `mx`, strict second maximum `se`, and count `cnt` of `mx`.
   - Pruning rule: if `v >= mx`, return; if `se < v < mx`, update `sum -= cnt * (mx - v)` and set `mx = v` lazily in $O(1)$; otherwise (`v <= se`), recurse into both children.
   - **Tag-Class Potential Proof (`chmin` only):** Define $`\Phi`$ as the number of distinct maximum-value tag classes across tree nodes (equivalently $`\sum_u \mathbf{1}[\max(u) \neq \max(\text{parent}(u))]`$). Each `chmin` call splits at most $`O(\log n)`$ boundary nodes (increasing $`\Phi`$ by $`O(\log n)`$), while every forced recursion (`v <= se`) merges at least two distinct tag classes inside the subtree, decreasing $`\Phi`$ by at least $1$. Total complexity: $`O((n + m)\log n)`$.
   - **Depth-Weighted Potential (`chmin` + range add):** Range add can split tag classes at $`O(\log n)`$ boundary nodes at depth up to $`\log n`$. Weighting potential by node depth $`\Phi = \sum_u \text{depth}(u) \cdot \mathbf{1}[\max(u) \neq \max(\text{parent}(u))]`$ proves $`O((n + m)\log^2 n)`$ amortized time.

2. **Kinetic Tournament Tree (KTT) — 李白天 (2020), 《浅谈函数最值的动态维护》 (IOI 2020 国家集训队论文集):**
   - Connects dynamic function-envelope maintenance to **Davenport-Schinzel sequences** $`\lambda_s(n)`$ (the maximum pieces of the upper envelope of $n$ functions intersecting pairwise at most $s$ times: $`\lambda_1(n) = n`$, $`\lambda_2(n) = 2n - 1`$, $`\lambda_3(n) = \Theta(n\alpha(n))`$).
   - For linear functions $`k_i x + b_i`$ under monotone global $x$-increments, KTT defines node potential as the number of slope-order inversions inside the tournament tree; every "defeat" (meltdown) swaps a steeper line upward and strictly reduces potential, yielding $`O((n + q)\log^2 n)`$ amortized time (or $`O(n \log^3 n)`$ with range updates).

3. **Online Suffix Tree Construction — 代晨昕 (2021), 《后缀树的构建》 (IOI 2021 国家集训队论文集, §4.3):**
   - Proves that Ukkonen's online suffix tree construction runs in amortized $O(n)$ time despite $O(n)$ worst-case single-character extension loops by defining potential $`\Phi`$ on the active-node depth / suffix-link pointer position: each suffix-link traversal strictly decreases active depth by at least $1$, while each character append increases it by at most $1$.

---

### 3.3 Number-Theoretic Sums & Bounds

Source: [OI Wiki — Sqrt Decomposition (Number Theory)](https://oi-wiki.org/math/number-theory/sqrt-decomposition/) and [OI Wiki — Sieve](https://oi-wiki.org/math/number-theory/sieve/).

#### A. Harmonic Series & Multiples Loops

```math
H_n = \sum_{k=1}^{n} \frac{1}{k} = \ln n + \gamma + O\!\left(\frac{1}{n}\right), \qquad \gamma \approx 0.5772156649
```

**Proof sketch (Integral Comparison):** Since $`f(x) = 1/x`$ is strictly decreasing on $`[1, \infty)`$, comparing Riemann sums gives $`\ln(n+1) < H_n < 1 + \ln n`$.

- **Immediate Corollary:** Iterating over all multiples $`j = i, 2i, \dots \le n`$ for every $`1 \le i \le n`$ executes $`\sum_{i=1}^n \lfloor n/i \rfloor \le n H_n = \Theta(n \log n)`$ iterations.

#### B. Mertens' Second Theorem & Sieves

```math
\sum_{p \le n,\; p \text{ prime}} \frac{1}{p} = \ln\ln n + M + O\!\left(\frac{1}{\ln n}\right), \qquad M \approx 0.261497
```

- **Sieve of Eratosthenes:** Marks $`\sum_{p \le n} \lfloor n/p \rfloor = \Theta(n \log\log n)`$ entries. *(Stopping the outer loop at $`\sqrt{n}`$ only reduces the constant factor; the asymptotic bound remains $`\Theta(n \log\log n)`$.)*
- **Euler's Linear Sieve:** Visits each composite $x$ **exactly once** via its smallest prime factor, achieving strict $O(n)$.

#### C. Floor-Division Blocking (整除分块): The $`2\sqrt{n}`$ Lemma

**Theorem:** The set $`Q(n) = \{\lfloor n / i \rfloor : 1 \le i \le n\}`$ has size at most $`2\lfloor \sqrt{n} \rfloor`$.

- **Proof:** Partition $`i \in [1, n]`$ at $`s = \lfloor \sqrt{n} \rfloor`$:
  1. For $`1 \le i \le s`$, there are at most $s$ distinct inputs $i$, producing at most $s$ distinct quotients.
  2. For $`i > s`$, we have $`\lfloor n / i \rfloor \le \lfloor n / (s + 1) \rfloor \le s`$, so the integer quotient lies in $`\{1, 2, \dots, s\}`$, yielding at most $s$ distinct values.
  Total distinct quotients $`\le 2s = 2\lfloor \sqrt{n} \rfloor`$.
- **Block Right Endpoint:** Given left endpoint $`l \le n`$ with quotient $`q = \lfloor n / l \rfloor`$, the largest $r$ satisfying $`\lfloor n / r \rfloor = q`$ is $`r = \lfloor n / q \rfloor`$.
- **Multi-Dimensional Extension:** For $`(\lfloor n/i \rfloor, \lfloor m/i \rfloor)`$, stepping $`r = \min(\lfloor n / \lfloor n/l \rfloor \rfloor, \lfloor m / \lfloor m/l \rfloor \rfloor)`$ produces at most $`2(\sqrt{n} + \sqrt{m})`$ blocks.

#### D. Divisor Function $`d(n)`$ Bounds

- **Average Order:** $`\frac{1}{n} \sum_{k=1}^n d(k) = \ln n + (2\gamma - 1) + O(n^{-1/2})`$.
- **Worst-Case Upper Bound:** $`d(n) = O(n^\varepsilon)`$ for every $`\varepsilon > 0`$; practically bounded by highly composite numbers: $`\max_{n \le 10^6} d(n) = 240`$, $`\max_{n \le 10^9} d(n) = 1344`$, $`\max_{n \le 10^{18}} d(n) = 103680`$ (often approximated as $`O(n^{1/3})`$).

---

### 3.4 Structural & Combinatorial Counting Proofs

Source: [OI Wiki — DSU on Tree](https://oi-wiki.org/graph/dsu-on-tree/) and [OI Wiki — Block Decomposition](https://oi-wiki.org/ds/block/).

#### A. Small-to-Large Merging & DSU on Tree (Doubling Lemma)

When merging two sets $A, B$ by inserting every element of the smaller set into the larger set:
- Every moved element $x$ transitions from a set of size $s$ into a set of size $`\ge 2s`$.
- Since the final merged size is at most $n$, $x$ can be moved at most $`\lfloor \log_2 n \rfloor`$ times.
- Total element insertions across all merges: $`\le n \log_2 n`$, giving $`O(n \log n)`$ with $O(1)$ per-element insertion (or $`O(n \log^2 n)`$ with `std::set` / `std::map`).

In **DSU on Tree**, designating the child with maximum subtree size as the **heavy child** ensures every light edge $(u, v)$ satisfies $`2 \cdot \text{sz}(v) \le \text{sz}(u)`$. Any root-to-leaf path crosses at most $`\lfloor \log_2 n \rfloor`$ light edges, so every vertex is brute-force added at most $`\lfloor \log_2 n \rfloor + 1`$ times ($`O(n \log n)`$ total).

#### B. Tree Knapsack: Exact $`O(n^2)`$ and Capped $`O(nk)`$ Proofs

Merging child DP tables `dp[u]` (current accumulated size $`\text{sz}_{\text{acc}}(u)`$) and `dp[v]` (size $`\text{sz}(v)`$) looks cubic because of three nested loops.

**1. Uncapped Proof ($`O(n^2)`$):**
Each inner-loop iteration corresponds bijectively to an unordered pair of vertices $(x, y)$ where $x$ lies in the already-merged subtrees of $u$ and $y$ lies in the subtree of $v$. Their **unique Lowest Common Ancestor (LCA)** is $u$. Because every unordered pair in the tree has exactly one LCA:

```math
\sum_{u=1}^{n} \sum_{v \in \text{ch}(u)} \text{sz}_{\text{acc}}(u) \cdot \text{sz}(v) = \binom{n}{2} = \frac{n(n-1)}{2} = O(n^2)
```

**2. Capped-Capacity Proof ($`O(nk)`$ when capacity is capped at $k$):**
Strictly cap the inner loops at `min(sz_acc, k)` and `min(sz_v, k)`, and update `sz_acc += sz_v` **after** the merge loop. Partition every merge $(A, B)$ into three cases:

1. **Both $`|A| \ge k`$ and $`|B| \ge k`$:** At most $`\lfloor n/k \rfloor`$ disjoint subtrees can reach size $`\ge k`$. Merging them forms a binary tree with at most $`n/k - 1`$ internal merges, each costing $`k^2`$, for total work $`O((n/k) \cdot k^2) = O(nk)`$.
2. **One side $`\ge k`$, the other $< k$:** Suppose $`|A| \ge k`$ and $`|B| < k`$. The small side $B$ is absorbed into a large component ($`\ge k`$) and can **never** act as a small side again! Thus $`\sum |B| \le n`$, and total work across all such merges is $`O(k \sum |B|) = O(nk)`$.
3. **Both $`|A| < k`$ and $`|B| < k`$:**
   - If $`|A| + |B| \ge k`$, this creates a new component of size $`\ge k`$, which happens at most $`n/k`$ times, costing $`O((n/k) \cdot k^2) = O(nk)`$.
   - If $`|A| + |B| < k`$, charge each iteration to its unique LCA pair $(x, y)$. In a DFS-order linearization, both $x$ and $y$ lie inside a single contiguous block of size $< k$, so each vertex $x$ can pair with at most $k - 1$ earlier vertices in such merges, giving at most $`n(k - 1) = O(nk)`$ iterations total.

Summing all three cases proves strict $O(nk)$ worst-case time.

#### C. AM-GM Balancing & Distinct-Sum $`\sqrt{2S}`$ Lemma

- **AM-GM Balancing:** For $`T(B) = A \cdot B + C / B`$ ($`A, C > 0`$), AM-GM gives $`T(B) \ge 2\sqrt{AC}`$, achieved at $`B^* = \sqrt{C/A}`$.
- **Distinct-Sum Lemma:** If positive integers $`s_1, \dots, s_m`$ satisfy $`\sum_{i=1}^m s_i = S`$, then the number of **distinct** values among $`\{s_i\}`$ is at most $`\lfloor \sqrt{2S} \rfloor`$.
  - *Proof:* If there are $d$ distinct positive integers, their sum is at least $`1 + 2 + \dots + d = \frac{d(d+1)}{2} \le S \implies d < \sqrt{2S}`$.
  - *Applications:* Dictionary string matching across total length $S$ (at most $`\sqrt{2S}`$ distinct lengths), subset-sum knapsack with total weight $S$ (grouping duplicates + binary splitting yields $`O(S\sqrt{S})`$ or bitset $`O(S\sqrt{S}/w)`$).

#### D. Undirected Triangle Enumeration: $`O(m\sqrt{m})`$ Degree Orientation Proof

Orient every undirected edge $(u, v)$ from the lower-degree endpoint to the higher-degree endpoint (breaking ties by smaller vertex ID). The resulting graph is a DAG.

**Claim:** Every vertex $u$ has out-degree $`\text{deg}^+(u) \le \sqrt{2m}`$.

- **Proof by Contradiction:** Suppose $`\text{deg}^+(u) > \sqrt{2m}`$. Since every out-neighbor $v$ of $u$ satisfies $`\deg(v) \ge \deg(u) \ge \text{deg}^+(u) > \sqrt{2m}`$, summing degrees over all out-neighbors of $u$ gives:

```math
2m = \sum_{w \in V} \deg(w) \ge \sum_{v \in N^+(u)} \deg(v) > \sqrt{2m} \cdot \sqrt{2m} = 2m
```

Contradiction! Hence $`\text{deg}^+(u) \le \sqrt{2m}`$ for every vertex $u$.

Iterating over every directed edge $(u, v)$ and every out-neighbor $`w \in N^+(v)`$ to check whether $(u, w)$ exists visits each 3-cycle **exactly once** in total time:

```math
\sum_{(u, v) \in E} \text{deg}^+(v) \le \sum_{(u, v) \in E} \sqrt{2m} = m\sqrt{2m} = O(m\sqrt{m})
```

---

### 3.5 Probabilistic & Randomized Complexity Analysis

Source: [OI Wiki — Random Incremental](https://oi-wiki.org/geometry/random-incremental/), 董炜隽 (2018), 刘家骅 (2007), and 顾研 (2008).

#### A. Linearity of Expectation (Independence NOT Required!)

For **any** random variables $`X_1, \dots, X_n`$ (even strongly correlated ones):

```math
\mathbb{E}\!\left[\sum_{i=1}^{n} X_i\right] = \sum_{i=1}^{n} \mathbb{E}[X_i]
```

- **Randomized Quicksort / Treap Expected Depth (董炜隽, 2018):** Let $`X_{i, j} \in \{0, 1\}`$ indicate whether the $i$-th and $j$-th smallest elements ($i < j$) are compared in Quicksort (equivalently, whether $i$ is an ancestor of $j$ in a Treap). In a random permutation of priorities, $i$ and $j$ are compared iff either $i$ or $j$ has the minimum priority among $`\{i, i+1, \dots, j\}`$, which occurs with probability $`\frac{2}{j - i + 1}`$. By linearity of expectation:

```math
\mathbb{E}[\text{comparisons}] = \sum_{1 \le i < j \le n} \frac{2}{j - i + 1} = \sum_{k=2}^{n} \frac{2(n - k + 1)}{k} = 2(n+1) H_n - 4n = \Theta(n \log n)
```

Similarly, for a single Treap node of rank $i$ (counting root depth as 1), $`\mathbb{E}[\text{depth}(i)] = \sum_{j=1}^{n} \frac{1}{|i - j| + 1} = H_i + H_{n-i+1} - 1 = O(\log n)`$.

#### B. Seidel's Backward Analysis — Welzl's $O(n)$ Minimum Enclosing Circle

As detailed in **刘家骅 (2007)** and **顾研 (2008)**, randomly permute the $n$ points $`p_1, \dots, p_n`$ and maintain the minimum enclosing circle $`C_i`$ of $`\{p_1, \dots, p_i\}`$.

- **Backward Question:** Conditioning on the *unordered* set $`S_i = \{p_1, \dots, p_i\}`$, each of the $i$ points is equally likely (probability $`1/i`$) to have been the last point $`p_i`$ inserted.
- Because $`C_i`$ is uniquely determined by at most **3** boundary points, removing $`p_i`$ shrinks the circle (i.e., $`p_i \notin C_{i-1}`$) only if $`p_i`$ is one of those $`\le 3`$ defining points, which happens with probability at most $`3 / i`$.
- Applying the exact same backward argument to the 2nd-level loop ($`2 / j`$ probability of updating the 2-point circle) and 3rd-level loop ($O(k)$):

```math
\mathbb{E}[T_2(i)] \le i + \sum_{j=1}^{i} \frac{2}{j} \cdot O(j) = O(i) \implies \mathbb{E}[T_1(n)] \le n + \sum_{i=1}^{n} \frac{3}{i} \cdot \mathbb{E}[T_2(i)] = O(n)
```

#### C. Concentration Inequalities & Las Vegas vs. Monte Carlo

- **Markov's Inequality:** For $`X \ge 0`$ and $a > 0$, $`\Pr[X \ge a] \le \mathbb{E}[X] / a`$.
- **Chernoff Bound (Multiplicative):** For independent $`X_i \in \{0, 1\}`$ with $`\mu = \mathbb{E}[\sum X_i]`$ and $`\delta > 0`$:

```math
\Pr\!\left[\sum X_i \ge (1 + \delta)\mu\right] \le \exp\!\left(-\frac{\delta^2 \mu}{2 + \delta}\right)
```

- **Las Vegas vs. Monte Carlo (刘家骅, 2007):** Las Vegas algorithms (Quicksort, Treap, Welzl) are *always correct* and have randomized runtime; Monte Carlo algorithms (Miller-Rabin, Freivalds' matrix check) have deterministic runtime and one-sided error $`\varepsilon`$, amplified exponentially to $`\varepsilon^k`$ over $k$ independent trials.

---

### 3.6 Information-Theoretic Lower Bounds

Source: [CP-Algorithms](https://cp-algorithms.com/) cross-check.

Any deterministic comparison-based sorting algorithm on $n$ distinct elements corresponds to a binary decision tree with at least $n!$ leaves (one per permutation). Its worst-case height is therefore at least $`\lceil \log_2(n!) \rceil`$. Applying **Stirling's approximation**:

```math
n! = \sqrt{2\pi n}\left(\frac{n}{e}\right)^n \left(1 + \Theta\!\left(\frac{1}{n}\right)\right) \implies \log_2(n!) = n \log_2 n - n \log_2 e + \Theta(\log n) = \Omega(n \log n)
```

This lower bound explains *why* $`O(n)`$ sorting (Counting Sort, Radix Sort) must step outside the comparison model by exploiting bounded integer keys.

---

## 4. Variants, Extensions & Constant-Factor Optimizations

### 4.1 Non-Uniform & Multi-Layer Block Sizing (徐明宽, 2017)

In 《非常规大小分块算法初探》 (IOI 2017 国家集训队论文集), **徐明宽 (2017)** shows that blindly setting block size $`B = \sqrt{n}`$ is often suboptimal when update cost, query cost, or operation counts ($n$ vs $q$) are asymmetric:

- **Asymmetric AM-GM:** If total cost is $`c_1 A \cdot B + c_2 C / B`$, the true optimum is $`B^* = \sqrt{\frac{c_2 C}{c_1 A}}`$. For example, if queries are $q$ and array size is $n$ with cost $`n B + q \cdot (n / B)`$, choosing $`B = \sqrt{q}`$ yields $`O(n\sqrt{q})`$, whereas $`B = \sqrt{n}`$ degrades to $`O(q\sqrt{n})`$ when $`q \gg n`$!
- **Three-Variable Balancing ($`n^{2/3}`$ Mo's Algorithm with Updates):** For Mo's algorithm with time dimension $t$, sorting by `(l / B, r / B, t)` yields cost $`O(n B + q B + \frac{n^2 q}{B^2})`$. Balancing $`q B = n^2 q / B^2`$ gives $`B = n^{2/3}`$ and total time $`O(n^{2/3} q + n^{5/3})`$ (for $n = q$, $`O(n^{5/3})`$).
- **Log-Imbalanced Sqrt ($`\sqrt{n \log n}`$):** When one side pays a $`\log n`$ factor (e.g., binary search or Fenwick tree inside blocks), balancing $`B \log n = n / B`$ yields $`B = \sqrt{n / \log n}`$ and total cost $`O(\sqrt{n \log n})`$ per operation (seen in CF 1039D).

### 4.2 Why Amortized Proofs Break Under Persistence & Rollback

A critical structural trap in competitive programming: **amortized complexity does NOT survive persistence or arbitrary rollback!**

- **Attack:** Suppose an adversary triggers an expensive $`O(n)`$ step (which is amortized $`O(\log n)`$ only because it destroys $`\Theta(n)`$ units of potential $`\Phi`$), then rolls back to the pre-operation state and repeats that single operation $q$ times. The telescoping sum $`\sum (\Phi(D_i) - \Phi(D_{i-1}))`$ no longer cancels—total time explodes to $`O(nq)`$.
- **Fixes:**
  - *DSU with Rollback:* Drop path compression (which is amortized) and keep **only Union by Size/Rank**, giving **worst-case** $`O(\log n)`$ per find/union and $O(1)$ rollback via a stack.
  - *Persistent BSTs:* Never make a Splay Tree persistent; use **FHQ-Treap** (expected $`O(\log n)`$ per operation without amortization) or **Weight-Balanced Trees** (worst-case $`O(\log n)`$).

### 4.3 `C++23` Constant-Factor & Cache-Locality Reality

1. **`std::swap` vs. Copy in Small-to-Large Merging:** In `C++11/23`, `std::swap(a, b)` on `std::vector`, `std::set`, and `std::map` is $O(1)$ (internal pointer swap). Writing `a = b` or forgetting `std::move` turns $O(1)$ into $`O(|b|)`$ and silently destroys the $`O(n \log n)`$ proof!
2. **Anti-Hash Tests on Codeforces:** `std::unordered_map` has $O(1)$ *expected* time only under a random hash function; GCC's default integer hash is the identity function, which Codeforces hacks force into $`O(n^2)`$ TLE. Always use a `splitmix64` custom hash seeded with `std::chrono::steady_clock::now()`.
3. **Cache Locality vs. Extra Log Factors:** On modern CPUs, a flat-array $`O(n\sqrt{n})`$ algorithm with sequential memory access frequently runs faster than a pointer-chasing $`O(n \log^2 n)`$ structure for $`n \le 2 \times 10^5`$.

---

## 5. Idiomatic Reference Implementation (`C++23`) & Pitfall Guardrails

The self-contained `C++23` suite below implements four proof-backed primitives directly targeting your weak tags (`segment trees`, `graphs`, `trees`, `math`) and includes a built-in stress-test harness verifying each against a brute-force oracle:

1. **Floor-Division Blocking (`sum_floor_quotients`)** — $`O(\sqrt{n})`$ with zero-division guard and `__int128` overflow safety.
2. **Capped Tree Knapsack (`tree_knapsack_nk`)** — exact $`O(nk)`$ with post-merge `sz[u] += sz[v]` invariant.
3. **Degree-Oriented Triangle Counting (`count_triangles_m_sqrt_m`)** — $`O(m\sqrt{m})`$ DAG orientation.
4. **Segment Tree Beats (`SegTreeBeatsChmin`)** — 吉如一 (2016) `chmin` + range sum in $`O((n+q)\log n)`$ amortized time.

```cpp
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <limits>
#include <numeric>
#include <random>
#include <utility>
#include <vector>

using i64 = long long;
using i128 = __int128_t;

// 1. Floor-Division Blocking: computes sum_{i=1..n} floor(n / i) in O(sqrt(n)).
// Proof: |{floor(n / i) : 1 <= i <= n}| <= 2 * floor(sqrt(n)).
i128 sum_floor_quotients(i64 n) {
    i128 ans = 0;
    for (i64 l = 1; l <= n;) {
        i64 q = n / l;        // q >= 1 since l <= n (guards against div-by-zero)
        i64 r = n / q;        // maximal r with floor(n / r) == q
        ans += static_cast<i128>(r - l + 1) * q;
        l = r + 1;
    }
    return ans;
}

// 2. Capped Tree Knapsack in exact O(n * k) time (LCA pair-counting + 3-case proof).
// Returns max total weight of a connected/rooted selection of size <= k (each node selected requires parent).
i64 tree_knapsack_nk(int n, int k, const std::vector<std::vector<int>>& adj,
                     const std::vector<i64>& val) {
    constexpr i64 NEG_INF = std::numeric_limits<i64>::lowest() / 4;
    std::vector<std::vector<i64>> dp(n + 1);
    std::vector<int> sz(n + 1, 0);

    auto dfs = [&](auto&& self, int u, int p) -> void {
        sz[u] = 1;
        dp[u].assign(2, NEG_INF);
        dp[u][0] = 0;
        dp[u][1] = val[u];

        for (int v : adj[u]) {
            if (v == p) continue;
            self(self, v, u);

            int lim_u = std::min(sz[u], k);
            int lim_v = std::min(sz[v], k);
            int new_lim = std::min(sz[u] + sz[v], k);
            std::vector<i64> nxt(new_lim + 1, NEG_INF);

            // CRITICAL INVARIANT: loop bounds use old sz[u] and sz[v] BEFORE updating sz[u] += sz[v]!
            for (int i = 1; i <= lim_u; ++i) {
                if (dp[u][i] == NEG_INF) continue;
                for (int j = 0; j <= lim_v && i + j <= k; ++j) {
                    if (dp[v][j] == NEG_INF) continue;
                    nxt[i + j] = std::max(nxt[i + j], dp[u][i] + dp[v][j]);
                }
            }
            nxt[0] = 0;
            dp[u] = std::move(nxt);
            sz[u] += sz[v];  // Update AFTER merge loop to preserve O(nk) bound
        }
    };

    dfs(dfs, 1, 0);
    i64 best = 0;
    for (i64 x : dp[1]) best = std::max(best, x);
    return best;
}

// 3. Undirected Triangle Enumeration in O(m * sqrt(m)) via degree-oriented DAG.
// Proof: orienting low-deg -> high-deg (tie by id) guarantees deg+(u) <= sqrt(2m).
i64 count_triangles_m_sqrt_m(int n, const std::vector<std::pair<int, int>>& edges) {
    std::vector<int> deg(n, 0);
    for (auto [u, v] : edges) {
        ++deg[u];
        ++deg[v];
    }
    std::vector<std::vector<int>> dag(n);
    for (auto [u, v] : edges) {
        if (deg[u] < deg[v] || (deg[u] == deg[v] && u < v)) {
            dag[u].push_back(v);
        } else {
            dag[v].push_back(u);
        }
    }
    std::vector<int> vis(n, -1);
    i64 triangles = 0;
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

// 4. Segment Tree Beats (Ji Ruyi, 2016): range chmin(l, r, v) + range sum in O((n + q) log n).
// Potential Phi = number of distinct max-value tag classes across tree nodes.
class SegTreeBeatsChmin {
    static constexpr i64 NEG_INF = std::numeric_limits<i64>::lowest() / 4;

    struct Node {
        i64 sum = 0;
        i64 mx = NEG_INF;   // maximum value in range
        i64 se = NEG_INF;   // STRICT second maximum (< mx)
        int cnt = 0;        // count of occurrences of mx
    };

    int n_;
    std::vector<Node> tr_;

    void pull(int u) {
        const Node& L = tr_[u << 1];
        const Node& R = tr_[u << 1 | 1];
        tr_[u].sum = L.sum + R.sum;
        if (L.mx == R.mx) {
            tr_[u].mx = L.mx;
            tr_[u].cnt = L.cnt + R.cnt;
            tr_[u].se = std::max(L.se, R.se);
        } else if (L.mx > R.mx) {
            tr_[u].mx = L.mx;
            tr_[u].cnt = L.cnt;
            tr_[u].se = std::max(L.se, R.mx);
        } else {
            tr_[u].mx = R.mx;
            tr_[u].cnt = R.cnt;
            tr_[u].se = std::max(L.mx, R.se);
        }
    }

    void apply_chmin(int u, i64 v) {
        if (v >= tr_[u].mx) return;
        // Precondition: v > tr_[u].se (strictly between se and mx)
        tr_[u].sum -= static_cast<i64>(tr_[u].cnt) * (tr_[u].mx - v);
        tr_[u].mx = v;
    }

    void push(int u) {
        apply_chmin(u << 1, tr_[u].mx);
        apply_chmin(u << 1 | 1, tr_[u].mx);
    }

    void build(int u, int l, int r, const std::vector<i64>& a) {
        if (l == r) {
            tr_[u] = {a[l], a[l], NEG_INF, 1};
            return;
        }
        int mid = l + (r - l) / 2;
        build(u << 1, l, mid, a);
        build(u << 1 | 1, mid + 1, r, a);
        pull(u);
    }

    void chmin(int u, int l, int r, int ql, int qr, i64 v) {
        if (ql > r || qr < l || v >= tr_[u].mx) return;
        if (ql <= l && r <= qr && v > tr_[u].se) {
            apply_chmin(u, v);
            return;
        }
        push(u);
        int mid = l + (r - l) / 2;
        chmin(u << 1, l, mid, ql, qr, v);
        chmin(u << 1 | 1, mid + 1, r, ql, qr, v);
        pull(u);
    }

    i64 query_sum(int u, int l, int r, int ql, int qr) {
        if (ql > r || qr < l) return 0;
        if (ql <= l && r <= qr) return tr_[u].sum;
        push(u);
        int mid = l + (r - l) / 2;
        return query_sum(u << 1, l, mid, ql, qr) +
               query_sum(u << 1 | 1, mid + 1, r, ql, qr);
    }

public:
    explicit SegTreeBeatsChmin(const std::vector<i64>& a)
        : n_(static_cast<int>(a.size()) - 1), tr_(4 * n_ + 4) {
        build(1, 1, n_, a);
    }

    void range_chmin(int l, int r, i64 v) { chmin(1, 1, n_, l, r, v); }
    i64 range_sum(int l, int r) { return query_sum(1, 1, n_, l, r); }
};

int main() {
    // 1. Verify Floor-Division Blocking against brute force
    for (i64 n : {1LL, 2LL, 17LL, 1000LL, 12345LL}) {
        i128 brute = 0;
        for (i64 i = 1; i <= n; ++i) brute += n / i;
        assert(sum_floor_quotients(n) == brute);
    }

    // 2. Verify Capped Tree Knapsack on a small tree (n = 6, k = 3)
    {
        int n = 6, k = 3;
        std::vector<std::vector<int>> adj(n + 1);
        auto add_edge = [&](int u, int v) {
            adj[u].push_back(v);
            adj[v].push_back(u);
        };
        add_edge(1, 2);
        add_edge(1, 3);
        add_edge(2, 4);
        add_edge(2, 5);
        add_edge(3, 6);
        std::vector<i64> val = {0, 5, -2, 4, 10, 8, 7};
        // Best rooted subset of size <= 3: {1, 3, 6} -> 5 + 4 + 7 = 16
        assert(tree_knapsack_nk(n, k, adj, val) == 16);
    }

    // 3. Verify Degree-Oriented Triangle Counting against O(n^3) oracle
    {
        int n = 12;
        std::mt19937 rng(42);
        std::vector<std::vector<int>> mat(n, std::vector<int>(n, 0));
        std::vector<std::pair<int, int>> edges;
        for (int u = 0; u < n; ++u) {
            for (int v = u + 1; v < n; ++v) {
                if (rng() % 2) {
                    mat[u][v] = mat[v][u] = 1;
                    edges.emplace_back(u, v);
                }
            }
        }
        i64 brute = 0;
        for (int i = 0; i < n; ++i)
            for (int j = i + 1; j < n; ++j)
                for (int k = j + 1; k < n; ++k)
                    if (mat[i][j] && mat[j][k] && mat[i][k]) ++brute;
        assert(count_triangles_m_sqrt_m(n, edges) == brute);
    }

    // 4. Stress-test Segment Tree Beats against brute force
    {
        std::mt19937_64 rng(20261204);
        int n = 80;
        std::vector<i64> a(n + 1);
        for (int i = 1; i <= n; ++i) a[i] = static_cast<i64>(rng() % 1000) - 200;
        SegTreeBeatsChmin seg(a);
        for (int step = 0; step < 500; ++step) {
            int l = static_cast<int>(rng() % n) + 1;
            int r = static_cast<int>(rng() % n) + 1;
            if (l > r) std::swap(l, r);
            if (rng() % 2) {
                i64 v = static_cast<i64>(rng() % 1000) - 200;
                seg.range_chmin(l, r, v);
                for (int i = l; i <= r; ++i) a[i] = std::min(a[i], v);
            } else {
                i64 brute = 0;
                for (int i = l; i <= r; ++i) brute += a[i];
                assert(seg.range_sum(l, r) == brute);
            }
        }
    }

    std::cout << "All 4 complexity-proof primitives verified successfully!\n";
    return 0;
}
```

### Pitfall & Invariant Guardrails (Tailored to `Raiden_Shougun`'s Verdict History)

Because your non-AC verdicts are dominated by **`WRONG_ANSWER` (52/126)** with occasional **`RUNTIME_ERROR` (4)** and **`TIME_LIMIT_EXCEEDED` (4)**, run this checklist before submitting any complexity-proof-based solution:

- **`WRONG_ANSWER` Guardrails (52 verdicts):**
  1. **Strict Second Maximum (`se < mx`):** In Segment Tree Beats, `se` MUST be strictly less than `mx` (when `L.mx == R.mx`, `se = max(L.se, R.se)`; never let `se == mx`, or `v > se` never triggers and the tree loops infinitely / miscomputes `sum`).
  2. **Tree Knapsack Update Order:** Never overwrite `dp[u]` in-place in ascending order or update `sz[u] += sz[v]` before the merge loop; both corrupt state transitions and break the $`O(nk)`$ proof.
  3. **64-bit / 128-bit Overflow:** Floor-division sums like $`\sum_{i=1}^n (n \bmod i)`$ reach $`O(n^2) \approx 10^{18}`$–$`10^{20}`$—use `__int128` for intermediate products before taking modulo.
  4. **Stress-Test First:** Before submitting a potential-based segment tree or tree knapsack, write a 20-line random brute-force checker (like `main()` above) on $`n \le 20`$ to catch missing `push()` or off-by-one boundary bugs.
- **`RUNTIME_ERROR` Guardrails (4 verdicts):**
  1. **Floor-Division Zero-Guard:** Always enforce `l <= n` (so `n / l >= 1`) before computing `r = n / (n / l)`; in multi-dimensional blocking with $`m < n`$, handle `m / l == 0` explicitly so you never divide by zero.
  2. **Edge Deduplication in Triangle Counting:** Parallel edges or self-loops break the simple-graph triangle count; sanitize input edges if the statement allows multigraphs.
- **`TIME_LIMIT_EXCEEDED` Guardrails (4 verdicts):**
  1. **Never Copy Containers in Small-to-Large:** Always use `if (a.size() < b.size()) std::swap(a, b);` ($O(1)$ pointer swap).
  2. **Avoid Unsalted `std::unordered_map`:** On Codeforces, replace it with `std::vector` + coordinate compression, or `std::unordered_map` with a `splitmix64` custom hash.
  3. **Fast I/O:** Always include `std::ios::sync_with_stdio(false); std::cin.tie(nullptr);` and avoid `std::endl`.

---

## 6. Curated Topic Problemset (Personalized Practice Ladder)

All **14 problems** below have been cross-checked against `data/cf_profile.json` (`solved_problem_ids`) with **zero overlap** (already-solved classics `438D`, `455D`, `484B`, `526F`, `997E` are strictly excluded).

### Tier 1: Foundational / Warm-up (Below Target Band — Lock In Proof Mechanics)

| Platform & Problem ID | Rating / Difficulty | Variant / Sub-Technique Tested | 1-Line Non-Spoiler Starting Hint |
| --- | --- | --- | --- |
| [Codeforces 1350B — Orac and Models](https://codeforces.com/problemset/problem/1350/B) | 1400 | Harmonic series $`\sum \lfloor n/i \rfloor = O(n\log n)`$ DP | Push DP transitions from index $i$ directly to all multiples $`2i, 3i, \dots \le n`$. |
| [Luogu P2261 — \[CQOI2007\] 余数求和](https://www.luogu.com.cn/problem/P2261) | 普及+/提高- (~1500) | Floor-division blocking $`2\sqrt{k}`$ | Rewrite $`k \bmod i = k - i \lfloor k / i \rfloor`$ and sum each constant-quotient block via arithmetic progression. |
| [Luogu P2014 — \[CTSC1997\] 选课](https://www.luogu.com.cn/problem/P2014) | 普及+/提高- (~1600) | Capped tree knapsack $O(nk)$ | Add a virtual root `0`, cap inner loops at `min(sz, k)`, and update `sz[u] += sz[v]` after merging. |

### Tier 2: Core Target Band (`1800–2000` & Immediate Weak-Tag Bridges)

| Platform & Problem ID | Rating / Difficulty | Variant / Sub-Technique Tested | 1-Line Non-Spoiler Starting Hint |
| --- | --- | --- | --- |
| [Codeforces 920F — SUM and REPLACE](https://codeforces.com/problemset/problem/920/F) | 1900 | Potential method on $`x \mapsto d(x)`$ + Segment Tree / DSU | Count how many times $`d(x)`$ can strictly decrease before hitting $`\le 2`$, and prune segments with `max <= 2`. |
| [Codeforces 1620E — Replace the Numbers](https://codeforces.com/problemset/problem/1620/E) | 1900 | Small-to-large merging $`O(q \log q)`$ (or reverse-time $O(q)$) | Maintain index lists per value and merge smaller into larger via $O(1)$ `std::swap` (or process queries backwards). |
| [Codeforces 1923E — Count Paths](https://codeforces.com/problemset/problem/1923/E) | 2000 | Small-to-large `std::map` merging on trees | Store active color counts per subtree, add cross-pairs while merging smaller map into larger, then reset `mp[color[u]] = 1`. |
| [Luogu P1989 — 【模板】无向图三元环计数](https://www.luogu.com.cn/problem/P1989) | 提高+/省选- (~2000) | Graph degree orientation $`O(m\sqrt{m})`$ | Orient every edge from lower degree to higher degree (tie by vertex ID) and timestamp out-neighbors of $u$. |
| [QOJ #905 — 三元环枚举 (Triangle Enumeration)](https://qoj.ac/problem/905) | ICPC / Olympiad (~2100) | Degree-oriented DAG arboricity bound | Reuse the $`\text{deg}^+(v) \le \sqrt{2m}`$ orientation to visit every 3-cycle once with zero duplicate work. |

### Tier 3: Stretch / Olympiad-Level (Above Target Band — National Team & Master Benchmarks)

| Platform & Problem ID | Rating / Difficulty | Variant / Sub-Technique Tested | 1-Line Non-Spoiler Starting Hint |
| --- | --- | --- | --- |
| [Codeforces 1207F — Remainder Problem](https://codeforces.com/problemset/problem/1207/F) | 2100 | AM-GM threshold balancing $`B = \sqrt{V}`$ | Maintain precomputed residue sums for all moduli $`x \le B`$ and brute-force jump by $+x$ for $`x > B`$. |
| [Codeforces 815C — Karen and Supermarket](https://codeforces.com/problemset/problem/815/C) | 2200 | Tree knapsack $`O(n^2)`$ exact LCA pair counting | Keep two DP arrays per node (coupon used vs. unused) and rely on exact `sz[u]` loop bounds for $`n \le 5000`$. |
| [Codeforces 600E — Lomsat gelral](https://codeforces.com/problemset/problem/600/E) | 2300 | DSU on Tree (heavy-light light-edge counting) | Recurse into light children first (clearing state), keep the heavy child's frequency array, then re-add light subtrees. |
| [Luogu P1742 — 最小圆覆盖](https://www.luogu.com.cn/problem/P1742) | 省选/NOI- (~2300) | Seidel's backward analysis ($O(n)$ expected) | Randomly shuffle all points first; whenever $`p_i`$ falls outside the current circle, rebuild with $`p_i`$ fixed on the boundary. |
| [Luogu P6242 — 【模板】线段树 3](https://www.luogu.com.cn/problem/P6242) | 省选/NOI- (~2600) | Segment Tree Beats depth-weighted potential (吉如一, 2016) | Separate lazy tags for maximum vs. non-maximum values and track historical-max add tags alongside `mx`, `se`, `cnt`. |
| [Codeforces 1039D — You Are Given a Tree](https://codeforces.com/problemset/problem/1039/D) | 2800 | Sqrt-log balancing $`O(n\sqrt{n\log n})`$ + monotonic answer blocks | Compute answers directly for $`k \le B`$, and for $`k > B`$ notice the answer is at most $`n/B`$ so binary-search each value's interval. |

---

## 7. Primary Source Citations

### 7.1 OI Wiki (`https://oi-wiki.org/`)

1. OI Wiki — Complexity, Asymptotics, Master Theorem & Akra-Bazzi: <https://oi-wiki.org/basic/complexity/>
2. OI Wiki — Amortized Complexity (Aggregate, Accounting, Potential): <https://oi-wiki.org/basic/amortized-complexity/>
3. OI Wiki — Disjoint Set Union Complexity (Tarjan-Seidel Ackermann Proof): <https://oi-wiki.org/ds/dsu-complexity/>
4. OI Wiki — Splay Tree (Sleator-Tarjan Access Lemma): <https://oi-wiki.org/ds/splay/>
5. OI Wiki — Color-Segment Amortization / ODT (颜色段均摊): <https://oi-wiki.org/ds/odt/>
6. OI Wiki — Number-Theoretic Floor-Division Blocking (数论分块): <https://oi-wiki.org/math/number-theory/sqrt-decomposition/>
7. OI Wiki — Prime Sieves & Mertens' Bound (筛法): <https://oi-wiki.org/math/number-theory/sieve/>
8. OI Wiki — DSU on Tree / Small-to-Large Merging (树上启发式合并): <https://oi-wiki.org/graph/dsu-on-tree/>
9. OI Wiki — Block / Sqrt Decomposition (分块思想): <https://oi-wiki.org/ds/block/>
10. OI Wiki — Random Incremental Method & Seidel's Backward Analysis (随机增量法): <https://oi-wiki.org/geometry/random-incremental/>

### 7.2 Chinese National Team Papers (国家集训队论文 / NOI & IOI China)

1. **吉如一 (2016)**, 《区间最值操作与历史最值问题》, *IOI 2016 中国国家集训队论文集*.
2. **李白天 (2020)**, 《浅谈函数最值的动态维护》, *IOI 2020 中国国家集训队论文集*.
3. **陈丹琦 (2008)**, 《从《Cash》谈一类分治算法的应用》, *2008 年国家集训队作业*.
4. **董炜隽 (2018)**, 《浅谈Splay与Treap的性质及其应用》, *IOI 2018 中国国家集训队论文集*.
5. **代晨昕 (2021)**, 《后缀树的构建》 (§4.3 算法时间复杂度证明), *IOI 2021 中国国家集训队论文集*.
6. **徐明宽 (2017)**, 《非常规大小分块算法初探》, *IOI 2017 中国国家集训队论文集*.
7. **刘家骅 (2007)**, 《浅谈随机化在信息学竞赛中的应用》, *2007 年国家集训队论文集*.
8. **顾研 (2008)**, 《浅谈随机化思想在几何问题中的应用》, *2008 年国家集训队论文集*.

### 7.3 Codeforces, Luogu & QOJ Problem References

- Codeforces: [1350B](https://codeforces.com/problemset/problem/1350/B), [920F](https://codeforces.com/problemset/problem/920/F), [1620E](https://codeforces.com/problemset/problem/1620/E), [1923E](https://codeforces.com/problemset/problem/1923/E), [1207F](https://codeforces.com/problemset/problem/1207/F), [815C](https://codeforces.com/problemset/problem/815/C), [600E](https://codeforces.com/problemset/problem/600/E), [1039D](https://codeforces.com/problemset/problem/1039/D)
- Luogu: [P2261](https://www.luogu.com.cn/problem/P2261), [P2014](https://www.luogu.com.cn/problem/P2014), [P1989](https://www.luogu.com.cn/problem/P1989), [P1742](https://www.luogu.com.cn/problem/P1742), [P6242](https://www.luogu.com.cn/problem/P6242)
- QOJ: [#905](https://qoj.ac/problem/905)

### 7.4 International Cross-Checks & Research Companion

- CP-Algorithms — Sieve of Eratosthenes: <https://cp-algorithms.com/algebra/sieve-of-eratosthenes.html>
- CP-Algorithms — Disjoint Set Union: <https://cp-algorithms.com/data_structures/disjoint_set_union.html>
- USACO Guide — Merging (Small-to-Large): <https://usaco.guide/plat/merging>
- Repository Research Notes: [docs/research/complexity-proof-mathematics.md](../research/complexity-proof-mathematics.md)
