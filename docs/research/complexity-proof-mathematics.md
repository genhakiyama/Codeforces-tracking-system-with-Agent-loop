# Primary Source Research Notes: Mathematics for Proving Algorithm Complexity (算法复杂度证明的数学基础)

- **Compiled (UTC):** 2026-12-04
- **Target Topic:** Mathematics — Fundamental Mathematical Tools for Proving Algorithm Complexity (渐近分析 / 递推与主定理 / 均摊与势能分析 / 组合计数与不等式放缩 / 数论和式 / 概率与期望分析 / 信息论下界)
- **Account Calibration:** `Raiden_Shougun` (Rating 1764, Expert; Recommended Practice Band 1800–2000; Preferred Language `C++23`; dominant non-AC verdicts: `WRONG_ANSWER` 52/126, `RUNTIME_ERROR` 4/126, `TIME_LIMIT_EXCEEDED` 4/126; already-solved complexity-proof classics `438D`, `455D`, `484B`, `526F`, `997E` explicitly excluded from recommendations)
- **Source Priority Order (`SPEC.md` §2.3):**
  1. OI Wiki (`https://oi-wiki.org/`)
  2. Chinese National Team Papers (国家集训队论文 / NOI & IOI China National Team Papers)
  3. Official Codeforces API & Editorials (`https://codeforces.com/apiHelp`, `https://codeforces.com/problemset`), Luogu (`https://www.luogu.com.cn/`), and QOJ (`https://qoj.ac/`)
  4. International Cross-Checks (CP-Algorithms, USACO Guide)

---

## 1. OI Wiki Primary Sources (`https://oi-wiki.org/`)

### 1.1 Asymptotic Notation & Recurrence Theorems (复杂度简介 / 渐近符号 / 主定理) — `https://oi-wiki.org/basic/complexity/`

#### A. Formal Definitions of Asymptotic Bounds

For non-negative functions $f(n), g(n)$ defined on $`\mathbb{N}`$:

- **Big-O (Asymptotic Upper Bound):** $f(n) = O(g(n))$ iff $`\exists c > 0, n_0 \in \mathbb{N}`$ such that $`0 \le f(n) \le c \cdot g(n)`$ for all $`n \ge n_0`$. Equivalently, $`\limsup_{n \to \infty} \frac{f(n)}{g(n)} < \infty`$.
- **Big-Omega (Asymptotic Lower Bound):** $`f(n) = \Omega(g(n))`$ iff $`\exists c > 0, n_0 \in \mathbb{N}`$ such that $`f(n) \ge c \cdot g(n) \ge 0`$ for all $`n \ge n_0`$.
- **Big-Theta (Asymptotically Tight Bound):** $`f(n) = \Theta(g(n))`$ iff $`f(n) = O(g(n))`$ and $`f(n) = \Omega(g(n))`$.
- **Little-o / Little-omega (Strict Asymptotic Bounds):** $f(n) = o(g(n))$ iff $`\lim_{n \to \infty} \frac{f(n)}{g(n)} = 0`$; $`f(n) = \omega(g(n))`$ iff $`\lim_{n \to \infty} \frac{f(n)}{g(n)} = \infty`$.
- **Key Growth Hierarchy:**

```math
1 \prec \alpha(n) \prec \log^* n \prec \log\log n \prec \log n \prec \log^k n \prec n^\varepsilon \prec \sqrt{n} \prec n \prec n \log n \prec n^2 \prec 2^n \prec n! \prec n^n
```

#### B. The Master Theorem (主定理)

For divide-and-conquer recurrences of the form:

```math
T(n) = a T\!\left(\frac{n}{b}\right) + f(n), \quad a \ge 1,\; b > 1
```

Let the critical exponent be $`c_{\text{crit}} = \log_b a`$. Comparing $f(n)$ against $`n^{\log_b a}`$:

1. **Case 1 (Leaf-Dominated):** If $`f(n) = O(n^{\log_b a - \varepsilon})`$ for some constant $`\varepsilon > 0`$, then $`T(n) = \Theta(n^{\log_b a})`$.
2. **Case 2 (Balanced Across All Levels — Polylogarithmic Extension):** If $`f(n) = \Theta(n^{\log_b a} \log^k n)`$ for some constant $`k \ge 0`$, then:

```math
T(n) = \Theta\!\left(n^{\log_b a} \log^{k+1} n\right)
```

*(For $k = -1$, $`T(n) = \Theta(n^{\log_b a} \log\log n)`$; for $k < -1$, $`T(n) = \Theta(n^{\log_b a})`$. Common pitfall: Case 2 requires a polylogarithmic gap, whereas $`f(n) = \frac{n}{\log n}`$ with $a=2, b=2$ falls in the $k = -1$ extension, not Case 1!)*
3. **Case 3 (Root-Dominated):** If $`f(n) = \Omega(n^{\log_b a + \varepsilon})`$ for some $`\varepsilon > 0`$ **and** the **regularity condition** $`a f(n/b) \le c f(n)`$ holds for some constant $c < 1$ and sufficiently large $n$, then $`T(n) = \Theta(f(n))`$.

#### C. Akra-Bazzi Theorem (Akra-Bazzi 定理) — General Unequal-Split Recurrences

When subproblem sizes are unequal (e.g., $`T(n) = T(n/3) + T(2n/3) + O(n)`$, or median-of-medians $`T(n) = T(n/5) + T(7n/10) + O(n)`$), the Master Theorem does not apply. For:

```math
T(x) = g(x) + \sum_{i=1}^{k} a_i T(b_i x + h_i(x))
```

where $`a_i > 0`$, $`0 < b_i < 1`$, $`|h_i(x)| = O(x / \log^2 x)`$, and $g(x)$ satisfies polynomial growth, let $p$ be the unique real root of:

```math
\sum_{i=1}^{k} a_i b_i^p = 1
```

Then:

```math
T(x) = \Theta\!\left(x^p \left(1 + \int_1^x \frac{g(u)}{u^{p+1}}\,du\right)\right)
```

- **Example 1 (Median-of-Medians):** $`a_1 = a_2 = 1`$, $`b_1 = 1/5`$, $`b_2 = 7/10`$. Since $`1/5 + 7/10 = 9/10 < 1`$, the unique root satisfies $p < 1$. With $`g(u) = \Theta(u)`$, $`\int_1^x u^{-p}\,du = \Theta(x^{1-p})`$, giving $`T(x) = \Theta(x^p \cdot x^{1-p}) = \Theta(x)`$.
- **Example 2 (Unbalanced Quicksort $1/3$ vs $2/3$):** $`(1/3)^p + (2/3)^p = 1 \implies p = 1`$, so $`T(x) = \Theta(x (1 + \int_1^x \frac{u}{u^2}\,du)) = \Theta(x \log x)`$.

#### D. Substitution Method (代入法) & Variable Transformation

- **Variable Substitution Pitfall:** When proving $`T(n) \le c n \log n`$ or $`T(n) \le c n`$ by induction, subtracting a lower-order term is often required to close the induction step (e.g., for $`T(n) = 2T(\lfloor n/2 \rfloor) + 1`$, guessing $`T(n) \le cn`$ fails since $2c(n/2) + 1 = cn + 1 > cn$, whereas guessing $`T(n) \le cn - d`$ gives $`2(cn/2 - d) + 1 = cn - 2d + 1 \le cn - d`$ for $`d \ge 1`$).
- **Change of Variables:** For $`T(n) = 2T(\sqrt{n}) + \log n`$, set $`m = \log_2 n`$ (so $`n = 2^m`$) and $`S(m) = T(2^m)`$: $`S(m) = 2S(m/2) + m \implies S(m) = \Theta(m \log m) \implies T(n) = \Theta(\log n \log\log n)`$.

---

### 1.2 Amortized Analysis (均摊复杂度) — `https://oi-wiki.org/basic/amortized-complexity/`

Amortized analysis proves a **deterministic worst-case** bound on the total cost of any sequence of $m$ operations (no probability involved). OI Wiki presents the three canonical, mathematically equivalent methods:

1. **Aggregate Analysis (聚合分析):** Directly bound the total cost $`\sum_{i=1}^m c_i \le T(m)`$, then declare amortized cost $`\hat{c} = T(m)/m`$.
   - *Binary Counter:* Flipping bit $k$ occurs at most $`\lfloor m / 2^k \rfloor`$ times, so $`\sum_{k=0}^{\infty} \lfloor m/2^k \rfloor < 2m \implies O(1)`$ amortized.
   - *Monotonic Stack / Queue & KMP Prefix Function:* Each element is pushed once and popped at most once; in KMP, the border length `j` increases by at most $1$ per step and never drops below $0$, so total `while` decrements $`\le n`$.
2. **Accounting / Banker's Method (记账法 / 核算法):** Assign each operation type an amortized cost $`\hat{c}_i`$; store excess credit $`\hat{c}_i - c_i`$ on specific data structure objects and maintain the invariant that total stored credit is always non-negative: $`\sum_{i=1}^t \hat{c}_i \ge \sum_{i=1}^t c_i`$ for all $`t \in [1, m]`$.
3. **Potential Method (势能法 / Physicist's Method):** Define a potential function $`\Phi: \mathcal{S} \to \mathbb{R}`$ mapping the entire data structure state $`D_i`$ to a real number. Define the amortized cost of the $i$-th operation as:

```math
\hat{c}_i = c_i + \Phi(D_i) - \Phi(D_{i-1})
```

Summing from $i = 1$ to $m$ creates a **telescoping sum (裂项相消)**:

```math
\sum_{i=1}^{m} c_i = \sum_{i=1}^{m} \hat{c}_i + \Phi(D_0) - \Phi(D_m)
```

If $`\Phi(D_m) \ge \Phi(D_0)`$ (commonly ensured by $`\Phi(D_0) = 0`$ and $`\Phi(D_i) \ge 0`$ for all $i$), then $`\sum_{i=1}^m c_i \le \sum_{i=1}^m \hat{c}_i`$.

---

### 1.3 Canonical Potential Proofs on OI Wiki

#### A. Disjoint Set Union Complexity (`https://oi-wiki.org/ds/dsu-complexity/`)

- **Ackermann Function $`A_k(j)`$:** Defined by $`A_0(j) = j + 1`$ and $`A_k(j) = A_{k-1}^{(j+1)}(j)`$ (iterating $`A_{k-1}`$ a total of $j + 1$ times).
- **Inverse Ackermann $`\alpha(n)`$:** $`\alpha(n) = \min\{k \ge 1 : A_k(1) \ge n\}`$. For all practical $`n \le 2^{65536}`$, $`\alpha(n) \le 4`$.
- **Tarjan-Seidel Potential Proof (Union by Rank + Path Compression):**
  - Each non-root node $x$ gets a level $`\text{level}(x) = \max\{k : r(p(x)) \ge A_k(r(x))\}`$ and an index $`\text{iter}(x) = \max\{i : r(p(x)) \ge A_{\text{level}(x)}^{(i)}(r(x))\}`$, where $r(x)$ is the rank.
  - Define node potential $`\phi(x) = (\alpha(n) - \text{level}(x)) \cdot r(x) - \text{iter}(x)`$ (and $`\alpha(n) \cdot r(x)`$ for roots), with total potential $`\Phi = \sum_x \phi(x)`$.
  - Every `find` step along a compressed path either belongs to the last node of its level on the path (at most $`\alpha(n) + 1`$ such nodes) or strictly decreases $`\phi(x)`$ by at least $1$, proving $`O(m \alpha(n))`$ total time for $m$ operations.
  - *Path Compression Only (without union by rank):* $`O(m \log_{1 + m/n} n)`$ amortized (worst-case $`\Theta(\log n)`$ per operation when $m = O(n)$).

#### B. Splay Tree Access Lemma (`https://oi-wiki.org/ds/splay/`)

- Define subtree size $s(x)$ and rank $`r(x) = \lfloor \log_2 s(x) \rfloor`$, with global potential $`\Phi(T) = \sum_{x \in T} r(x)`$.
- **Access Lemma (Sleator & Tarjan, 1985):** For any single Splay operation moving node $x$ to root $t$:
  - `Zig`: $`\hat{c} \le 1 + 3(r'(x) - r(x))`$.
  - `Zig-Zig` and `Zig-Zag`: Using concavity of $`\log_2`$ (specifically, $`a + b \le c \implies \log_2 a + \log_2 b \le 2\log_2 c - 2`$), the actual rotation cost of $2$ is canceled by the $-2$ term, yielding $`\hat{c} \le 3(r'(x) - r(x))`$.
  - Summing along the splay path telescopes to $`\hat{c}_{\text{splay}}(x) \le 3(r(t) - r(x)) + 1 = O(\log n)`$.

#### C. Color-Segment Amortization / ODT (颜色段均摊) — `https://oi-wiki.org/ds/odt/`

- **Potential Function:** Let $`\Phi`$ be the number of maximal monochromatic intervals (segments) in the `std::set`.
- A range-assign (`assign(l, r, v)`) splits at most $2$ boundary segments (increasing $`\Phi`$ by at most $2$), deletes $k$ interior segments (decreasing $`\Phi`$ by $k$, paying for the $`O(k \log n)`$ deletion work), and inserts $1$ new segment.
- **Critical Distinction:** Range-assign-only sequences have deterministic $`O((n + q)\log n)`$ amortized complexity; adding non-collapsing range queries (like range add/power) breaks the potential bound unless the data is uniformly random (in which case expected complexity is $`O(q \log\log n)`$).

---

### 1.4 Number-Theoretic Sums & Bounds on OI Wiki

#### A. Floor-Division Blocking (数论分块 / 整除分块) — `https://oi-wiki.org/math/number-theory/sqrt-decomposition/`

- **Lemma (Distinct Quotients):** The set $`\{\lfloor n / i \rfloor : 1 \le i \le n\}`$ has cardinality at most $`2\lfloor \sqrt{n} \rfloor`$.
  - *Proof:* For $`i \le \lfloor \sqrt{n} \rfloor`$, there are at most $`\lfloor \sqrt{n} \rfloor`$ distinct values of $i$. For $`i > \lfloor \sqrt{n} \rfloor`$, $`\lfloor n / i \rfloor < \sqrt{n}`$, so there are at most $`\lfloor \sqrt{n} \rfloor`$ distinct integer quotient values.
- **Block Right Endpoint:** Given left endpoint $l$, the maximal $r$ with $`\lfloor n / r \rfloor = \lfloor n / l \rfloor`$ is $`r = \lfloor n / \lfloor n / l \rfloor \rfloor`$.
- **Multi-Dimensional Extension:** For $`\{\lfloor n / i \rfloor, \lfloor m / i \rfloor\}`$, stepping $`r = \min(\lfloor n / \lfloor n/l \rfloor \rfloor, \lfloor m / \lfloor m/l \rfloor \rfloor)`$ yields at most $`2(\sqrt{n} + \sqrt{m})`$ blocks.

#### B. Harmonic Series, Prime Reciprocals & Sieves — `https://oi-wiki.org/math/number-theory/sieve/`

- **Harmonic Sum:**

```math
H_n = \sum_{k=1}^{n} \frac{1}{k} = \ln n + \gamma + O\!\left(\frac{1}{n}\right), \quad \gamma \approx 0.5772156649
```

  - *Immediate Consequence:* Iterating over all multiples $`j = i, 2i, \dots \le n`$ for all $`1 \le i \le n`$ takes $`\sum_{i=1}^n \lfloor n/i \rfloor = \Theta(n \log n)`$ time (not $`O(n^2)`$!).
- **Mertens' Second Theorem (Sieve of Eratosthenes):**

```math
\sum_{p \le n,\; p \text{ prime}} \frac{1}{p} = \ln\ln n + M + O\!\left(\frac{1}{\ln n}\right), \quad M \approx 0.261497
```

  - *Immediate Consequence:* Sieve of Eratosthenes visits $`\sum_{p \le n} \lfloor n/p \rfloor = \Theta(n \log\log n)`$ entries; Euler's linear sieve visits each composite $x$ once via its smallest prime factor, achieving $O(n)$.
- **Divisor Function Bounds:**
  - Average order: $`\frac{1}{n}\sum_{k=1}^n d(k) = \ln n + (2\gamma - 1) + O(n^{-1/2})`$.
  - Worst-case upper bound: $`d(n) = O(n^{\varepsilon})`$ for every $`\varepsilon > 0`$; concretely $`\max_{n \le 10^6} d(n) = 240`$, $`\max_{n \le 10^9} d(n) = 1344`$, $`\max_{n \le 10^{18}} d(n) = 103680`$ (highly composite numbers, roughly $`O(n^{1/3})`$).

---

### 1.5 Structural & Combinatorial Complexity Proofs on OI Wiki

#### A. Small-to-Large Merging / DSU on Tree (启发式合并 / 树上启发式合并) — `https://oi-wiki.org/graph/dsu-on-tree/`

- **Doubling Argument:** Whenever two sets $A, B$ are merged by inserting the smaller into the larger, every moved element $x$ moves from a set of size $s$ into a set of size $`\ge 2s`$. Since the final size is $`\le n`$, each element is moved at most $`\lfloor \log_2 n \rfloor`$ times.
- **Heavy-Light Decomposition / DSU on Tree:** Defining the heavy child as the child with maximum subtree size ensures every light edge $(u, v)$ satisfies $`2 \cdot \text{sz}(v) \le \text{sz}(u)`$. Any root-to-leaf path contains at most $`\lfloor \log_2 n \rfloor`$ light edges, so every vertex is brute-force visited at most $`\lfloor \log_2 n \rfloor + 1`$ times, giving $`O(n \log n)`$ total work.

#### B. Tree Knapsack $`O(n^2)`$ and $O(nk)$ Proof (树形背包复杂度证明)

- **Naive Misconception:** Merging child DP arrays of sizes $`\text{sz}(u)`$ and $`\text{sz}(v)`$ inside a DFS looks like $`O(n^3)`$ because of three nested loops.
- **Exact LCA Pair-Counting Proof ($`O(n^2)`$):**
  - When merging child $v$ into the accumulated prefix of children of $u$, the inner loops run $`\text{sz}_{\text{acc}}(u) \cdot \text{sz}(v)`$ iterations.
  - This equals the exact number of unordered pairs $(x, y)$ of vertices where $x$ lies in previously processed subtrees of $u$ and $y$ lies in the subtree of $v$ — i.e., pairs whose **unique LCA** is $u$.
  - Since every pair of vertices has a unique LCA, summing over all merges in the entire tree gives:

```math
\sum_{u} \sum_{v \in \text{ch}(u)} \text{sz}_{\text{acc}}(u) \cdot \text{sz}(v) = \binom{n}{2} = O(n^2)
```

- **Capped-Capacity Proof ($O(nk)$ when capacity is capped at $k$):**
  - Cap the inner loops strictly at `min(sz_acc, k)` and `min(sz_v, k)` (and update `sz_acc += sz_v` **after** the merge!).
  - Classify merges into three cases:
    1. Both $`\text{sz}_{\text{acc}} \ge k`$ and $`\text{sz}_v \ge k`$: at most $n/k$ subtrees can reach size $`\ge k`$, so at most $n/k$ such merges occur, costing $`O((n/k) \cdot k^2) = O(nk)`$.
    2. One side $`\ge k`$, the other $< k$: the small side of size $s < k$ is absorbed into a large side and can **never** be small again; sum of all such $s$ is $`\le n`$, costing $`O(k \sum s) = O(nk)`$.
    3. Both sides $< k$: if the result stays $< k$, charge to LCA pairs (each vertex pairs with $< k$ vertices in its DFS-order neighborhood of width $k$, so at most $nk$ pairs); if the result crosses $`\ge k`$, it happens at most $n/k$ times, costing $`O((n/k) \cdot k^2) = O(nk)`$.
  - **Total:** Strictly $O(nk)$.

#### C. Sqrt Balancing via AM-GM & Distinct-Sum Bound — `https://oi-wiki.org/ds/block/`

- **AM-GM Balancing:** For cost $`T(B) = A \cdot B + C / B`$, $`T(B) \ge 2\sqrt{AC}`$ with equality at $`B^* = \sqrt{C/A}`$.
- **Distinct-Sum Lemma (不同元素个数根号界):** If positive integers $`s_1, s_2, \dots, s_m`$ satisfy $`\sum_{i=1}^m s_i = S`$, then the number of **distinct** values among $`\{s_i\}`$ is at most $`\lfloor \sqrt{2S} \rfloor`$.
  - *Proof:* If there are $d$ distinct positive integers, their sum is at least $`1 + 2 + \dots + d = \frac{d(d+1)}{2} \le S \implies d < \sqrt{2S}`$.
  - *Applications:* String matching across dictionary strings of total length $S$ (at most $`\sqrt{2S}`$ distinct lengths), subset-sum knapsack with total weight $S$ (binary-grouping yields $`O(S\sqrt{S})`$ or bitset $`O(S\sqrt{S}/w)`$), degree-class grouping in graphs.
- **Triangle Enumeration / Arboricity Bound ($`O(m\sqrt{m})`$)**: Orient every undirected edge $(u, v)$ from lower degree to higher degree (breaking ties by vertex ID). Then every vertex has out-degree $`\text{deg}^+(u) \le \sqrt{2m}`$ (if $`\text{deg}^+(u) > \sqrt{2m}`$, then $u$ has $`> \sqrt{2m}`$ neighbors each of degree $`> \sqrt{2m}`$, forcing $`2m = \sum \deg(v) > 2m`$, contradiction!). Iterating $`u \to v \to w`$ over directed out-edges enumerates all 3-cycles in $`\sum_{(u,v) \in E} \text{deg}^+(v) \le m\sqrt{2m} = O(m\sqrt{m})`$.

---

### 1.6 Probabilistic & Randomized Complexity Analysis — `https://oi-wiki.org/geometry/random-incremental/`

#### A. Linearity of Expectation (期望线性性)

For **any** random variables $`X_1, \dots, X_n`$ (independence is **not** required!):

```math
\mathbb{E}\!\left[\sum_{i=1}^{n} X_i\right] = \sum_{i=1}^{n} \mathbb{E}[X_i]
```

- **Randomized Quicksort / Treap Depth Proof:** Let $`X_{i,j} \in \{0, 1\}`$ be the indicator that the $i$-th and $j$-th smallest elements ($i < j$) are compared. They are compared iff either $i$ or $j$ is chosen as pivot before any element in $`\{i+1, \dots, j-1\}`$, which happens with probability $`\frac{2}{j - i + 1}`$. Thus:

```math
\mathbb{E}[\text{comparisons}] = \sum_{1 \le i < j \le n} \frac{2}{j - i + 1} = \sum_{k=2}^{n} \frac{2(n - k + 1)}{k} = 2(n+1) H_n - 4n = \Theta(n \log n)
```

#### B. Seidel's Backward Analysis (后向分析) — Welzl's Minimum Enclosing Circle

- Randomly permute the $n$ points $`p_1, \dots, p_n`$. Maintain the minimum enclosing circle $`C_i`$ of $`\{p_1, \dots, p_i\}`$.
- A minimum enclosing circle is uniquely determined by at most $3$ boundary points. Viewing the prefix $`\{p_1, \dots, p_i\}`$ **backward** (asking which of the $i$ points was inserted last), the probability that $`p_i \notin C_{i-1}`$ (i.e., $`p_i`$ is one of the $`\le 3`$ defining boundary points of $`C_i`$) is at most $`3 / i`$.
- Applying the same backward argument to the 2nd-level loop ($`2 / j`$) and 3rd-level loop ($O(k)$):

```math
\mathbb{E}[T_1(n)] \le n + \sum_{i=1}^{n} \frac{3}{i} \cdot \mathbb{E}[T_2(i)], \quad \mathbb{E}[T_2(i)] \le i + \sum_{j=1}^{i} \frac{2}{j} \cdot O(j) = O(i) \implies \mathbb{E}[T_1(n)] = O(n)
```

#### C. Concentration Inequalities (Markov, Chebyshev, Chernoff)

- **Markov's Inequality:** For $`X \ge 0`$ and $a > 0$, $`\Pr[X \ge a] \le \frac{\mathbb{E}[X]}{a}`$.
- **Chernoff Bound (Multiplicative Form):** For independent $`X_i \in \{0, 1\}`$ with $`\mu = \mathbb{E}[\sum X_i]`$ and $`\delta > 0`$:

```math
\Pr\!\left[\sum X_i \ge (1 + \delta)\mu\right] \le \exp\!\left(-\frac{\delta^2 \mu}{2 + \delta}\right)
```

- Used to convert expected $`O(\log n)`$ bounds into **with high probability (w.h.p.)** $`1 - n^{-c}`$ worst-case bounds (e.g., Treap height, Skip List height, Randomized Quickselect).

---

## 2. Chinese National Team Papers (国家集训队论文 / NOI & IOI China)

### 2.1 吉如一 (2016) — 《区间最值操作与历史最值问题》 (IOI 2016 中国国家集训队论文集)

- **Core Contribution:** Introduced **Segment Tree Beats (吉司机线段树)** and established a systematic **potential analysis** template for non-standard segment tree operations (`chmin` / `chmax`).
- **Key Proof Architecture:**
  - Define node tag set $`S(u)`$ as the set of distinct maximum-value tags inside subtree $u$, or equivalently define potential $`\Phi = \sum_{u} \mathbf{1}[\max(u) \neq \max(\text{parent}(u))]`$ (number of distinct tag classes across tree nodes).
  - *Without range add:* Each `chmin` call increases $`\Phi`$ by at most $`O(\log n)`$ (at the $`O(\log n)`$ boundary nodes of the range decomposition), while every recursive descent past a node where `se < v < mx` strictly merges at least two distinct maximum-value classes, decreasing $`\Phi`$ by at least $1$. Total complexity: $`O((n + m)\log n)`$.
  - *With range add + `chmin`:* Range add can split tags at $`O(\log n)`$ boundary nodes, adding $`O(\log n)`$ to $`\Phi`$ per node-depth; weighting potential by node depth $`\Phi = \sum_u \text{depth}(u) \cdot \mathbf{1}[\dots]`$ gives $`O((n + m)\log^2 n)`$ amortized time.

### 2.2 李白天 (2020) — 《浅谈函数最值的动态维护》 (IOI 2020 中国国家集训队论文集)

- **Core Contribution:** Formalized **Kinetic Tournament Tree (KTT / 动能锦标赛树)** and connected dynamic function-envelope maintenance to **Davenport-Schinzel sequences** $`\lambda_s(n)`$.
- **Key Mathematical Tools:**
  - **Davenport-Schinzel Bound:** The upper envelope of $n$ continuous functions whose graphs pairwise intersect at most $s$ times has at most $`\lambda_s(n)`$ pieces (`s = 1` gives $n$; `s = 2` gives $2n - 1$; `s = 3` gives $`\Theta(n \alpha(n))`$).
  - **KTT Potential Analysis:** For linear functions $`k_i x + b_i`$ under monotone global $x$-increments, define node potential as the number of inversions of slope ordering inside the tournament tree; each "defeat" (meltdown) event swaps a steeper line upward, strictly reducing potential, yielding $`O((n + q)\log^2 n)`$ (or $`O(n \log^3 n)`$ with range updates) amortized time.

### 2.3 陈丹琦 (2008) — 《从《Cash》谈一类分治算法的应用》 (2008 年国家集训队作业)

- **Core Contribution:** Systematized **CDQ Divide and Conquer (CDQ 分治)** for offline dynamic problems and 3D partial orders.
- **Complexity Derivation via Master Theorem:**
  - Splitting $n$ time-ordered operations at midpoint `mid`, recursively solving `[l, mid]` and `[mid+1, r]`, and computing cross-contributions from `[l, mid]` updates to `[mid+1, r]` queries in $`O(n \log n)`$ (via sorting + Fenwick tree or monotonic convex hull) yields:

```math
T(n) = 2 T\!\left(\frac{n}{2}\right) + O(n \log n) \implies T(n) = O(n \log^2 n)
```

  - By Master Theorem Case 2 ($`a=2, b=2, c_{\text{crit}}=1, k=1`$), eliminating dynamic balanced BSTs while paying only one extra $`\log n`$ factor.

### 2.4 董炜隽 (2018) — 《浅谈Splay与Treap的性质及其应用》 (IOI 2018 中国国家集训队论文集)

- **Core Contribution:** Contrasts the two canonical complexity proof paradigms for balanced BSTs side by side:
  - **Splay Tree:** Deterministic worst-case **amortized** $`O(\log n)`$ via Sleator-Tarjan logarithmic potential $`\Phi = \sum_x \log_2 s(x)`$ (also covers the Static Optimality Theorem, Dynamic Finger Theorem, and Sequential Access Theorem).
  - **Treap:** **Expected** $`O(\log n)`$ depth via linearity of expectation and the Harmonic number identity $`\mathbb{E}[\text{depth}(i)] = H_i + H_{n-i+1} - 1 = O(\log n)`$ using indicator variables for ancestor relations.

### 2.5 代晨昕 (2021) — 《后缀树的构建》 (IOI 2021 中国国家集训队论文集)

- **Core Contribution:** In Section 4.3 ("算法时间复杂度证明"), constructs an explicit **potential function** $`\Phi`$ based on active-node depth / suffix-link pointer position to prove that online suffix tree construction (Ukkonen's algorithm and variants) runs in amortized $O(n)$ time despite worst-case $O(n)$ single-character extension loops.

### 2.6 徐明宽 (2017) — 《非常规大小分块算法初探》 (IOI 2017 中国国家集训队论文集)

- **Core Contribution:** Generalizes standard $`\sqrt{n}`$ block balancing to **non-uniform / dynamic block sizes** and multi-layer decompositions (e.g., $`n^{1/3}`$, $`n^{2/3}`$, or $`\sqrt{n \log n}`$), demonstrating how multivariate AM-GM and Cauchy-Schwarz optimization determine optimal block thresholds when update and query counts or per-block costs are asymmetric.

### 2.7 刘家骅 (2007) & 顾研 (2008) — 随机化思想国家集训队论文

- **刘家骅 (2007), 《浅谈随机化在信息学竞赛中的应用》** & **顾研 (2008), 《浅谈随机化思想在几何问题中的应用》:**
  - Formalize the distinction between **Las Vegas** algorithms (always correct, randomized runtime analyzed via expectation / backward analysis) and **Monte Carlo** algorithms (deterministic runtime, bounded error probability amplified exponentially via $k$ independent trials: $`\varepsilon^k`$).
  - Detail Seidel's backward analysis for $O(n)$ minimum enclosing circle and randomized incremental geometric constructions.

---

## 3. Official Codeforces, Luogu & QOJ Problem Metadata

All Codeforces IDs below have been verified against `data/cf_profile.json` (`solved_problem_ids`) and have **zero overlap** with already-solved problems (`438D`, `455D`, `484B`, `526F`, `997E` are excluded).

| Platform & ID | Title | Rating / Tier | Canonical Tags | Core Complexity Proof Technique Tested |
| --- | --- | --- | --- | --- |
| [Codeforces 1350B](https://codeforces.com/problemset/problem/1350/B) | Orac and Models | 1400 | `dp`, `math`, `number theory` | Harmonic series $`\sum_{i=1}^n \lfloor n/i \rfloor = O(n \log n)`$ transition bound |
| [Luogu P2261](https://www.luogu.com.cn/problem/P2261) | [CQOI2007] 余数求和 | 普及+/提高- (~1500) | Number theory, floor division | Distinct quotients $`\lvert \{\lfloor k/i \rfloor\} \rvert \le 2\sqrt{k}`$ proof ($`O(\sqrt{k})`$) |
| [Luogu P2014](https://www.luogu.com.cn/problem/P2014) | [CTSC1997] 选课 | 普及+/提高- (~1600) | Tree DP, knapsack | Capped tree knapsack $O(nk)$ LCA pair-counting proof |
| [Codeforces 920F](https://codeforces.com/problemset/problem/920/F) | SUM and REPLACE | 1900 | `data structures`, `dsu` | Potential method: $d(x)$ converges to $`\le 2`$ in $`\le 6`$ iterations $`\implies O((n+q)\log n)`$ |
| [Codeforces 1620E](https://codeforces.com/problemset/problem/1620/E) | Replace the Numbers | 1900 | `constructive algorithms`, `data structures`, `dsu`, `implementation` | Small-to-large merging $`O(q \log q)`$ (or reverse-time $O(q)$) doubling proof |
| [Codeforces 1923E](https://codeforces.com/problemset/problem/1923/E) | Count Paths | 2000 | `data structures`, `dfs and similar`, `dp`, `dsu`, `trees` | Small-to-large map merging on trees $`O(n \log^2 n)`$ / $`O(n \log n)`$ |
| [Codeforces 1207F](https://codeforces.com/problemset/problem/1207/F) | Remainder Problem | 2100 | `brute force`, `data structures`, `implementation` | AM-GM threshold balancing $`B = \sqrt{V}`$ for modulo queries ($`O(q\sqrt{V})`$) |
| [Luogu P1989](https://www.luogu.com.cn/problem/P1989) | 【模板】无向图三元环计数 | 提高+/省选- (~2000) | Graphs, degree orientation | Graph arboricity / degree orientation proof $`\sum_{(u,v)} \text{deg}^+(v) = O(m\sqrt{m})`$ |
| [Codeforces 815C](https://codeforces.com/problemset/problem/815/C) | Karen and Supermarket | 2200 | `dp`, `trees` | Tree knapsack $`O(n^2)`$ exact LCA pair-counting proof ($`n \le 5000`$) |
| [Codeforces 600E](https://codeforces.com/problemset/problem/600/E) | Lomsat gelral | 2300 | `data structures`, `dfs and similar`, `dsu`, `trees` | DSU on Tree (heavy-light light-edge counting) $`O(n \log n)`$ |
| [Luogu P1742](https://www.luogu.com.cn/problem/P1742) | 最小圆覆盖 | 省选/NOI- (~2300) | Computational geometry, randomized | Seidel's backward analysis proving $O(n)$ expected time |
| [Luogu P6242](https://www.luogu.com.cn/problem/P6242) | 【模板】线段树 3 | 省选/NOI- (~2600) | Segment Tree Beats | 吉如一 (2016) depth-weighted potential proof $`O((n+m)\log^2 n)`$ |
| [Codeforces 1039D](https://codeforces.com/problemset/problem/1039/D) | You Are Given a Tree | 2800 | `data structures`, `dp`, `greedy`, `trees` | Distinct-answer / threshold balancing ($`k \le \sqrt{n\log n}`$ vs binary search) $`O(n\sqrt{n \log n})`$ |
| [QOJ #905](https://qoj.ac/problem/905) | 三元环枚举 (Triangle Enumeration) | ICPC / Olympiad (~2100) | Graphs, complexity | Degree-oriented DAG proof of $`O(m\sqrt{m})`$ edge-triangle enumeration |

---

## 4. International Cross-Checks (CP-Algorithms & USACO Guide)

### 4.1 CP-Algorithms (`https://cp-algorithms.com/`)

- **Sieve of Eratosthenes (`https://cp-algorithms.com/algebra/sieve-of-eratosthenes.html`):** Cross-verifies the $`O(n \log\log n)`$ proof via Mertens' second theorem $`\sum_{p \le n} \frac{1}{p} \approx \ln\ln n`$ and notes that stopping the outer loop at $`\sqrt{n}`$ only improves the constant factor, not the asymptotic bound.
- **Disjoint Set Union (`https://cp-algorithms.com/data_structures/disjoint_set_union.html`):** Cross-verifies Tarjan's $`O(\alpha(n))`$ amortized bound (union by size/rank + path compression) vs $`O(\log n)`$ amortized for path compression alone.
- **Information-Theoretic Lower Bound (Comparison Model):** Any comparison-based sorting algorithm corresponds to a binary decision tree with at least $n!$ leaves, so its worst-case height is at least $`\lceil \log_2(n!) \rceil`$. By **Stirling's approximation**:

```math
n! = \sqrt{2\pi n}\left(\frac{n}{e}\right)^n \left(1 + \Theta\!\left(\frac{1}{n}\right)\right) \implies \log_2(n!) = n \log_2 n - n \log_2 e + \Theta(\log n) = \Omega(n \log n)
```

### 4.2 USACO Guide (`https://usaco.guide/`)

- **Time Complexity & Small-to-Large Merging (`https://usaco.guide/plat/merging`):** Cross-verifies the doubling argument for small-to-large merging and highlights the **C++ `std::swap` pitfall**: in C++11/23, `std::swap(a, b)` on `std::set` / `std::map` / `std::vector` is $O(1)$ (pointer swap), whereas copying `a = b` is $`O(|b|)`$ and destroys the $`O(n \log n)`$ proof!
- **Constant-Factor & Cache Reality Check:** Even when two algorithms share $`O(n \log n)`$ asymptotic complexity, `std::unordered_map` hash collisions (anti-hash tests on Codeforces) degrade $O(1)$ expected to $O(n)$ worst-case unless a custom splitmix64 hash is used; similarly, $`O(n \sqrt{n})`$ with tight array locality often beats $`O(n \log^2 n)`$ with heavy pointer chasing for $`n \le 2 \times 10^5`$.

---

## 5. Quick Reference: Complexity Proof Patterns & Common Pitfalls

| Proof Pattern | Mathematical Identity / Tool | Typical Bound | Common Pitfall to Avoid |
| --- | --- | --- | --- |
| Recurrence (equal splits) | Master Theorem ($`c_{\text{crit}} = \log_b a`$) | $`O(n^{\log_b a} \log^{k+1} n)`$ | Forgetting polynomial gap $`\varepsilon > 0`$ in Cases 1 & 3 |
| Recurrence (unequal splits) | Akra-Bazzi ($`\sum a_i b_i^p = 1`$) | $`O(x^p(1 + \int_1^x g(u)/u^{p+1}\,du))`$ | Assuming $T(n/3)+T(2n/3)+O(n)$ is $O(n)$ (actually $`O(n \log n)`$) |
| Amortized global state | Potential $`\hat{c}_i = c_i + \Phi(D_i) - \Phi(D_{i-1})`$ | Telescopes to $`\sum \hat{c}_i + \Phi_0 - \Phi_m`$ | Forgetting to prove $`\Phi(D_m) \ge \Phi(D_0)`$ or missing rollback cost |
| Multiples / Divisors loop | Harmonic $`\sum_{i=1}^n \lfloor n/i \rfloor = O(n \log n)`$ | $`O(n \log n)`$ | Counting `for (i) for (j += i)` as $`O(n^2)`$ |
| Prime multiples loop | Mertens $`\sum_{p \le n} 1/p = \ln\ln n + O(1)`$ | $`O(n \log\log n)`$ | Confusing $`\log\log n`$ with $`\log n`$ |
| Floor quotients | $`\lvert \{\lfloor n/i \rfloor\} \rvert \le 2\sqrt{n}`$ | $`O(\sqrt{n})`$ | Division by zero when $`\lfloor n/l \rfloor = 0`$ (for $l > n$) |
| Small-to-large merge | Element container doubles $`\le \log_2 n`$ times | $`O(n \log n)`$ | Using `=` copy instead of `std::swap` ($O(1)$) |
| Tree knapsack | Unique LCA pair counting | $`O(n^2)`$ or $O(nk)$ | Updating `sz[u] += sz[v]` *before* the loop breaks the $O(nk)$ bound |
| Distinct partition sizes | $`\sum s_i = S \implies`$ distinct $`\le \sqrt{2S}`$ | $`O(\sqrt{S})`$ classes | Ignoring duplicate sizes (must group identical sizes first) |
| Randomized expectation | Linearity of Expectation + Backward Analysis | Expected $O(n)$ / $`O(n \log n)`$ | Assuming independence is needed for linearity of expectation (it is not!) |
