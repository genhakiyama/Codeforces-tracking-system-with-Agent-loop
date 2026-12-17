# Deep Algorithm Report: Möbius Function & Möbius Inversion (From Basics to Sublinear Summation)

- **Topic:** Möbius Function ($`\mu`$), Dirichlet Convolution, Möbius Inversion, Linear Sieve, Floor Division, Dirichlet Transforms, Du's Sieve, and Poset Generalization
- **Target Profile:** Codeforces `Raiden_Shougun` (Rating **1764**, Expert; Recommended Practice Band: **1800–2000**; Preferred Language: **`C++23`**)
- **Primary Research Notes:** [mobius-detail-theory-from-basics.md](../research/mobius-detail-theory-from-basics.md)
- **Date:** 2026-12-12

---

## 1. Executive Context & Personalization

### Why Möbius Inversion Matters for `Raiden_Shougun` (1764 Expert → 2000+ Candidate Master)

Your Codeforces profile (`data/cf_profile.md`) shows a strong mathematical foundation — **`math` (25 solved)** and **`greedy` (29 solved)** are your top two tags, and you have already solved problems up to the 2400–3199 rating bands. However, **`number theory` stands at 9 solved**, and classic multiplicative-function / GCD-counting problems in the **1800–2400** band are one of the highest-leverage gateways to consistent Candidate Master performance.

In competitive programming, **Möbius inversion (莫比乌斯反演)** is not a single isolated formula; it is an **algebraic calculus over divisibility** built from four interlocking pillars:

1. **Arithmetic & Multiplicative Functions + Dirichlet Convolution** — turning messy divisibility sums into clean algebraic equations.
2. **Euler's Linear Sieve (线性筛)** — precomputing $`\mu`$, $`\varphi`$, and arbitrary multiplicative convolutions in strict $O(n)$ time.
3. **Number-Theoretic Floor Division (数论分块)** — answering multi-query GCD/LCM sums in $`O(\sqrt{n})`$ per query.
4. **High-Dimensional & Sublinear Extensions** — Dirichlet prefix/suffix sums in $`O(N \log \log N)`$, Du's sieve (杜教筛) in $`O(n^{2/3})`$, and Rota's poset generalization unifying number theory with Inclusion-Exclusion and SOS DP.

### Calibration to Your Verdict Profile & Preferred Language

- **Language:** `C++23 (GCC 14-64)` accounts for 115 of your 126 submissions (91.3%). All reference templates in Section 5 use idiomatic `C++23` (`std::int64_t`, `std::int8_t`, `std::span`, `constexpr`, zero-overhead abstractions).
- **Dominant Failure Mode (`WRONG_ANSWER`: 52/126 submissions, 41.3%):** Möbius inversion problems are notorious for silent `WRONG_ANSWER` bugs even when the mathematical derivation is 100% correct — specifically negative modular residues caused by $`\mu(d) = -1`$, 32-bit overflow inside floor-division products $`\lfloor n/l \rfloor \cdot \lfloor m/l \rfloor`$, and subtle off-by-one bounds in 2D inclusion-exclusion.
- **Secondary Failure Modes (`RUNTIME_ERROR`: 4, `TIME_LIMIT_EXCEEDED`: 4):** Division-by-zero when iterating past $`\min(n, m)`$ in 2D floor division triggers `SIGFPE`, while missing the `break` statement in Euler's sieve or using `std::unordered_map` in Du's sieve causes `TLE`. Section 5 includes a targeted guardrail checklist and built-in brute-force stress tests for every component.

---

## 2. Progressive Intuition (Hint-First Walkthrough)

Before introducing formal rings or Dirichlet inverses, let us build the entire mechanism from scratch on the canonical motivating problem:

> **Motivating Problem:** Given $`1 \le n, m \le 10^5`$ (up to $`10^5`$ queries), count the number of coprime pairs $`(i, j)`$ with $`1 \le i \le n`$, $`1 \le j \le m`$, and $`\gcd(i, j) = 1`$:
>
> ```math
> F(n, m) = \sum_{i=1}^{n} \sum_{j=1}^{m} [\gcd(i, j) = 1].
> ```

### Stage 1 — Observation: Coprimality Is Prime-Level Inclusion-Exclusion

Saying $`\gcd(i, j) = 1`$ is equivalent to saying **no prime** $p$ divides both $i$ and $j$.
For a fixed integer $d$, counting pairs $`(i, j)`$ where $`d \mid i`$ and $`d \mid j`$ is trivial: there are $`\lfloor n / d \rfloor`$ multiples of $d$ in $`[1, n]`$ and $`\lfloor m / d \rfloor`$ multiples of $d$ in $`[1, m]`$, giving exactly $`\lfloor n / d \rfloor \lfloor m / d \rfloor`$ pairs.

Applying the Inclusion-Exclusion Principle over all primes $`p \le \min(n, m)`$:

- Start with all pairs ($`d = 1`$): $`+1 \cdot \lfloor n/1 \rfloor \lfloor m/1 \rfloor`$.
- Subtract pairs sharing a prime factor $p$: $`-1 \cdot \lfloor n/p \rfloor \lfloor m/p \rfloor`$.
- Add back pairs sharing two distinct primes $`p_1 p_2`$: $`+1 \cdot \lfloor n/(p_1 p_2) \rfloor \lfloor m/(p_1 p_2) \rfloor`$.
- Subtract pairs sharing three distinct primes $`p_1 p_2 p_3`$: $`-1 \cdot \lfloor n/(p_1 p_2 p_3) \rfloor \lfloor m/(p_1 p_2 p_3) \rfloor`$.
- Numbers divisible by a square $`p^2`$ never appear as a subset product of distinct primes, so their coefficient is $`0`$.

That exact inclusion-exclusion weight is the **Möbius function** $`\mu(d)`$!

### Stage 2 — Reformulation: Swap the Order of Summation

Instead of thinking of PIE as a messy subset sum over primes, encapsulate it in one algebraic identity:

```math
[\gcd(i, j) = 1] = \sum_{d \mid \gcd(i, j)} \mu(d).
```

Substitute this into $`F(n, m)`$ and swap the summation order so $d$ is on the outside:

```math
F(n, m) = \sum_{i=1}^{n} \sum_{j=1}^{m} \sum_{d \mid i,\; d \mid j} \mu(d) = \sum_{d=1}^{\min(n, m)} \mu(d) \left\lfloor \frac{n}{d} \right\rfloor \left\lfloor \frac{m}{d} \right\rfloor.
```

In two lines of algebra, an $`O(nm)`$ nested loop collapsed into an $`O(\min(n, m))`$ single loop.

### Stage 3 — Acceleration: Floor Quotients Are Piecewise Constant

For $`10^5`$ queries, $`O(n)`$ per query is still too slow ($`10^{10}`$ operations). Observe what happens as $d$ grows from $1$ to $n$: for large $d$, $`\lfloor n / d \rfloor`$ stays constant across huge contiguous intervals $`[l, r]`$. For example, when $`n = 100`$, every $`d \in [51, 100]`$ gives $`\lfloor 100 / d \rfloor = 1`$, and every $`d \in [34, 50]`$ gives $`\lfloor 100 / d \rfloor = 2`$.

If both $`\lfloor n / d \rfloor`$ and $`\lfloor m / d \rfloor`$ are constant on an interval $`d \in [l, r]`$, we can factor them out:

```math
\sum_{d=l}^{r} \mu(d) \left\lfloor \frac{n}{d} \right\rfloor \left\lfloor \frac{m}{d} \right\rfloor = \left\lfloor \frac{n}{l} \right\rfloor \left\lfloor \frac{m}{l} \right\rfloor \cdot \bigl(M(r) - M(l - 1)\bigr),
```

where $`M(x) = \sum_{k=1}^{x} \mu(k)`$ is a precomputed prefix-sum array. Because $`\lfloor n / d \rfloor`$ takes at most $`2\sqrt{n}`$ distinct values, there are at most $`2(\sqrt{n} + \sqrt{m})`$ intervals — reducing each query to $`O(\sqrt{n} + \sqrt{m})`$.

### Stage 4 — Abstraction: Dirichlet Convolution as Divisibility Algebra

Generalizing beyond coprime pairs: whenever a problem asks for an "exact" quantity $`f(k)`$ (e.g., pairs or subsequences with $`\gcd = k`$), it is almost always far easier to count the "at-least / multiple" quantity $`g(k)`$ (pairs or subsequences with $`k \mid \gcd`$). The relation $`g(k) = \sum_{k \mid d} f(d)`$ is inverted directly by $`\mu`$:

```math
f(k) = \sum_{k \mid d} \mu\!\left(\frac{d}{k}\right) g(d).
```

This single pattern — **count multiples** $g$, **invert via** $`\mu`$ **to recover exact GCD** $f$ — solves the vast majority of Codeforces 1800–2400 Möbius problems.

---

## 3. Formal Theory & Proofs

All definitions, theorems, and proofs below follow **OI Wiki** ([莫比乌斯反演](https://oi-wiki.org/math/number-theory/mobius/), [狄利克雷卷积](https://oi-wiki.org/math/number-theory/dirichlet/), [筛法](https://oi-wiki.org/math/number-theory/sieve/), [数论分块](https://oi-wiki.org/math/number-theory/sqrt-decomposition/)) and Chinese National Team papers by **贾志鹏 (2009)**, **王迪 (2013)**, and **任之洲 (2016)**.

### 3.1 Arithmetic & Multiplicative Functions

- **Definition (Arithmetic Function):** Any map $`f : \mathbb{Z}^+ \to \mathbb{C}`$.
- **Definition (Multiplicative Function):** An arithmetic function $f$ not identically zero (hence $`f(1) = 1`$) such that for all coprime positive integers $a, b$ ($`\gcd(a, b) = 1`$):

```math
f(ab) = f(a) f(b).
```

- **Definition (Completely Multiplicative Function):** A multiplicative function satisfying $`f(ab) = f(a) f(b)`$ for **all** $`a, b \in \mathbb{Z}^+`$.

By the Fundamental Theorem of Arithmetic, any multiplicative function $f$ is uniquely determined by its values on prime powers $`p^k`$: for $`n = \prod_{i=1}^{r} p_i^{e_i}`$,

```math
f(n) = \prod_{i=1}^{r} f(p_i^{e_i}).
```

| Function | Notation | Definition | Value at $`p^k`$ ($`k \ge 1`$) | Multiplicative? | Completely Mult.? |
| --- | --- | --- | --- | --- | --- |
| Convolution Identity | $`\varepsilon(n)`$ | $`[n = 1]`$ | $`0`$ | Yes | Yes |
| Constant-1 | $`\mathbf{1}(n)`$ | $`1`$ | $`1`$ | Yes | Yes |
| Identity | $`\mathrm{id}(n)`$ | $`n`$ | $`p^k`$ | Yes | Yes |
| $k$-th Power | $`\mathrm{id}_k(n)`$ | $`n^k`$ | $`p^{ke}`$ (at $`p^e`$) | Yes | Yes |
| Divisor Count | $`d(n)`$ / $`\sigma_0(n)`$ | $`\sum_{t \mid n} 1`$ | $`k + 1`$ | Yes | No |
| Divisor Sum | $`\sigma(n)`$ / $`\sigma_1(n)`$ | $`\sum_{t \mid n} t`$ | $`\frac{p^{k+1}-1}{p-1}`$ | Yes | No |
| Euler's Totient | $`\varphi(n)`$ | $`\sum_{i=1}^{n} [\gcd(i, n) = 1]`$ | $`p^k - p^{k-1}`$ | Yes | No |
| Möbius Function | $`\mu(n)`$ | See §3.3 | $`-1`$ if $`k=1`$, else $`0`$ | Yes | No |

### 3.2 Dirichlet Convolution & Algebraic Structure

**Definition:** Given arithmetic functions $f$ and $g$, their **Dirichlet convolution** $`f * g`$ is defined by

```math
(f * g)(n) = \sum_{d \mid n} f(d) g\!\left(\frac{n}{d}\right) = \sum_{ab = n} f(a) g(b).
```

**Theorem 3.1 (Ring & Group Properties):** The set of arithmetic functions with pointwise addition and Dirichlet convolution forms a commutative ring with identity $`\varepsilon`$:

1. **Commutativity:** $`f * g = g * f`$.
2. **Associativity:** $`(f * g) * h = f * (g * h)`$ (both sides equal $`\sum_{abc = n} f(a) g(b) h(c)`$).
3. **Distributivity over addition:** $`f * (g + h) = f * g + f * h`$.
4. **Identity:** $`(f * \varepsilon)(n) = \sum_{d \mid n} f(d) [n/d = 1] = f(n)`$.
5. **Distributivity of a completely multiplicative function $h$ over convolution:**

```math
(h \cdot f) * (h \cdot g) = h \cdot (f * g).
```

*Proof of (5):* For any $`n \ge 1`$, since $h$ is completely multiplicative, $`h(d) h(n/d) = h(n)`$ for every divisor $`d \mid n`$, regardless of whether $d$ and $`n/d`$ are coprime:

```math
\bigl((h \cdot f) * (h \cdot g)\bigr)(n) = \sum_{d \mid n} h(d) f(d) h\!\left(\frac{n}{d}\right) g\!\left(\frac{n}{d}\right) = h(n) \sum_{d \mid n} f(d) g\!\left(\frac{n}{d}\right) = \bigl(h \cdot (f * g)\bigr)(n).
```

**Theorem 3.2 (Closure of Multiplicative Functions — OI Wiki):** If $f$ and $g$ are multiplicative, then $`h = f * g`$ is multiplicative.

*Proof:* Let $`\gcd(a, b) = 1`$. Every divisor $`d \mid ab`$ factors uniquely as $`d = d_1 d_2`$ with $`d_1 \mid a`$, $`d_2 \mid b`$, and $`\gcd(d_1, d_2) = \gcd(a/d_1, b/d_2) = 1`$. Therefore:

```math
h(ab) = \sum_{d_1 \mid a} \sum_{d_2 \mid b} f(d_1 d_2) g\!\left(\frac{a}{d_1} \cdot \frac{b}{d_2}\right) = \left(\sum_{d_1 \mid a} f(d_1) g\!\left(\frac{a}{d_1}\right)\right)\left(\sum_{d_2 \mid b} f(d_2) g\!\left(\frac{b}{d_2}\right)\right) = h(a) h(b).
```

**Theorem 3.3 (Dirichlet Inverse):** An arithmetic function $f$ admits a unique Dirichlet inverse $`f^{-1}`$ (satisfying $`f * f^{-1} = \varepsilon`$) if and only if $`f(1) \ne 0`$, given recursively by:

```math
f^{-1}(1) = \frac{1}{f(1)}, \qquad f^{-1}(n) = -\frac{1}{f(1)} \sum_{\substack{d \mid n \\ d > 1}} f(d) f^{-1}\!\left(\frac{n}{d}\right) \quad (n > 1).
```

Moreover, if $f$ is multiplicative, then $`f^{-1}`$ is also multiplicative. (Thus the multiplicative functions form an abelian group under Dirichlet convolution!)

**Essential Convolution Identities (Memorize These):**

```math
\begin{aligned}
\mu * \mathbf{1} &= \varepsilon, & \varphi * \mathbf{1} &= \mathrm{id}, & \mathrm{id} * \mu &= \varphi, \\
\mathbf{1} * \mathbf{1} &= d = \sigma_0, & \mathrm{id} * \mathbf{1} &= \sigma = \sigma_1, & \mathrm{id}_k * \mathbf{1} &= \sigma_k, \\
d * \mu &= \mathbf{1}, & \sigma * \mu &= \mathrm{id}, & (\mu \cdot \mathrm{id}) * \mathrm{id} &= \varepsilon, \\
(\varphi \cdot \mathrm{id}) * \mathrm{id} &= \mathrm{id}_2, & (\varphi \cdot \mathrm{id}_2) * \mathrm{id}_2 &= \mathrm{id}_3.
\end{aligned}
```

### 3.3 The Möbius Function & Fundamental Identity

**Definition:** For $`n \in \mathbb{Z}^+`$, the **Möbius function** $`\mu(n)`$ is defined by

```math
\mu(n) = \begin{cases}
1, & n = 1, \\
0, & \text{if } p^2 \mid n \text{ for some prime } p, \\
(-1)^r, & \text{if } n = p_1 p_2 \cdots p_r \text{ for distinct primes } p_1, \dots, p_r.
\end{cases}
```

**Theorem 3.4 (Fundamental Identity):** For all $`n \in \mathbb{Z}^+`$,

```math
\sum_{d \mid n} \mu(d) = [n = 1] = \varepsilon(n), \qquad \text{i.e., } \mu * \mathbf{1} = \varepsilon.
```

- **Proof 1 (Binomial Theorem — OI Wiki):** For $`n = 1`$, $`\mu(1) = 1`$. For $`n > 1`$, write $`n = p_1^{e_1} \cdots p_r^{e_r}`$ ($`r \ge 1`$, $`e_i \ge 1`$). Divisors containing a squared prime factor contribute $0$, leaving only the $`2^r`$ square-free divisors formed by subsets of $`\{p_1, \dots, p_r\}`$:

```math
\sum_{d \mid n} \mu(d) = \sum_{i=0}^{r} \binom{r}{i} (-1)^i = (1 - 1)^r = 0.
```

- **Proof 2 (Multiplicativity):** Both $`\mu`$ and $`\mathbf{1}`$ are multiplicative, so $`h = \mu * \mathbf{1}`$ is multiplicative by Theorem 3.2. On any prime power $`p^k`$ ($`k \ge 1`$):

```math
h(p^k) = \mu(1) + \mu(p) + \mu(p^2) + \cdots + \mu(p^k) = 1 + (-1) + 0 + \cdots + 0 = 0.
```

Hence $`h(n) = [n = 1] = \varepsilon(n)`$, proving that $`\mu = \mathbf{1}^{-1}`$ is the unique Dirichlet inverse of $`\mathbf{1}`$.

**Corollary (GCD Indicator Trick):** Substituting $`n = \gcd(i, j)`$ into Theorem 3.4 gives the single most-used identity in competitive programming number theory:

```math
[\gcd(i, j) = 1] = \varepsilon(\gcd(i, j)) = \sum_{d \mid \gcd(i, j)} \mu(d) = \sum_{d \mid i,\; d \mid j} \mu(d).
```

### 3.4 Möbius Inversion Theorem (Divisor Form & Multiple Form)

**Theorem 3.5 (Divisor Form / 约数形式):** For arithmetic functions $f, g$:

```math
g(n) = \sum_{d \mid n} f(d) \quad (\forall n \ge 1) \iff f(n) = \sum_{d \mid n} \mu(d) g\!\left(\frac{n}{d}\right) = \sum_{d \mid n} \mu\!\left(\frac{n}{d}\right) g(d) \quad (\forall n \ge 1).
```

*Proof via Dirichlet Convolution (OI Wiki):* The forward statement is $`g = f * \mathbf{1}`$. Convolving both sides with $`\mu`$ yields

```math
g * \mu = (f * \mathbf{1}) * \mu = f * (\mathbf{1} * \mu) = f * \varepsilon = f.
```

Conversely, if $`f = g * \mu`$, convolving both sides with $`\mathbf{1}`$ yields $`f * \mathbf{1} = g * (\mu * \mathbf{1}) = g * \varepsilon = g`$.

*Proof via Direct Summation:*

```math
\sum_{d \mid n} \mu(d) g\!\left(\frac{n}{d}\right) = \sum_{d \mid n} \mu(d) \sum_{k \mid \frac{n}{d}} f(k) = \sum_{k \mid n} f(k) \sum_{d \mid \frac{n}{k}} \mu(d) = \sum_{k \mid n} f(k) \left[\frac{n}{k} = 1\right] = f(n).
```

**Theorem 3.6 (Multiple Form / 倍数形式):** Suppose $`f(k) = 0`$ for all $`k > N`$ (finite support, standard in competitive programming). Then:

```math
g(n) = \sum_{n \mid d} f(d) = \sum_{k=1}^{\lfloor N/n \rfloor} f(kn) \iff f(n) = \sum_{n \mid d} \mu\!\left(\frac{d}{n}\right) g(d) = \sum_{k=1}^{\lfloor N/n \rfloor} \mu(k) g(kn).
```

*Proof (OI Wiki):* Expanding the RHS and substituting $`t = km`$:

```math
\sum_{k=1}^{\lfloor N/n \rfloor} \mu(k) g(kn) = \sum_{k=1}^{\lfloor N/n \rfloor} \mu(k) \sum_{m=1}^{\lfloor N/(kn) \rfloor} f(kmn) = \sum_{t=1}^{\lfloor N/n \rfloor} f(tn) \sum_{k \mid t} \mu(k) = \sum_{t=1}^{\lfloor N/n \rfloor} f(tn) [t = 1] = f(n).
```

### 3.5 Linear Sieve (Euler Sieve) Correctness & $O(n)$ Complexity

**Primary Sources:** [OI Wiki — 筛法](https://oi-wiki.org/math/number-theory/sieve/), **贾志鹏 (Jia Zhipeng, 2009)**《线性筛法与积性函数》.

**Invariant:** Every composite integer $`m \le n`$ is marked **at most once — and in fact exactly once** — when $`m = i \cdot p`$ where $`p = \mathrm{spf}(m)`$ is the smallest prime factor of $m$ and $`i = m / p`$.

- Loop $`i = 2, \dots, n`$. If $i$ is unmarked, append $i$ to `primes` and set base prime values ($`\mu(i) = -1`$, $`\varphi(i) = i - 1`$).
- For each prime $`p \in \text{primes}`$ with $`i \cdot p \le n`$:
  - Mark $`i \cdot p`$ as composite.
  - **Case 1 ($`p \nmid i`$):** Then $`p < \mathrm{spf}(i)`$, so $`\gcd(i, p) = 1`$. By multiplicativity:
    - $`\mu(ip) = -\mu(i)`$, $`\varphi(ip) = \varphi(i) \cdot (p - 1)`$, and in general $`f(ip) = f(i) \cdot f(p)`$.
  - **Case 2 ($`p \mid i`$):** Then $`p = \mathrm{spf}(i)`$, so $`p^2 \mid ip`$:
    - $`\mu(ip) = 0`$, $`\varphi(ip) = \varphi(i) \cdot p`$.
    - **Immediately `break`:** Any subsequent prime $`p' > p`$ satisfies $`\mathrm{spf}(i \cdot p') = \mathrm{spf}(i) = p < p'`$, so $`i \cdot p'`$ will instead be visited later as $`(i p' / p) \cdot p`$.

**Complexity Proof:** Each composite $`m \le n`$ is marked once via its unique factorization $`m = (m / \mathrm{spf}(m)) \cdot \mathrm{spf}(m)`$, so the inner loop executes at most $`n - 1`$ times in total. Time and space are strictly $O(n)$.

**General Multiplicative Sieve (Jia Zhipeng 2009):** To sieve **any** multiplicative function $f$ in $O(n)$ (e.g., $`h = \mu * \mathrm{id}_k`$ or $`f(p^e) = p^e(1 - p)`$), store $`\mathrm{low}[i] = \mathrm{spf}(i)^e`$, the maximal power of $`\mathrm{spf}(i)`$ dividing $i$:

- Prime $i$: $`\mathrm{low}[i] = i`$, evaluate $`f(i)`$ directly.
- $`p \nmid i`$: $`\mathrm{low}[ip] = p`$, $`f(ip) = f(i) \cdot f(p)`$.
- $`p \mid i`$: $`\mathrm{low}[ip] = \mathrm{low}[i] \cdot p`$.
  - If $`\mathrm{low}[ip] = ip`$, then $`ip`$ is a pure prime power $`p^e`$; evaluate $`f(p^e)`$ directly.
  - Else $`\gcd(ip / \mathrm{low}[ip], \mathrm{low}[ip]) = 1`$, so $`f(ip) = f(ip / \mathrm{low}[ip]) \cdot f(\mathrm{low}[ip])`$.

### 3.6 Number-Theoretic Floor Division (数论分块) Proofs

**Primary Source:** [OI Wiki — 数论分块](https://oi-wiki.org/math/number-theory/sqrt-decomposition/).

**Lemma 3.7 (Distinct-Quotients Bound):** For any positive integer $n$,

```math
\left\lvert \left\{ \left\lfloor \frac{n}{i} \right\rfloor : 1 \le i \le n \right\} \right\rvert \le 2\lfloor \sqrt{n} \rfloor.
```

*Proof:* Split $i$ at $`\lfloor \sqrt{n} \rfloor`$. For $`1 \le i \le \lfloor \sqrt{n} \rfloor`$, there are at most $`\lfloor \sqrt{n} \rfloor`$ distinct inputs $i$, hence at most $`\lfloor \sqrt{n} \rfloor`$ values. For $`i > \lfloor \sqrt{n} \rfloor`$, we have $`1 \le \lfloor n / i \rfloor \le \lfloor \sqrt{n} \rfloor`$, hence at most $`\lfloor \sqrt{n} \rfloor`$ distinct outputs. Summing gives $`\le 2\lfloor \sqrt{n} \rfloor`$.

**Lemma 3.8 (Block Right-Endpoint Formula):** For $`1 \le l \le n`$, let $`q = \lfloor n / l \rfloor`$. The largest integer $r$ such that $`\lfloor n / r \rfloor = q`$ is

```math
r = \left\lfloor \frac{n}{\lfloor n / l \rfloor} \right\rfloor = \left\lfloor \frac{n}{q} \right\rfloor.
```

*Proof:* Since $`q \le n / l`$, we have $`l \le n / q`$, so $`l \le \lfloor n / q \rfloor`$. For any positive integer $`r'`$,

```math
\left\lfloor \frac{n}{r'} \right\rfloor \ge q \iff \frac{n}{r'} \ge q \iff r' \le \frac{n}{q} \iff r' \le \left\lfloor \frac{n}{q} \right\rfloor.
```

Because $`\lfloor n / r' \rfloor`$ is non-increasing in $`r'`$, the maximum $`r'`$ achieving $`\lfloor n / r' \rfloor = q`$ is precisely $`r = \lfloor n / q \rfloor`$.

**Multi-Dimensional Extension:** For $k$ upper bounds $`n_1, \dots, n_k`$, iterate $l$ from $1$ to $`L = \min(n_1, \dots, n_k)`$, setting

```math
r = \min_{1 \le j \le k} \left\lfloor \frac{n_j}{\lfloor n_j / l \rfloor} \right\rfloor.
```

Each $`\lfloor n_j / i \rfloor`$ changes value at most $`2\sqrt{n_j}`$ times, so the total number of blocks is $`O\!\left(\sum_{j=1}^k \sqrt{n_j}\right)`$.

**Lemma 3.9 (Floor-Division Nesting Identity):** For all positive integers $n, a, b$,

```math
\left\lfloor \frac{\lfloor n / a \rfloor}{b} \right\rfloor = \left\lfloor \frac{n}{ab} \right\rfloor.
```

*Proof:* Write $`n = q(ab) + r`$ with $`0 \le r < ab`$, and $`r = s a + t`$ with $`0 \le t < a`$ and $`0 \le s < b`$. Then $`\lfloor n / a \rfloor = qb + s`$, and dividing by $b$ yields $`\lfloor (qb + s)/b \rfloor = q = \lfloor n / (ab) \rfloor`$.

---

## 4. Variants, Extensions & Constant-Factor Optimizations

### 4.1 The 6 Canonical Möbius Reduction Patterns

Assume $`n \le m`$ without loss of generality.

#### Pattern 1: Coprime Pairs & 2D Rectangle Inclusion-Exclusion (`Luogu P3455`, `P2522`)

For $`\sum_{i=1}^n \sum_{j=1}^m [\gcd(i, j) = k]`$, divide both indices by $k$:

```math
F(n, m, k) = \sum_{i=1}^{\lfloor n/k \rfloor} \sum_{j=1}^{\lfloor m/k \rfloor} [\gcd(i, j) = 1] = \sum_{d=1}^{\lfloor n/k \rfloor} \mu(d) \left\lfloor \frac{n}{kd} \right\rfloor \left\lfloor \frac{m}{kd} \right\rfloor.
```

For general ranges $`a \le i \le b,\; c \le j \le d`$ (`P2522`), apply 2D prefix inclusion-exclusion:

```math
\mathrm{ans} = F(b, d, k) - F(a - 1, d, k) - F(b, c - 1, k) + F(a - 1, c - 1, k).
```

#### Pattern 2: The $`T = dp`$ Substitution Trick (`Luogu P2257` YY的GCD)

Count pairs $`(i, j)`$ with $`\gcd(i, j) \in \mathbb{P}`$ (prime):

```math
\begin{aligned}
\sum_{p \in \mathbb{P}} \sum_{d=1}^{\lfloor n/p \rfloor} \mu(d) \left\lfloor \frac{n}{dp} \right\rfloor \left\lfloor \frac{m}{dp} \right\rfloor
&= \sum_{T=1}^{n} \left\lfloor \frac{n}{T} \right\rfloor \left\lfloor \frac{m}{T} \right\rfloor \underbrace{\sum_{p \mid T,\; p \in \mathbb{P}} \mu\!\left(\frac{T}{p}\right)}_{g(T)}.
\end{aligned}
```

**Why $`T = dp`$ is critical:** Without substitution, looping over primes $p$ and doing floor division inside costs $`O(\pi(n)\sqrt{n})`$ per query (TLE!). Collapsing $`T = dp`$ reduces each query to a **single** $`O(\sqrt{n})`$ floor-division loop once prefix sums of $`g(T)`$ are precomputed.

Even though $`g(T)`$ is **not multiplicative**, it can still be sieved in $O(n)$ time inside Euler's linear sieve:

- If $i$ is prime: $`g(i) = \mu(1) = 1`$.
- If $`p \nmid i`$: $`g(ip) = \mu(i) - g(i)`$ (new prime $p$ contributes $`\mu(i)`$, while each existing prime $`q \mid i`$ has $`\mu(ip/q) = -\mu(i/q)`$).
- If $`p \mid i`$: $`g(ip) = \mu(i)`$ (for $`q \ne p`$, $`p^2 \mid ip/q \implies \mu(ip/q) = 0`$; only $`q = p`$ survives).

#### Pattern 3: Arbitrary Function of GCD via Convolution ($`\sum f(\gcd(i, j))`$)

For any arithmetic function $f$, define $`h = f * \mu`$ (so $`f = h * \mathbf{1}`$ by Möbius inversion):

```math
\sum_{i=1}^{n} \sum_{j=1}^{m} f(\gcd(i, j)) = \sum_{i=1}^{n} \sum_{j=1}^{m} \sum_{d \mid \gcd(i, j)} h(d) = \sum_{d=1}^{n} (f * \mu)(d) \left\lfloor \frac{n}{d} \right\rfloor \left\lfloor \frac{m}{d} \right\rfloor.
```

Setting $`f = \mathrm{id}`$ uses $`\mathrm{id} * \mu = \varphi`$, immediately yielding $`\sum_{i=1}^n \sum_{j=1}^m \gcd(i, j) = \sum_{d=1}^n \varphi(d) \lfloor n/d \rfloor \lfloor m/d \rfloor`$.

#### Pattern 4: Sum of LCMs (`Luogu P1829` Crash's Number Table)

Let $`S(x) = \frac{x(x+1)}{2}`$. Using $`\mathrm{lcm}(i, j) = \frac{ij}{\gcd(i, j)}`$ and $`T = dk`$:

```math
\begin{aligned}
\sum_{i=1}^{n} \sum_{j=1}^{m} \mathrm{lcm}(i, j)
&= \sum_{d=1}^{n} d \sum_{i=1}^{\lfloor n/d \rfloor} \sum_{j=1}^{\lfloor m/d \rfloor} ij \, [\gcd(i, j) = 1] \\
&= \sum_{d=1}^{n} d \sum_{k=1}^{\lfloor n/d \rfloor} \mu(k) k^2 \, S\!\left(\left\lfloor \frac{n}{dk} \right\rfloor\right) S\!\left(\left\lfloor \frac{m}{dk} \right\rfloor\right) \\
&= \sum_{T=1}^{n} S\!\left(\left\lfloor \frac{n}{T} \right\rfloor\right) S\!\left(\left\lfloor \frac{m}{T} \right\rfloor\right) \underbrace{T \sum_{k \mid T} k \mu(k)}_{h(T)}.
\end{aligned}
```

Here $`h(T) = T \cdot (\mathrm{id} \cdot \mu * \mathbf{1})(T)`$ is multiplicative with $`h(p^e) = p^e (1 - p)`$, so its prefix sums can be sieved in $O(n)$ via Jia Zhipeng's general sieve, answering queries in $`O(\sqrt{n})`$.

#### Pattern 5: Sum of Divisor Counts of Products (`Luogu P3327` [SDOI2015] 约数个数和)

**Theorem 4.1 (OI Wiki):** For all positive integers $i, j$:

```math
d(ij) = \sum_{x \mid i} \sum_{y \mid j} [\gcd(x, y) = 1].
```

*Proof:* For each prime $p$ with $`p^a \parallel i`$ and $`p^b \parallel j`$, the exponent of $p$ in $ij$ is $`a + b`$, contributing a factor of $`a + b + 1`$ to $`d(ij)`$. On the RHS, coprimality of $x, y$ means $`(\nu_p(x), \nu_p(y))`$ has at least one zero coordinate: $`(0, 0)`$, $`(u, 0)`$ for $`1 \le u \le a`$, or $`(0, v)`$ for $`1 \le v \le b`$ — exactly $`1 + a + b`$ valid pairs. Multiplying over all primes proves the identity.

Applying Möbius inversion to $`[\gcd(x, y) = 1]`$:

```math
\sum_{i=1}^{n} \sum_{j=1}^{m} d(ij) = \sum_{k=1}^{n} \mu(k) \, D\!\left(\left\lfloor \frac{n}{k} \right\rfloor\right) D\!\left(\left\lfloor \frac{m}{k} \right\rfloor\right), \qquad D(x) = \sum_{t=1}^{x} \left\lfloor \frac{x}{t} \right\rfloor = \sum_{t=1}^{x} d(t).
```

#### Pattern 6: Multiple-Form Array / Subsequence GCD Inversion (`CF 803F`, `1900D`, `1559E`)

Given an array $`a_1, \dots, a_n \le V`$, let $`c(d) = \sum_{i=1}^n [d \mid a_i]`$ be the count of multiples of $d$. Then $`g(d) = 2^{c(d)} - 1`$ counts non-empty subsequences whose GCD is a multiple of $d$. By Multiple-Form Möbius Inversion (Theorem 3.6):

```math
f(k) = \sum_{d=1}^{\lfloor V/k \rfloor} \mu(d) \, g(dk), \qquad f(1) = \sum_{d=1}^{V} \mu(d) \bigl(2^{c(d)} - 1\bigr).
```

### 4.2 Dirichlet Prefix / Suffix Sums in $`O(N \log \log N)`$

**Primary Source:** [OI Wiki — 狄利克雷卷积](https://oi-wiki.org/math/number-theory/dirichlet/).

Computing $`g(n) = \sum_{d \mid n} f(d)`$ (or $`c(d) = \sum_{d \mid x} \mathrm{cnt}[x]`$) for all $`1 \le n \le N`$ via a harmonic loop `for (d = 1..N) for (m = d; m <= N; m += d)` takes $`O(N \log N)`$ time.

View each integer $`n = \prod_k p_k^{e_k}`$ as a point $`(e_1, e_2, \dots)`$ in a high-dimensional grid indexed by primes. Then $`g = f * \mathbf{1}`$ is simply a **high-dimensional prefix sum**! Processing one prime axis $p$ at a time (analogous to SOS DP over prime axes):

| Transform | Formula | Prime-Axis Loop Order | Update |
| --- | --- | --- | --- |
| Dirichlet Prefix Sum ($`f * \mathbf{1}`$) | $`g(n) = \sum_{d \mid n} f(d)`$ | $`i = 1 \to \lfloor N/p \rfloor`$ (ascending) | `f[i * p] += f[i]` |
| Dirichlet Möbius Transform ($`g * \mu`$) | $`f(n) = \sum_{d \mid n} \mu(n/d) g(d)`$ | $`i = \lfloor N/p \rfloor \to 1`$ (descending) | `g[i * p] -= g[i]` |
| Dirichlet Suffix Sum | $`g(n) = \sum_{n \mid d \le N} f(d)`$ | $`i = \lfloor N/p \rfloor \to 1`$ (descending) | `f[i] += f[i * p]` |
| Dirichlet Suffix Inverse | $`f(n) = \sum_{n \mid d \le N} \mu(d/n) g(d)`$ | $`i = 1 \to \lfloor N/p \rfloor`$ (ascending) | `g[i] -= g[i * p]` |

By Mertens' second theorem, $`\sum_{p \le N} \lfloor N / p \rfloor = O(N \log \log N)`$ — a massive speedup when $`N = 2 \cdot 10^7`$ (as in `CF 1614D2`).

### 4.3 Du's Sieve (杜教筛) — $`O(n^{2/3})`$ Sublinear Prefix Sums

**Primary Sources:** [OI Wiki — 杜教筛](https://oi-wiki.org/math/number-theory/du/), **任之洲 (Ren Zhizhou, 2016)**《积性函数求和的几种方法》.

**Goal:** Compute $`S(n) = \sum_{i=1}^n f(i)`$ for $`n \le 10^{10}`$ (or $`2^{31}-1`$), where $O(n)$ linear sieving is impossible.

**Derivation:** Pick a helper function $g$ such that prefix sums of both $g$ and $`h = f * g`$ can be evaluated in $O(1)$ time. Summing $`(f * g)(i)`$ over $`1 \le i \le n`$:

```math
\sum_{i=1}^{n} (f * g)(i) = \sum_{i=1}^{n} \sum_{d \mid i} g(d) f\!\left(\frac{i}{d}\right) = \sum_{d=1}^{n} g(d) S\!\left(\left\lfloor \frac{n}{d} \right\rfloor\right) = g(1) S(n) + \sum_{d=2}^{n} g(d) S\!\left(\left\lfloor \frac{n}{d} \right\rfloor\right).
```

Solving for $`S(n)`$:

```math
g(1) S(n) = \sum_{i=1}^{n} (f * g)(i) - \sum_{d=2}^{n} g(d) S\!\left(\left\lfloor \frac{n}{d} \right\rfloor\right).
```

**Canonical Recurrences:**

- **Prefix sum of $`\mu`$ (`Luogu P4213`):** Take $`g = \mathbf{1}`$, $`\mu * \mathbf{1} = \varepsilon`$:

```math
M(n) = 1 - \sum_{d=2}^{n} M\!\left(\left\lfloor \frac{n}{d} \right\rfloor\right).
```

- **Prefix sum of $`\varphi`$ (`Luogu P4213`):** Take $`g = \mathbf{1}`$, $`\varphi * \mathbf{1} = \mathrm{id}`$:

```math
\Phi(n) = \frac{n(n+1)}{2} - \sum_{d=2}^{n} \Phi\!\left(\left\lfloor \frac{n}{d} \right\rfloor\right).
```

- **Prefix sum of $`i^2 \varphi(i)`$ (`Luogu P3768`):** Take $`g = \mathrm{id}_2`$. By Theorem 3.1(5), $`(\mathrm{id}_2 \cdot \varphi) * \mathrm{id}_2 = \mathrm{id}_2 \cdot (\varphi * \mathbf{1}) = \mathrm{id}_3`$, whose prefix sum is $`\bigl(\frac{n(n+1)}{2}\bigr)^2`$:

```math
S(n) = \left(\frac{n(n+1)}{2}\right)^2 - \sum_{d=2}^{n} d^2 \, S\!\left(\left\lfloor \frac{n}{d} \right\rfloor\right).
```

**Complexity Proof (Ren Zhizhou 2016):** Precompute $`S(1), \dots, S(B)`$ via Euler's linear sieve in $O(B)$ time, and memoize recursive states $`x > B`$. By Lemma 3.9 (floor-division nesting), every recursive argument has the form $`x = \lfloor n / k \rfloor`$. Thus there are at most $`\lfloor n / B \rfloor`$ memoized states $`x = \lfloor n / k \rfloor > B`$ ($`k = 1, \dots, \lfloor n / B \rfloor`$), each evaluated in $`O(\sqrt{x})`$ via floor division:

```math
T(n) = O(B) + \sum_{k=1}^{\lfloor n/B \rfloor} O\!\left(\sqrt{\frac{n}{k}}\right) = O(B) + O\!\left(\sqrt{n} \int_1^{n/B} t^{-1/2}\,\mathrm{d}t\right) = O\!\left(B + \frac{n}{\sqrt{B}}\right).
```

Setting $`B = n / \sqrt{B}`$ gives the optimal threshold $`B = \Theta(n^{2/3})`$, achieving $`O(n^{2/3})`$ time and $`O(n^{2/3})`$ space (compared to $`O(n^{3/4})`$ when $`B = 1`$).

> **When Du's Sieve Doesn't Apply (Min_25 Sieve Pointer):** If no simple helper $g$ yields an $O(1)$-summable $`f * g`$ (e.g., $`f(p^k) = p^k(p^k - 1)`$), **Min_25 Sieve** ([OI Wiki — Min_25 筛](https://oi-wiki.org/math/number-theory/min-25/), **朱震霆 (2018)**《一些特殊的数论函数求和问题》) computes $`\sum_{i=1}^n f(i)`$ in $`O(n^{3/4} / \log n)`$ time whenever $`f(p)`$ is a low-degree polynomial in $p$.

### 4.4 Generalized Möbius Inversion on Posets (Wang Di 2013)

**Primary Sources:** **王迪 (Wang Di, 2013)**《浅谈容斥原理》, [OI Wiki — 容斥原理](https://oi-wiki.org/math/combinatorics/inclusion-exclusion-principle/).

On any locally finite partially ordered set $`(P, \le)`$, the **incidence algebra** $`I(P)`$ defines convolution $`(\alpha * \beta)(x, y) = \sum_{x \le z \le y} \alpha(x, z)\beta(z, y)`$. The **zeta function** is $`\zeta(x, y) = [x \le y]`$, and its inverse $`\mu_P = \zeta^{-1}`$ satisfies $`\mu_P(x, x) = 1`$ and $`\sum_{x \le z \le y} \mu_P(x, z) = 0`$ for $`x < y`$. **Rota's Möbius Inversion Theorem** states:

```math
g(y) = \sum_{x \le y} f(x) \iff f(y) = \sum_{x \le y} \mu_P(x, y) g(x).
```

| Poset $`(P, \le)`$ | Poset Möbius Function $`\mu_P(x, y)`$ | Recovered Technique |
| --- | --- | --- |
| Boolean lattice $`(2^S, \subseteq)`$ | $`(-1)^{\lvert y \setminus x \rvert}`$ | Inclusion-Exclusion Principle / SOS DP |
| Divisibility poset $`(\mathbb{Z}^+, \mid)`$ | $`\mu(y / x)`$ | Number-Theoretic Möbius Inversion |
| Total order $`(\mathbb{Z}_{\ge 0}, \le)`$ | $`1`$ if $`y=x`$, $`-1`$ if $`y=x+1`$, else $`0`$ | Prefix Sums & Finite Differences |

### 4.5 Constant-Factor Optimizations

1. **Zero-Hash Memoization in Du's Sieve:** Because every recursive state $`x > B`$ equals $`\lfloor n / k \rfloor`$ for a unique integer $`k = \lfloor n / x \rfloor \in [1, \lfloor n / B \rfloor]`$, store memoized answers in a flat `std::vector` indexed by `k = n / x`! This eliminates hash-table overhead and collision hacks completely.
2. **Cache-Compact Sieve Arrays:** Store `mu` in `std::vector<std::int8_t>` and composite flags in `std::vector<std::uint8_t>` (not `int64_t`), cutting L2/L3 cache pressure by 8x for $`N = 10^7`$.
3. **Avoid Redundant Convolutions:** Whenever a problem asks for $`\sum \gcd(i, j)`$, use $`\mathrm{id} = \varphi * \mathbf{1}`$ directly instead of expanding $`\gcd(i, j) = \sum_k k [\gcd(i, j) = k]`$ and re-deriving $`\mathrm{id} * \mu = \varphi`$.

---

## 5. Idiomatic Reference Implementation (`C++23`) & Pitfall Guardrails

### 5.1 Contest-Ready `C++23` Library & Verification Harness

The following single-file `C++23` reference implementation covers all four core components — **Euler's Linear Sieve** (with Jia Zhipeng's general multiplicative sieve), **2D Floor Division**, **Dirichlet Prefix/Suffix Transforms** ($`O(N \log \log N)`$), and **Du's Sieve** ($`O(n^{2/3})`$) with zero-hash memoization — followed by a deterministic self-test harness.

```cpp
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>

namespace mobius {

using i64 = std::int64_t;
using i128 = __int128_t;

// 1. Euler's Linear Sieve: mu, phi, prefix sums, and Jia Zhipeng's general multiplicative sieve.
struct LinearSieve {
    int limit;
    std::vector<int> primes;
    std::vector<std::uint8_t> is_comp;
    std::vector<std::int8_t> mu;
    std::vector<int> phi;
    std::vector<int> low;          // Maximal power of spf(i) dividing i
    std::vector<i64> mu_pref;      // Prefix sum M(x) = sum_{i=1..x} mu(i)
    std::vector<i64> phi_pref;     // Prefix sum Phi(x) = sum_{i=1..x} phi(i)
    std::vector<i64> lcm_h;        // Example general multiplicative f: h(T) = T * sum_{k|T} k*mu(k)

    explicit LinearSieve(int n)
        : limit(n),
          is_comp(n + 1, 0),
          mu(n + 1, 0),
          phi(n + 1, 0),
          low(n + 1, 0),
          mu_pref(n + 1, 0),
          phi_pref(n + 1, 0),
          lcm_h(n + 1, 0) {
        primes.reserve(n / 10 + 16);
        mu[1] = 1;
        phi[1] = 1;
        low[1] = 1;
        lcm_h[1] = 1;

        for (int i = 2; i <= n; ++i) {
            if (!is_comp[i]) {
                primes.push_back(i);
                mu[i] = -1;
                phi[i] = i - 1;
                low[i] = i;
                lcm_h[i] = static_cast<i64>(i) * (1 - i);
            }
            for (int p : primes) {
                i64 m = static_cast<i64>(i) * p;
                if (m > n) break;
                int ip = static_cast<int>(m);
                is_comp[ip] = 1;

                if (i % p == 0) {
                    mu[ip] = 0;
                    phi[ip] = phi[i] * p;
                    low[ip] = low[i] * p;
                    if (low[ip] == ip) {
                        // Pure prime power p^e: h(p^e) = p^e * (1 - p)
                        lcm_h[ip] = static_cast<i64>(ip) * (1 - p);
                    } else {
                        lcm_h[ip] = lcm_h[ip / low[ip]] * lcm_h[low[ip]];
                    }
                    break;  // Crucial: guarantees each composite is marked once -> O(n)
                } else {
                    mu[ip] = static_cast<std::int8_t>(-mu[i]);
                    phi[ip] = phi[i] * (p - 1);
                    low[ip] = p;
                    lcm_h[ip] = lcm_h[i] * lcm_h[p];
                }
            }
        }

        for (int i = 1; i <= n; ++i) {
            mu_pref[i] = mu_pref[i - 1] + mu[i];
            phi_pref[i] = phi_pref[i - 1] + phi[i];
        }
    }

    // 2. 2D Floor Division: sum_{i=1..n} sum_{j=1..m} [gcd(i, j) == 1] in O(sqrt(min(n, m))).
    [[nodiscard]] i64 count_coprime_pairs(int n, int m) const {
        int lim = std::min(n, m);
        assert(lim <= limit);
        i64 ans = 0;
        for (int l = 1, r = 0; l <= lim; l = r + 1) {
            int qn = n / l;
            int qm = m / l;
            r = std::min(n / qn, m / qm);
            ans += (mu_pref[r] - mu_pref[l - 1]) * static_cast<i64>(qn) * static_cast<i64>(qm);
        }
        return ans;
    }

    // 3. O(N log log N) Dirichlet Prefix / Suffix Sums and their Möbius Inverses (1-indexed).
    void dirichlet_prefix_sum(std::vector<i64>& f) const {
        int n = static_cast<int>(f.size()) - 1;
        for (int p : primes) {
            if (p > n) break;
            for (int i = 1; i <= n / p; ++i) f[i * p] += f[i];
        }
    }

    void dirichlet_mobius_transform(std::vector<i64>& g) const {
        int n = static_cast<int>(g.size()) - 1;
        for (int p : primes) {
            if (p > n) break;
            for (int i = n / p; i >= 1; --i) g[i * p] -= g[i];
        }
    }

    void dirichlet_suffix_sum(std::vector<i64>& f) const {
        int n = static_cast<int>(f.size()) - 1;
        for (int p : primes) {
            if (p > n) break;
            for (int i = n / p; i >= 1; --i) f[i] += f[i * p];
        }
    }

    void dirichlet_suffix_inverse(std::vector<i64>& g) const {
        int n = static_cast<int>(g.size()) - 1;
        for (int p : primes) {
            if (p > n) break;
            for (int i = 1; i <= n / p; ++i) g[i] -= g[i * p];
        }
    }
};

// 4. Du's Sieve (O(n^(2/3))) with zero-hash array memoization indexed by k = N / x.
class DuSieve {
    const LinearSieve& sieve_;
    i64 target_n_ = 0;
    std::vector<i64> memo_mu_;
    std::vector<i64> memo_phi_;
    std::vector<std::uint8_t> vis_mu_;
    std::vector<std::uint8_t> vis_phi_;

    i64 solve_mu(i64 x) {
        if (x <= sieve_.limit) return sieve_.mu_pref[static_cast<std::size_t>(x)];
        std::size_t idx = static_cast<std::size_t>(target_n_ / x);
        if (vis_mu_[idx]) return memo_mu_[idx];

        i64 res = 1;
        for (i64 l = 2, r = 0; l <= x; l = r + 1) {
            i64 q = x / l;
            r = x / q;
            res -= (r - l + 1) * solve_mu(q);
        }
        vis_mu_[idx] = 1;
        return memo_mu_[idx] = res;
    }

    i64 solve_phi(i64 x) {
        if (x <= sieve_.limit) return sieve_.phi_pref[static_cast<std::size_t>(x)];
        std::size_t idx = static_cast<std::size_t>(target_n_ / x);
        if (vis_phi_[idx]) return memo_phi_[idx];

        // Use i128 to prevent overflow in x * (x + 1) / 2 when x > 3e9
        i128 res = static_cast<i128>(x) * (x + 1) / 2;
        for (i64 l = 2, r = 0; l <= x; l = r + 1) {
            i64 q = x / l;
            r = x / q;
            res -= static_cast<i128>(r - l + 1) * solve_phi(q);
        }
        vis_phi_[idx] = 1;
        return memo_phi_[idx] = static_cast<i64>(res);
    }

public:
    explicit DuSieve(const LinearSieve& sieve) : sieve_(sieve) {}

    [[nodiscard]] std::pair<i64, i64> query(i64 n) {
        target_n_ = n;
        std::size_t sz = static_cast<std::size_t>(n / sieve_.limit) + 2;
        memo_mu_.assign(sz, 0);
        memo_phi_.assign(sz, 0);
        vis_mu_.assign(sz, 0);
        vis_phi_.assign(sz, 0);
        return {solve_mu(n), solve_phi(n)};
    }
};

}  // namespace mobius

int main() {
    using namespace mobius;

    // Small-scale brute-force verification
    LinearSieve sieve(200000);

    // Check 1: Fundamental identity sum_{d|n} mu(d) == [n == 1]
    for (int n = 1; n <= 500; ++n) {
        int s = 0;
        for (int d = 1; d * d <= n; ++d) {
            if (n % d == 0) {
                s += sieve.mu[d];
                if (d * d != n) s += sieve.mu[n / d];
            }
        }
        assert(s == (n == 1 ? 1 : 0));
    }

    // Check 2: 2D floor division vs. O(nm) brute force
    for (int n : {1, 7, 37, 120}) {
        for (int m : {1, 13, 85, 150}) {
            i64 brute = 0;
            for (int i = 1; i <= n; ++i)
                for (int j = 1; j <= m; ++j)
                    brute += (std::gcd(i, j) == 1);
            assert(sieve.count_coprime_pairs(n, m) == brute);
        }
    }

    // Check 3: General multiplicative sieve h(T) = T * sum_{k|T} k * mu(k)
    for (int t = 1; t <= 300; ++t) {
        i64 brute = 0;
        for (int k = 1; k <= t; ++k)
            if (t % k == 0) brute += static_cast<i64>(k) * sieve.mu[k];
        assert(sieve.lcm_h[t] == static_cast<i64>(t) * brute);
    }

    // Check 4: Dirichlet Prefix/Suffix Sum + Möbius Inverse round-trip
    std::vector<i64> orig(501);
    for (int i = 1; i <= 500; ++i) orig[i] = (i * 17 + 3) % 97;
    auto a = orig;
    sieve.dirichlet_prefix_sum(a);
    sieve.dirichlet_mobius_transform(a);
    assert(a == orig);

    auto b = orig;
    sieve.dirichlet_suffix_sum(b);
    sieve.dirichlet_suffix_inverse(b);
    assert(b == orig);

    // Check 5: Du's Sieve with small precompute threshold B = 500 vs. exact LinearSieve(200000)
    LinearSieve small_sieve(500);
    DuSieve du(small_sieve);
    for (i64 test_n : {1000LL, 12345LL, 200000LL}) {
        auto [m_val, p_val] = du.query(test_n);
        assert(m_val == sieve.mu_pref[static_cast<std::size_t>(test_n)]);
        assert(p_val == sieve.phi_pref[static_cast<std::size_t>(test_n)]);
    }

    std::cout << "All Möbius, Floor-Division, Dirichlet-Transform, and Du-Sieve checks passed!\n";
    return 0;
}
```

### 5.2 Pitfall Guardrails (Tailored to `Raiden_Shougun`'s Verdict Distribution)

| # | Bug Pattern | Typical Verdict | Root Cause & Exact Fix |
| --- | --- | --- | --- |
| 1 | Negative modular residue from $`\mu(d) = -1`$ | `WRONG_ANSWER` | In C++, `-1 % MOD == -1`. Always normalize: `ans = (ans % MOD + MOD) % MOD;` or add `MOD` whenever `mu[d] == -1`. |
| 2 | 32-bit overflow in floor-division products | `WRONG_ANSWER` | `(n / l) * (m / l)` overflows `int` for $`n, m \ge 5 \cdot 10^4`$, and `x * (x + 1) / 2` overflows `int64_t` for $`x > 4.2 \cdot 10^9`$. Cast to `int64_t` (or `__int128_t` before `% MOD`). |
| 3 | Division by zero when `l > min(n, m)` | `RUNTIME_ERROR` (`SIGFPE`) | In 2D floor division, iterating `l <= max(n, m)` causes `n / l == 0`, so `n / (n / l)` divides by zero. Always cap at `lim = std::min(n, m)`. |
| 4 | Missing `break` in Euler's sieve | `WRONG_ANSWER` / `TIME_LIMIT_EXCEEDED` | Missing `break` after `if (i % p == 0)` marks composites multiple times (destroying $O(n)$ time) and corrupts `low[ip]` / multiplicative recurrences. |
| 5 | `std::unordered_map` in Du's sieve | `TIME_LIMIT_EXCEEDED` | Default `std::hash<int64_t>` has high constant factors and anti-hash collisions on Codeforces. Index memoization directly by `idx = target_n / x` in a flat `std::vector`. |
| 6 | Stress-testing before submission | Prevents `WRONG_ANSWER` | Always test your reduced formula against a 5-line $`O(n^2)`$ brute-force `std::gcd` loop for $`n, m \le 100`$ before submitting. Any sign, boundary, or convolution error surfaces immediately. |

---

## 6. Curated Topic Problemset (Personalized Practice Ladder)

All **13 problems** below are sourced across **Codeforces**, **Luogu**, and **QOJ**, and every Codeforces problem ID has been verified to have **zero overlap** with `solved_problem_ids` in `data/cf_profile.json`.

### Tier 1: Foundational / Warm-up (Lock In Sieve, Floor Division & Multiple-Form Inversion)

| Platform & Problem ID | Rating / Difficulty | Specific Variant / Sub-technique Tested | 1-Line Non-Spoiler Starting Hint |
| --- | --- | --- | --- |
| [Luogu P3455](https://www.luogu.com.cn/problem/P3455) (`[POI 2007] ZAP-Queries`) | 提高+/省选− (~CF 1800) | Direct $`\sum [\gcd(i, j) = d]`$ + 2D floor division | Divide both upper bounds by $d$ first, then group equal floor quotients with prefix sums of $`\mu`$. |
| [Luogu P2522](https://www.luogu.com.cn/problem/P2522) (`[HAOI2011] Problem b`) | 提高+/省选− (~CF 1800) | 2D rectangle inclusion-exclusion + Möbius + floor division | Decompose $`[a, b] \times [c, d]`$ into four prefix rectangles rooted at $`(1, 1)`$ before applying Pattern 1. |
| [Codeforces 803F](https://codeforces.com/problemset/problem/803/F) (`Coprime Subsequences`) | 2000 | Multiple-form Möbius inversion on array frequency multiples | Count multiples $`c(d)`$ of each $d$ in the array; every subset of those $`c(d)`$ elements has $`d \mid \gcd`$. |

### Tier 2: Core Target Band (1800–2200 CF / Classic Chinese OI Reductions)

| Platform & Problem ID | Rating / Difficulty | Specific Variant / Sub-technique Tested | 1-Line Non-Spoiler Starting Hint |
| --- | --- | --- | --- |
| [Codeforces 1900D](https://codeforces.com/problemset/problem/1900/D) (`Small GCD`) | 2000 | Sorting + divisor counting + $`\varphi`$ or multiple-form inversion | Sort the array so each element $`a_j`$ is the middle element of $`n - j`$ triples, then count pairs to its left sharing divisor $d$. |
| [Codeforces 900D](https://codeforces.com/problemset/problem/900/D) (`Unusual Sequences`) | 2000 | Divisor-form Möbius inversion on integer compositions | Check $`x \mid y`$ first, scale down to $`m = y / x`$, and invert the $`2^{d - 1}`$ compositions over divisors $`d \mid m`$. |
| [Luogu P2257](https://www.luogu.com.cn/problem/P2257) (`YY的GCD`) | 提高+/省选− (~CF 2000) | $`T = dp`$ substitution + $O(n)$ sieve for $`\sum_{p \mid T} \mu(T/p)`$ | Substitute $`T = dp`$ to pull the floor products outside the prime sum, then precompute prefix sums of $`g(T)`$. |
| [Codeforces 1559E](https://codeforces.com/problemset/problem/1559/E) (`Mocha and Stars`) | 2200 | Möbius inversion over $`\gcd = 1`$ coupled with prefix-sum DP | Fix $d$ with $`\mu(d) \ne 0`$, scale all bounds $`[l_i, r_i]`$ and sum limit $m$ by $d$, and run an $`O(n \cdot m / d)`$ DP. |
| [Luogu P1829](https://www.luogu.com.cn/problem/P1829) (`Crash的数字表格`) | 提高+/省选− (~CF 2200) | LCM-to-GCD reduction + $`T = dk`$ + multiplicative sieve | Rewrite $`\mathrm{lcm}(i, j) = ij / \gcd(i, j)`$, factor out $d$, and collapse $`T = dk`$ into a multiplicative function $`h(T)`$. |

### Tier 3: Stretch / Olympiad-Level (2300+ CF, Luogu 省选/NOI, QOJ ICPC)

| Platform & Problem ID | Rating / Difficulty | Specific Variant / Sub-technique Tested | 1-Line Non-Spoiler Starting Hint |
| --- | --- | --- | --- |
| [Codeforces 1614D2](https://codeforces.com/problemset/problem/1614/D2) (`Divan and Kostomuksha`) | 2300 | $`O(V \log \log V)`$ Dirichlet suffix sum + prime-transition DP | Compute multiple counts $`c(x)`$ via Dirichlet suffix sum, then transition `dp[x]` only from `dp[x * p]` for primes $p$. |
| [Luogu P3327](https://www.luogu.com.cn/problem/P3327) (`[SDOI2015] 约数个数和`) | 省选/NOI− (~CF 2300) | Identity $`d(ij) = \sum_{x \mid i, y \mid j} [\gcd(x, y) = 1]`$ + Möbius | Prove the coprime-divisor bijection for $`d(ij)`$, apply Möbius inversion, and precompute prefix sums $`D(x) = \sum_{t \le x} d(t)`$. |
| [Luogu P4213](https://www.luogu.com.cn/problem/P4213) (`【模板】杜教筛`) | 省选/NOI− (~CF 2400) | Sublinear $`O(n^{2/3})`$ Du's sieve for $`\sum \mu`$ and $`\sum \varphi`$ | Convolve both $`\mu`$ and $`\varphi`$ with $`\mathbf{1}`$, precompute up to $`B \approx 2 \cdot 10^6`$, and memoize by `N / x`. |
| [Luogu P3768](https://www.luogu.com.cn/problem/P3768) (`简单的数学题`) | 省选/NOI− (~CF 2500) | $`\sum ij\gcd(i, j)`$ reduced to $`\sum i^2 \varphi(i)`$ + Du's sieve | Replace $`\gcd(i, j)`$ with $`\sum_{d \mid \gcd(i, j)} \varphi(d)`$, then apply Du's sieve with helper $`g = \mathrm{id}_2`$. |
| [QOJ #5040](https://qoj.ac/problem/5040) (`Dirichlet k-th root`) | ICPC EC-Final 2019 (~CF 2600) | Formal Dirichlet series / Dirichlet convolution $k$-th root | Treat the array as a Dirichlet series with $`f(1) = 1`$ and invert the $k$-th power either via $`O(n \log n)`$ divisor recurrence or $`\exp / \ln`$. |

---

## 7. Primary Source Citations

### Tier 1: OI Wiki (Canonical Definitions, Proofs & Algorithms)
1. OI Wiki — 莫比乌斯反演: [https://oi-wiki.org/math/number-theory/mobius/](https://oi-wiki.org/math/number-theory/mobius/)
2. OI Wiki — 狄利克雷卷积: [https://oi-wiki.org/math/number-theory/dirichlet/](https://oi-wiki.org/math/number-theory/dirichlet/)
3. OI Wiki — 数论分块: [https://oi-wiki.org/math/number-theory/sqrt-decomposition/](https://oi-wiki.org/math/number-theory/sqrt-decomposition/)
4. OI Wiki — 筛法: [https://oi-wiki.org/math/number-theory/sieve/](https://oi-wiki.org/math/number-theory/sieve/)
5. OI Wiki — 杜教筛: [https://oi-wiki.org/math/number-theory/du/](https://oi-wiki.org/math/number-theory/du/)
6. OI Wiki — Min_25 筛: [https://oi-wiki.org/math/number-theory/min-25/](https://oi-wiki.org/math/number-theory/min-25/)
7. OI Wiki — 容斥原理: [https://oi-wiki.org/math/combinatorics/inclusion-exclusion-principle/](https://oi-wiki.org/math/combinatorics/inclusion-exclusion-principle/)

### Tier 2: Chinese National Team Papers (国家集训队论文)
1. 贾志鹏 (Jia Zhipeng), 2009 — 《线性筛法与积性函数》 (IOI 2009 中国国家集训队论文).
2. 王迪 (Wang Di), 2013 — 《浅谈容斥原理》 (IOI 2013 中国国家候选队论文集).
3. 任之洲 (Ren Zhizhou), 2016 — 《积性函数求和的几种方法》 (IOI 2016 中国国家候选队论文集).
4. 朱震霆 (Zhu Zhenting), 2018 — 《一些特殊的数论函数求和问题》 (IOI 2018 中国国家候选队论文集).

### Tier 3: Official Competitive Programming Judges
1. Codeforces Problemset & API: [https://codeforces.com/apiHelp](https://codeforces.com/apiHelp) (`803F`, `1900D`, `900D`, `1559E`, `1614D2`).
2. Luogu: [https://www.luogu.com.cn/](https://www.luogu.com.cn/) (`P3455`, `P2522`, `P2257`, `P1829`, `P3327`, `P4213`, `P3768`).
3. QOJ: [https://qoj.ac/](https://qoj.ac/) (`#5040`).

### Tier 4: International Cross-Checks & Research Notes
1. CP-Algorithms — Euler's Totient Function: [https://cp-algorithms.com/algebra/phi-function.html](https://cp-algorithms.com/algebra/phi-function.html)
2. CP-Algorithms — The Inclusion-Exclusion Principle: [https://cp-algorithms.com/combinatorics/inclusion-exclusion.html](https://cp-algorithms.com/combinatorics/inclusion-exclusion.html)
3. USACO Guide — Divisibility & Multiplicative Functions: [https://usaco.guide/gold/divisibility](https://usaco.guide/gold/divisibility), [https://usaco.guide/adv/multiplicative](https://usaco.guide/adv/multiplicative)
4. Workspace Raw Research Notes: [mobius-detail-theory-from-basics.md](../research/mobius-detail-theory-from-basics.md)
