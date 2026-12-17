# Primary-Source Research Notes: Möbius Function & Möbius Inversion (Detailed Theory from Basics)

- **Topic:** Möbius Function, Dirichlet Convolution, Möbius Inversion, Linear Sieve, Floor Division, Sublinear Summation, and Poset Generalization
- **Target Profile Context:** Codeforces `Raiden_Shougun` (Rating 1764, Expert; Recommended Practice Band: 1800–2000; Preferred Language: `C++23`)
- **Source Priority Order (`SPEC.md` §2.3):**
  1. OI Wiki (`https://oi-wiki.org/`)
  2. Chinese National Team Papers (国家集训队论文 / NOI & IOI China papers)
  3. Official Codeforces (`https://codeforces.com/`), Luogu (`https://www.luogu.com.cn/`), and QOJ (`https://qoj.ac/`)
  4. International Cross-Checks (CP-Algorithms, USACO Guide)

---

## 1. Foundations: Arithmetic & Multiplicative Functions

**Primary Sources:** [OI Wiki — 狄利克雷卷积](https://oi-wiki.org/math/number-theory/dirichlet/), [OI Wiki — 莫比乌斯反演](https://oi-wiki.org/math/number-theory/mobius/), 贾志鹏 (2009)《线性筛法与积性函数》.

### 1.1 Definitions

- **Arithmetic function (数论函数):** Any function $`f : \mathbb{Z}^+ \to \mathbb{C}`$ defined on the positive integers.
- **Multiplicative function (积性函数):** An arithmetic function $f$ not identically zero (equivalently $`f(1) = 1`$) such that for all positive integers $a, b$ with $`\gcd(a, b) = 1`$:

```math
f(ab) = f(a) f(b).
```

- **Completely multiplicative function (完全积性函数):** A multiplicative function satisfying $`f(ab) = f(a) f(b)`$ for **all** positive integers $a, b$ (without requiring coprimality).

By the Fundamental Theorem of Arithmetic, any multiplicative function $f$ is uniquely determined by its values on prime powers $`p^k`$: if $`n = \prod_{i=1}^{r} p_i^{e_i}`$, then

```math
f(n) = \prod_{i=1}^{r} f(p_i^{e_i}).
```

For a completely multiplicative function, $`f(p^e) = f(p)^e`$, so it is uniquely determined by its values on primes alone.

### 1.2 Canonical Arithmetic Functions

| Function | Notation | Definition | Multiplicative? | Completely Multiplicative? |
| --- | --- | --- | --- | --- |
| Unit / Identity for Convolution | $`\varepsilon(n)`$ | $`[n = 1]`$ (1 if $`n = 1`$, else 0) | Yes | Yes |
| Constant-1 Function | $`\mathbf{1}(n)`$ | $`1`$ for all $`n \ge 1`$ | Yes | Yes |
| Identity Function | $`\mathrm{id}(n)`$ | $`n`$ | Yes | Yes |
| $k$-th Power Function | $`\mathrm{id}_k(n)`$ | $`n^k`$ | Yes | Yes |
| Divisor Count Function | $`d(n)`$ or $`\sigma_0(n)`$ | $`\sum_{d \mid n} 1`$ | Yes | No |
| Divisor Sum Function | $`\sigma(n)`$ or $`\sigma_1(n)`$ | $`\sum_{d \mid n} d`$ | Yes | No |
| $k$-th Power Divisor Sum | $`\sigma_k(n)`$ | $`\sum_{d \mid n} d^k`$ | Yes | No |
| Euler's Totient Function | $`\varphi(n)`$ | $`\sum_{i=1}^{n} [\gcd(i, n) = 1]`$ | Yes | No |
| Möbius Function | $`\mu(n)`$ | $`1`$ if $`n=1`$; $`(-1)^r`$ if $`n = p_1 \cdots p_r`$ distinct primes; $`0`$ if $`p^2 \mid n`$ | Yes | No |

*Cross-check:* [CP-Algorithms — Euler's Totient Function](https://cp-algorithms.com/algebra/phi-function.html) confirms $`\varphi(p^k) = p^k - p^{k-1}`$ and the divisor sum $`\sum_{d \mid n} \varphi(d) = n`$.

---

## 2. Dirichlet Convolution & Algebraic Structure

**Primary Sources:** [OI Wiki — 狄利克雷卷积](https://oi-wiki.org/math/number-theory/dirichlet/), 任之洲 (2016)《积性函数求和的几种方法》.

### 2.1 Definition

For two arithmetic functions $f$ and $g$, their **Dirichlet convolution** $`f * g`$ is defined as:

```math
(f * g)(n) = \sum_{d \mid n} f(d) g\!\left(\frac{n}{d}\right) = \sum_{ab = n} f(a) g(b).
```

### 2.2 Algebraic Properties

1. **Commutativity:** $`f * g = g * f`$.
2. **Associativity:** $`(f * g) * h = f * (g * h)`$.
3. **Distributivity over pointwise addition:** $`f * (g + h) = f * g + f * h`$.
4. **Multiplicative identity:** $`f * \varepsilon = \varepsilon * f = f`$, since $`\sum_{d \mid n} f(d) [n/d = 1] = f(n)`$.
5. **Pointwise multiplication by a completely multiplicative function $h$ distributes over Dirichlet convolution:**

```math
(h \cdot f) * (h \cdot g) = h \cdot (f * g).
```

Proof:

```math
\bigl((h \cdot f) * (h \cdot g)\bigr)(n) = \sum_{d \mid n} h(d) f(d) h\!\left(\frac{n}{d}\right) g\!\left(\frac{n}{d}\right) = h(n) \sum_{d \mid n} f(d) g\!\left(\frac{n}{d}\right) = \bigl(h \cdot (f * g)\bigr)(n).
```

This property is heavily used in Du's sieve (e.g., $`(\mathrm{id} \cdot \mu) * \mathrm{id} = \mathrm{id} \cdot (\mu * \mathbf{1}) = \mathrm{id} \cdot \varepsilon = \varepsilon`$).

### 2.3 Closure of Multiplicative Functions

**Theorem:** If $f$ and $g$ are multiplicative, then $`h = f * g`$ is multiplicative.

**Proof (OI Wiki):** Let $`\gcd(a, b) = 1`$. Every divisor $d$ of $ab$ decomposes uniquely as $`d = d_1 d_2`$ with $`d_1 \mid a`$, $`d_2 \mid b`$, and $`\gcd(d_1, d_2) = \gcd(a/d_1, b/d_2) = 1`$. Therefore:

```math
h(ab) = \sum_{d_1 \mid a} \sum_{d_2 \mid b} f(d_1 d_2) g\!\left(\frac{a}{d_1} \cdot \frac{b}{d_2}\right) = \left(\sum_{d_1 \mid a} f(d_1) g\!\left(\frac{a}{d_1}\right)\right) \left(\sum_{d_2 \mid b} f(d_2) g\!\left(\frac{b}{d_2}\right)\right) = h(a) h(b).
```

### 2.4 Dirichlet Inverse

**Theorem:** An arithmetic function $f$ has a unique Dirichlet inverse $`f^{-1}`$ (satisfying $`f * f^{-1} = \varepsilon`$) if and only if $`f(1) \ne 0`$. Its values are given recursively by:

```math
f^{-1}(1) = \frac{1}{f(1)}, \qquad f^{-1}(n) = -\frac{1}{f(1)} \sum_{\substack{d \mid n \\ d > 1}} f(d) f^{-1}\!\left(\frac{n}{d}\right) \quad (n > 1).
```

Furthermore, if $f$ is multiplicative, then $`f^{-1}`$ is also multiplicative. In particular, the Möbius function $`\mu`$ is the **unique Dirichlet inverse** of the constant function $`\mathbf{1}`$.

### 2.5 Fundamental Dirichlet Convolution Identities

```math
\begin{aligned}
\mu * \mathbf{1} &= \varepsilon, \\
\varphi * \mathbf{1} &= \mathrm{id}, \\
\mathrm{id} * \mu &= \varphi, \\
\mathbf{1} * \mathbf{1} &= d = \sigma_0, \\
\mathrm{id} * \mathbf{1} &= \sigma = \sigma_1, \\
\mathrm{id}_k * \mathbf{1} &= \sigma_k, \\
d * \mu &= \mathbf{1}, \\
\sigma * \mu &= \mathrm{id}, \\
(\varphi \cdot \mathrm{id}) * \mathrm{id} &= \mathrm{id}_2, \\
(\mu \cdot \mathrm{id}) * \mathrm{id} &= \varepsilon.
\end{aligned}
```

---

## 3. The Möbius Function & Möbius Inversion Theorem

**Primary Sources:** [OI Wiki — 莫比乌斯反演](https://oi-wiki.org/math/number-theory/mobius/), 贾志鹏 (2009), 王迪 (2013).

### 3.1 Definition of $`\mu(n)`$

```math
\mu(n) = \begin{cases}
1, & n = 1, \\
0, & \text{if } p^2 \mid n \text{ for some prime } p, \\
(-1)^r, & \text{if } n = p_1 p_2 \cdots p_r \text{ for distinct primes } p_1, \dots, p_r.
\end{cases}
```

### 3.2 Proof of the Fundamental Identity $`\sum_{d \mid n} \mu(d) = [n = 1]`$

**Proof 1 (Binomial Theorem — OI Wiki):**
- For $`n = 1`$, $`\sum_{d \mid 1} \mu(d) = \mu(1) = 1`$.
- For $`n > 1`$, let $`n = p_1^{e_1} p_2^{e_2} \cdots p_r^{e_r}`$ ($`r \ge 1`$, $`e_i \ge 1`$). Any divisor $d$ containing a squared prime factor contributes $`\mu(d) = 0`$, so only square-free divisors (subsets of $`\{p_1, \dots, p_r\}`$) contribute:

```math
\sum_{d \mid n} \mu(d) = \sum_{i=0}^{r} \binom{r}{i} (-1)^i = (1 - 1)^r = 0.
```

**Proof 2 (Multiplicativity):** Since $`\mu`$ and $`\mathbf{1}`$ are multiplicative, $`h = \mu * \mathbf{1}`$ is multiplicative. For any prime power $`p^k`$ ($`k \ge 1`$):

```math
h(p^k) = \mu(1) + \mu(p) + \mu(p^2) + \cdots + \mu(p^k) = 1 + (-1) + 0 + \cdots + 0 = 0.
```

Hence $`h(n) = [n = 1] = \varepsilon(n)`$, i.e., $`\mu * \mathbf{1} = \varepsilon`$.

**Corollary (GCD Indicator Trick):** The single most frequent identity in competitive programming Möbius inversion is obtained by substituting $`n = \gcd(i, j)`$:

```math
[\gcd(i, j) = 1] = \varepsilon(\gcd(i, j)) = \sum_{d \mid \gcd(i, j)} \mu(d) = \sum_{d \mid i,\; d \mid j} \mu(d).
```

### 3.3 Möbius Inversion Theorem (Two Forms)

#### Form 1: Divisor Form (约数形式)

If arithmetic functions $f$ and $g$ satisfy

```math
g(n) = \sum_{d \mid n} f(d) \qquad \forall n \ge 1,
```

then

```math
f(n) = \sum_{d \mid n} \mu(d) g\!\left(\frac{n}{d}\right) = \sum_{d \mid n} \mu\!\left(\frac{n}{d}\right) g(d) \qquad \forall n \ge 1.
```

**Proof via Dirichlet Convolution (OI Wiki):** The hypothesis is $`g = f * \mathbf{1}`$. Convolving both sides with $`\mu`$ gives:

```math
g * \mu = (f * \mathbf{1}) * \mu = f * (\mathbf{1} * \mu) = f * \varepsilon = f.
```

**Proof via Direct Summation:**

```math
\sum_{d \mid n} \mu(d) g\!\left(\frac{n}{d}\right) = \sum_{d \mid n} \mu(d) \sum_{k \mid \frac{n}{d}} f(k) = \sum_{k \mid n} f(k) \sum_{d \mid \frac{n}{k}} \mu(d) = \sum_{k \mid n} f(k) \left[\frac{n}{k} = 1\right] = f(n).
```

#### Form 2: Multiple Form (倍数形式)

In competitive programming, this form is often even more direct when counting pairs/tuples with $`\gcd = n`$ up to a finite bound $N$. If $f$ and $g$ satisfy (assuming finite support $`f(k) = 0`$ for $`k > N`$, or absolute convergence)

```math
g(n) = \sum_{n \mid d} f(d) = \sum_{k=1}^{\lfloor N/n \rfloor} f(kn),
```

then

```math
f(n) = \sum_{n \mid d} \mu\!\left(\frac{d}{n}\right) g(d) = \sum_{k=1}^{\lfloor N/n \rfloor} \mu(k) g(kn).
```

**Proof (OI Wiki):**

```math
\sum_{k=1}^{\lfloor N/n \rfloor} \mu(k) g(kn) = \sum_{k=1}^{\lfloor N/n \rfloor} \mu(k) \sum_{m=1}^{\lfloor N/(kn) \rfloor} f(kmn) = \sum_{t=1}^{\lfloor N/n \rfloor} f(tn) \sum_{k \mid t} \mu(k) = \sum_{t=1}^{\lfloor N/n \rfloor} f(tn) [t = 1] = f(n),
```

where we substituted $`t = km`$.

---

## 4. Linear Sieve (Euler Sieve) for $`\mu`$ and Multiplicative Functions

**Primary Sources:** [OI Wiki — 筛法](https://oi-wiki.org/math/number-theory/sieve/), 贾志鹏 (2009)《线性筛法与积性函数》.

### 4.1 Core Mechanism & $O(n)$ Proof

In Euler's linear sieve, every composite integer $`m \le n`$ is visited **exactly once** by its **smallest prime factor** $`p = \mathrm{spf}(m)`$, written as $`m = i \cdot p`$ where $`p \le \mathrm{spf}(i)`$.

- When looping $`i = 2, \dots, n`$ and primes $`p \in P`$ with $`i \cdot p \le n`$:
  - **Case 1 ($`p \nmid i`$):** $`\gcd(i, p) = 1`$, so $`p < \mathrm{spf}(i)`$. By multiplicativity:
    - $`f(i \cdot p) = f(i) \cdot f(p)`$.
    - Specifically, $`\mu(i \cdot p) = -\mu(i)`$.
  - **Case 2 ($`p \mid i`$):** $`p = \mathrm{spf}(i)`$, so $`p^2 \mid (i \cdot p)`$.
    - Specifically, $`\mu(i \cdot p) = 0`$.
    - We immediately `break` out of the prime loop so that no larger prime $`p' > \mathrm{spf}(i)`$ marks $`i \cdot p'`$ (since $`\mathrm{spf}(i \cdot p') = \mathrm{spf}(i) < p'`$).

Because each composite number is marked once, the total number of inner-loop operations is $`\le n`$, yielding strict $O(n)$ time and $O(n)$ memory.

### 4.2 General Multiplicative Function Sieving (Jia Zhipeng 2009)

To sieve **any** multiplicative function $f$ in $O(n)$ time (for instance, a Dirichlet convolution like $`h = \mu * \mathrm{id}_k`$ or $`f(n) = \sum_{d \mid n} d \cdot \mu(n/d)`$), maintain an auxiliary array $`\mathrm{low}[i] = p^e`$, the maximal power of $`\mathrm{spf}(i)`$ dividing $i$:

- If $i$ is prime: $`\mathrm{low}[i] = i`$, compute $`f(i)`$ directly.
- If $`p \nmid i`$: $`\mathrm{low}[ip] = p`$, and $`f(ip) = f(i) \cdot f(p)`$.
- If $`p \mid i`$: $`\mathrm{low}[ip] = \mathrm{low}[i] \cdot p`$.
  - If $`\mathrm{low}[ip] == ip`$ (meaning $`ip = p^e`$ is a pure prime power): compute $`f(p^e)`$ directly from the prime-power formula.
  - Otherwise $`\gcd(ip / \mathrm{low}[ip], \mathrm{low}[ip]) = 1`$, so $`f(ip) = f(ip / \mathrm{low}[ip]) \cdot f(\mathrm{low}[ip])`$.

### 4.3 Non-Multiplicative Composite Functions via Linear Sieve

Example from Luogu `P2257` (YY的GCD): we need prefix sums of $`g(T) = \sum_{p \mid T,\; p \in \mathbb{P}} \mu(T / p)`$. Although $g$ is **not** multiplicative, it still obeys an $O(n)$ linear-sieve recurrence:
- If $i$ is prime: $`g(i) = \mu(1) = 1`$.
- If $`p \nmid i`$: $`g(ip) = \mu(i) - g(i)`$ (adding the new prime $p$ gives $`\mu(i)`$, while existing primes $`q \mid i`$ multiply their argument by $p$, flipping $`\mu(i/q)`$ to $`-\mu(i/q)`$).
- If $`p \mid i`$: $`g(ip) = \mu(i)`$ (for $`q \ne p`$, $`p^2 \mid ip/q`$ so $`\mu(ip/q) = 0`$; only $`q = p`$ survives with $`\mu(i)`$).

---

## 5. Number-Theoretic Block / Floor Division (数论分块)

**Primary Sources:** [OI Wiki — 数论分块](https://oi-wiki.org/math/number-theory/sqrt-decomposition/).

### 5.1 Distinct-Quotients Lemma

**Lemma 1:** For any positive integer $n$, the set $`\{\lfloor n / i \rfloor : 1 \le i \le n\}`$ has cardinality at most $`2\lfloor \sqrt{n} \rfloor`$.

**Proof:**
- For $`1 \le i \le \lfloor \sqrt{n} \rfloor`$, there are at most $`\lfloor \sqrt{n} \rfloor`$ distinct inputs $i$, hence at most $`\lfloor \sqrt{n} \rfloor`$ distinct quotients.
- For $`i > \lfloor \sqrt{n} \rfloor`$, we have $`1 \le \lfloor n / i \rfloor \le \lfloor \sqrt{n} \rfloor`$, hence at most $`\lfloor \sqrt{n} \rfloor`$ distinct values.
- Total distinct values $`\le 2\lfloor \sqrt{n} \rfloor`$.

### 5.2 Block Right-Endpoint Formula

**Lemma 2:** Given $`1 \le l \le n`$, let $`q = \lfloor n / l \rfloor`$. The largest integer $`r \ge l`$ such that $`\lfloor n / r \rfloor = q`$ is:

```math
r = \left\lfloor \frac{n}{\lfloor n / l \rfloor} \right\rfloor = \left\lfloor \frac{n}{q} \right\rfloor.
```

**Proof:**
- By definition $`q \le n / l`$, so $`l \le n / q`$, hence $`l \le \lfloor n / q \rfloor`$.
- For any $`r'`$, $`\lfloor n / r' \rfloor \ge q \iff n / r' \ge q \iff r' \le n / q \iff r' \le \lfloor n / q \rfloor`$.
- Since $`\lfloor n / r' \rfloor`$ is non-increasing in $`r'`$, the maximum $`r'`$ achieving $`\lfloor n / r' \rfloor = q`$ is precisely $`r = \lfloor n / q \rfloor`$.

### 5.3 Multi-Dimensional Extension

For sums involving $k$ upper bounds $`n_1, n_2, \dots, n_k`$ (e.g., $`\sum_{i=1}^{\min(n, m)} f(i) \lfloor n/i \rfloor \lfloor m/i \rfloor`$):
- Limit $`L = \min(n_1, \dots, n_k)`$.
- For each block starting at $l$, set

```math
r = \min_{1 \le j \le k} \left\lfloor \frac{n_j}{\lfloor n_j / l \rfloor} \right\rfloor.
```

- Since each $`\lfloor n_j / i \rfloor`$ changes value at most $`2\sqrt{n_j}`$ times, the combined number of blocks is $`O\!\left(\sum_{j=1}^k \sqrt{n_j}\right)`$.
- With precomputed prefix sums $`S_f(x) = \sum_{i=1}^{x} f(i)`$, each block contributes $`(S_f(r) - S_f(l-1)) \cdot \prod_{j=1}^k g_j(\lfloor n_j / l \rfloor)`$ in $O(1)$ time, yielding $`O(\sqrt{n} + \sqrt{m})`$ per query.

### 5.4 Floor-Division Nesting Identity

For all positive integers $n, a, b$:

```math
\left\lfloor \frac{\lfloor n / a \rfloor}{b} \right\rfloor = \left\lfloor \frac{n}{ab} \right\rfloor.
```

This identity is essential for both **Du's Sieve** (guaranteeing that all recursive states lie inside the $`\le 2\sqrt{n}`$ set $`\{\lfloor n / i \rfloor\}`$) and nested floor-division reductions.

---

## 6. Canonical Möbius Inversion Reductions

**Primary Sources:** [OI Wiki — 莫比乌斯反演](https://oi-wiki.org/math/number-theory/mobius/), Luogu `P3455`, `P2522`, `P2257`, `P1829`, `P3327`, `P3768`.

Assume $`n \le m`$ without loss of generality.

### Pattern 1: Counting Coprime Pairs (`P3455` / `P2522` core)

```math
\sum_{i=1}^{n} \sum_{j=1}^{m} [\gcd(i, j) = 1]
= \sum_{i=1}^{n} \sum_{j=1}^{m} \sum_{d \mid \gcd(i, j)} \mu(d)
= \sum_{d=1}^{n} \mu(d) \left\lfloor \frac{n}{d} \right\rfloor \left\lfloor \frac{m}{d} \right\rfloor.
```

- **Complexity:** $O(N)$ linear sieve precomputation + $`O(\sqrt{n})`$ per query via 2D floor division.
- **Extension (`P2522`):** For $`a \le i \le b, c \le j \le d`$ with $`\gcd(i, j) = k`$, first apply 2D inclusion-exclusion to reduce to 4 prefix queries $`F(x, y, k)`$, then divide bounds by $k$: $`F(x, y, k) = F(\lfloor x/k \rfloor, \lfloor y/k \rfloor, 1)`$.

### Pattern 2: Prime-GCD Pairs (`P2257` YY的GCD)

```math
\begin{aligned}
\sum_{i=1}^{n} \sum_{j=1}^{m} [\gcd(i, j) \in \mathbb{P}]
&= \sum_{p \in \mathbb{P}} \sum_{d=1}^{\lfloor n/p \rfloor} \mu(d) \left\lfloor \frac{n}{dp} \right\rfloor \left\lfloor \frac{m}{dp} \right\rfloor \\
&= \sum_{T=1}^{n} \left\lfloor \frac{n}{T} \right\rfloor \left\lfloor \frac{m}{T} \right\rfloor \underbrace{\sum_{p \mid T,\; p \in \mathbb{P}} \mu\!\left(\frac{T}{p}\right)}_{g(T)}.
\end{aligned}
```

- **Key Trick:** Substitute $`T = dp`$ to collapse the double loop into a single floor-division loop over $T$, precomputing prefix sums of $`g(T)`$ in $O(N)$ (via linear sieve) or $`O(N \log \log N)`$ (enumerating primes and their multiples).

### Pattern 3: Sum of GCDs $`\sum_{i=1}^n \sum_{j=1}^m \gcd(i, j)`$

Using $`\mathrm{id} = \varphi * \mathbf{1}`$ (i.e., $`x = \sum_{d \mid x} \varphi(d)`$) directly avoids even introducing $`\mu`$ explicitly (equivalently obtained by $`T = kd`$ and $`\mathrm{id} * \mu = \varphi`$):

```math
\sum_{i=1}^{n} \sum_{j=1}^{m} \gcd(i, j)
= \sum_{i=1}^{n} \sum_{j=1}^{m} \sum_{d \mid \gcd(i, j)} \varphi(d)
= \sum_{d=1}^{n} \varphi(d) \left\lfloor \frac{n}{d} \right\rfloor \left\lfloor \frac{m}{d} \right\rfloor.
```

- **Generalization:** For any arithmetic function $f$, write $`h = f * \mu`$ (so $`f = h * \mathbf{1}`$). Then:

```math
\sum_{i=1}^{n} \sum_{j=1}^{m} f(\gcd(i, j)) = \sum_{d=1}^{n} (f * \mu)(d) \left\lfloor \frac{n}{d} \right\rfloor \left\lfloor \frac{m}{d} \right\rfloor.
```

### Pattern 4: Sum of LCMs (`P1829` Crash's Number Table)

Let $`S(x) = \frac{x(x+1)}{2}`$. Using $`\mathrm{lcm}(i, j) = \frac{ij}{\gcd(i, j)}`$ and $`T = kd`$:

```math
\begin{aligned}
\sum_{i=1}^{n} \sum_{j=1}^{m} \mathrm{lcm}(i, j)
&= \sum_{d=1}^{n} d \sum_{i=1}^{\lfloor n/d \rfloor} \sum_{j=1}^{\lfloor m/d \rfloor} ij \, [\gcd(i, j) = 1] \\
&= \sum_{d=1}^{n} d \sum_{k=1}^{\lfloor n/d \rfloor} \mu(k) k^2 S\!\left(\left\lfloor \frac{n}{dk} \right\rfloor\right) S\!\left(\left\lfloor \frac{m}{dk} \right\rfloor\right) \\
&= \sum_{T=1}^{n} S\!\left(\left\lfloor \frac{n}{T} \right\rfloor\right) S\!\left(\left\lfloor \frac{m}{T} \right\rfloor\right) \underbrace{T \sum_{k \mid T} k \mu(k)}_{h(T)}.
\end{aligned}
```

Since $`h(T) = T \cdot (\mathrm{id} \cdot \mu * \mathbf{1})(T)`$ is multiplicative (with $`h(p^e) = p^e (1 - p)`$), prefix sums of $`h(T)`$ can be sieved in $O(n)$, answering the sum in $`O(\sqrt{n})`$.

### Pattern 5: Sum of Divisor Counts of Products (`P3327` [SDOI2015] 约数个数和)

**Key Identity (OI Wiki):** For all positive integers $i, j$:

```math
d(ij) = \sum_{x \mid i} \sum_{y \mid j} [\gcd(x, y) = 1].
```

**Proof:** For each prime $p$ with $`p^a \parallel i`$ and $`p^b \parallel j`$, the exponent of $p$ in $ij$ is $`a + b`$, giving $`a + b + 1`$ choices. On the RHS, coprimality of $x, y$ means $`(\nu_p(x), \nu_p(y))`$ has at least one coordinate equal to $0$: either $`(0, 0)`$, $`(u, 0)`$ for $`1 \le u \le a`$, or $`(0, v)`$ for $`1 \le v \le b`$ — totaling $`1 + a + b`$ pairs.

Applying Möbius inversion to $`[\gcd(x, y) = 1]`$:

```math
\sum_{i=1}^{n} \sum_{j=1}^{m} d(ij)
= \sum_{k=1}^{n} \mu(k) \, D\!\left(\left\lfloor \frac{n}{k} \right\rfloor\right) D\!\left(\left\lfloor \frac{m}{k} \right\rfloor\right),
\qquad \text{where } D(x) = \sum_{t=1}^{x} \left\lfloor \frac{x}{t} \right\rfloor = \sum_{t=1}^{x} d(t).
```

Precompute $`D(x)`$ and prefix sums of $`\mu`$ in $O(N)$; each query takes $`O(\sqrt{n})`$.

### Pattern 6: Multiple-Form Array / Subsequence GCD Inversion (Codeforces `803F`, `1900D`, `1559E`, `1575G`)

Given an array $`a_1, \dots, a_n \le V`$, let $`c(d)`$ be the number of array elements divisible by $d$.
- Number of non-empty subsequences with $`d \mid \gcd`$: $`g(d) = 2^{c(d)} - 1`$.
- By Multiple-Form Möbius Inversion:
  - Number of non-empty subsequences with $`\gcd = 1`$ (`CF 803F`): $`f(1) = \sum_{d=1}^{V} \mu(d) (2^{c(d)} - 1)`$.
  - More generally, $`f(k) = \sum_{d=1}^{\lfloor V/k \rfloor} \mu(d) g(dk)`$.
- Time complexity to compute all $`c(d)`$ via harmonic multiples: $`O(V \log V)`$, or $`O(V \log \log V)`$ via Dirichlet Suffix Sum.

---

## 7. Advanced Extensions & Sublinear Summation

### 7.1 Dirichlet Prefix Sum & Suffix Sum (Dirichlet Zeta / Möbius Transform)

**Primary Sources:** [OI Wiki — 狄利克雷卷积](https://oi-wiki.org/math/number-theory/dirichlet/).

Computing $`g(n) = \sum_{d \mid n} f(d)`$ for all $`1 \le n \le N`$ naively takes $`O(N \log N)`$. Treating each positive integer as an exponent vector $`(e_1, e_2, \dots)`$ over primes, $`f * \mathbf{1}`$ is a **high-dimensional prefix sum** over the prime axes. Iterating over primes $`p \le N`$ one axis at a time:

```cpp
// Dirichlet Prefix Sum: g = f * 1 in O(N log log N)
for (int p : primes) {
    for (int i = 1; i * p <= N; ++i) {
        f[i * p] += f[i];
    }
}
```

- **Complexity:** By Mertens' second theorem, $`\sum_{p \le N} \lfloor N / p \rfloor = O(N \log \log N)`$.
- **Inverse (Dirichlet Möbius Transform, $`f = g * \mu`$):** Iterate $i$ **downwards** from $`\lfloor N / p \rfloor`$ to $1$: `g[i * p] -= g[i]`.
- **Dirichlet Suffix Sum ($`g(n) = \sum_{n \mid d \le N} f(d)`$):** Iterate $i$ downwards: `f[i] += f[i * p]`; inverse iterates $i$ upwards: `g[i] -= g[i * p]`.

### 7.2 Du's Sieve (杜教筛) — $`O(n^{2/3})`$ Prefix Sums

**Primary Sources:** [OI Wiki — 杜教筛](https://oi-wiki.org/math/number-theory/du/), 任之洲 (2016)《积性函数求和的几种方法》, Luogu `P4213`, `P3768`.

**Problem:** Given $`n \le 10^{10}`$ (or $`2^{31}-1`$), compute $`S(n) = \sum_{i=1}^{n} f(i)`$ in sublinear time.

**Derivation:** Choose a helper arithmetic function $g$ such that prefix sums of both $g$ and $`h = f * g`$ are easy to compute (ideally $O(1)$). Summing $`(f * g)(i)`$ over $`1 \le i \le n`$:

```math
\begin{aligned}
\sum_{i=1}^{n} (f * g)(i)
&= \sum_{i=1}^{n} \sum_{d \mid i} g(d) f\!\left(\frac{i}{d}\right) \\
&= \sum_{d=1}^{n} g(d) \sum_{j=1}^{\lfloor n/d \rfloor} f(j) \\
&= \sum_{d=1}^{n} g(d) S\!\left(\left\lfloor \frac{n}{d} \right\rfloor\right) \\
&= g(1) S(n) + \sum_{d=2}^{n} g(d) S\!\left(\left\lfloor \frac{n}{d} \right\rfloor\right).
\end{aligned}
```

Isolating $`S(n)`$:

```math
g(1) S(n) = \sum_{i=1}^{n} (f * g)(i) - \sum_{d=2}^{n} g(d) S\!\left(\left\lfloor \frac{n}{d} \right\rfloor\right).
```

**Canonical Choices:**
1. **Sum of $`\mu`$ ($`M(n) = \sum_{i=1}^n \mu(i)`$):** Take $`g = \mathbf{1}`$, so $`\mu * \mathbf{1} = \varepsilon`$:

```math
M(n) = 1 - \sum_{d=2}^{n} M\!\left(\left\lfloor \frac{n}{d} \right\rfloor\right).
```

2. **Sum of $`\varphi`$ ($`\Phi(n) = \sum_{i=1}^n \varphi(i)`$):** Take $`g = \mathbf{1}`$, so $`\varphi * \mathbf{1} = \mathrm{id}`$:

```math
\Phi(n) = \frac{n(n+1)}{2} - \sum_{d=2}^{n} \Phi\!\left(\left\lfloor \frac{n}{d} \right\rfloor\right).
```

3. **Sum of $`i^2 \varphi(i)`$ (`P3768` 简单的数学题):** Take $`g = \mathrm{id}_2`$, so $`(\mathrm{id}_2 \cdot \varphi) * \mathrm{id}_2 = \mathrm{id}_3`$, whose prefix sum is $`\bigl(\frac{n(n+1)}{2}\bigr)^2`$.

**Complexity Proof (Ren Zhizhou 2016 / OI Wiki):**
Precompute $`S(1), \dots, S(B)`$ via linear sieve in $O(B)$ time, and memoize recursive calls for $`x > B`$ (note every recursive argument is of the form $`\lfloor n / k \rfloor`$, so there are at most $`n / B`$ un-precomputed states $`x = \lfloor n / k \rfloor > B`$ for $`k = 1, \dots, \lfloor n/B \rfloor`$). Each state $`x`$ costs $`O(\sqrt{x})`$ via floor division:

```math
T(n) = O(B) + \sum_{k=1}^{\lfloor n/B \rfloor} O\!\left(\sqrt{\frac{n}{k}}\right)
= O(B) + O\!\left(\sqrt{n} \int_1^{n/B} x^{-1/2}\,\mathrm{d}x\right)
= O\!\left(B + \frac{n}{\sqrt{B}}\right).
```

Balancing $`B = n / \sqrt{B}`$ gives the optimal threshold $`B = \Theta(n^{2/3})`$, yielding total time $`O(n^{2/3})`$ and space $`O(n^{2/3})`$. (Without precomputation, $`B = 1`$ yields $`O(n^{3/4})`$).

### 7.3 Min_25 Sieve (Brief Pointer)

**Primary Sources:** [OI Wiki — Min_25 筛](https://oi-wiki.org/math/number-theory/min-25/), 朱震霆 (2018)《一些特殊的数论函数求和问题》.

When no simple helper $g$ makes $`f * g`$ easy to sum in $O(1)$ (e.g., $`f(p^k) = p^k(p^k - 1)`$), Min_25 sieve computes $`\sum_{i=1}^n f(i)`$ in $`O(n^{3/4} / \log n)`$ time provided $`f(p)`$ is a low-degree polynomial in $p$ and $`f(p^k)`$ is fast to evaluate.

### 7.4 Generalized Möbius Inversion on Partially Ordered Sets (Posets)

**Primary Sources:** 王迪 (2013)《浅谈容斥原理》, [OI Wiki — 容斥原理](https://oi-wiki.org/math/combinatorics/inclusion-exclusion-principle/).

Let $`(P, \le)`$ be a locally finite poset. Its **incidence algebra** $`I(P)`$ consists of functions $`\alpha : P \times P \to \mathbb{C}`$ with $`\alpha(x, y) = 0`$ unless $`x \le y`$, under convolution:

```math
(\alpha * \beta)(x, y) = \sum_{x \le z \le y} \alpha(x, z) \beta(z, y).
```

- The **zeta function** is $`\zeta(x, y) = [x \le y]`$.
- The **poset Möbius function** is $`\mu_P = \zeta^{-1}`$, uniquely defined by $`\mu_P(x, x) = 1`$ and $`\sum_{x \le z \le y} \mu_P(x, z) = 0`$ for $`x < y`$.
- **Rota's Poset Möbius Inversion Theorem:** $`g(y) = \sum_{x \le y} f(x) \iff f(y) = \sum_{x \le y} \mu_P(x, y) g(x)`$.

**Unifying Special Cases (Wang Di 2013):**
1. **Boolean lattice $`(2^S, \subseteq)`$:** $`\mu(A, B) = (-1)^{\lvert B \setminus A \rvert}`$ — recovers the classical **Inclusion-Exclusion Principle** (and SOS DP / Subset Möbius Transform).
2. **Divisibility poset $`(\mathbb{Z}^+, \mid)`$:** $`\mu(a, b) = \mu(b / a)`$ — recovers **number-theoretic Möbius inversion**.
3. **Total order $`(\mathbb{Z}_{\ge 0}, \le)`$:** $`\mu(a, b) = 1`$ if $`b = a`$, $`-1`$ if $`b = a+1`$, else $`0`$ — recovers **prefix sums and finite differences**.

---

## 8. Curated Unsolved Problem Metadata (Verified)

All Codeforces IDs below have been checked against `solved_problem_ids` in `data/cf_profile.json` (**zero overlap**).

### Tier 1: Foundational / Warm-up (Mechanics, Linear Sieve & Basic Floor Division)

| Platform & ID | Title | Rating / Difficulty | Key Technique / Variant |
| --- | --- | --- | --- |
| [Luogu P3455](https://www.luogu.com.cn/problem/P3455) | [POI 2007] ZAP-Queries | 提高+/省选− (~CF 1800) | Direct $`\sum [\gcd(i,j)=d]`$ + 2D floor division |
| [Luogu P2522](https://www.luogu.com.cn/problem/P2522) | [HAOI2011] Problem b | 提高+/省选− (~CF 1800) | 2D rectangle inclusion-exclusion + Möbius + floor division |
| [Codeforces 803F](https://codeforces.com/problemset/problem/803/F) | Coprime Subsequences | 2000 | Multiple-form Möbius inversion on array frequency multiples |

### Tier 2: Core Target Band (1800–2200 CF / Classic Chinese OI Reductions)

| Platform & ID | Title | Rating / Difficulty | Key Technique / Variant |
| --- | --- | --- | --- |
| [Codeforces 1900D](https://codeforces.com/problemset/problem/1900/D) | Small GCD | 2000 | Sorting + divisor counting + $`\varphi`$ or multiple-form Möbius inversion |
| [Codeforces 900D](https://codeforces.com/problemset/problem/900/D) | Unusual Sequences | 2000 | Divisor-form Möbius inversion on compositions of $`y/x`$ |
| [Luogu P2257](https://www.luogu.com.cn/problem/P2257) | YY的GCD | 提高+/省选− (~CF 2000) | Substitution $`T = dp`$ + linear sieve for $`\sum_{p \mid T} \mu(T/p)`$ |
| [Codeforces 1559E](https://codeforces.com/problemset/problem/1559/E) | Mocha and Stars | 2200 | Möbius inversion over $`\gcd = 1`$ combined with prefix-sum knapsack DP |
| [Codeforces 1575G](https://codeforces.com/problemset/problem/1575/G) | GCD Festival | 2200 | $`\gcd(a_i, a_j) = \sum_{d \mid a_i, a_j} \varphi(d)`$ + divisor enumeration |
| [Luogu P1829](https://www.luogu.com.cn/problem/P1829) | [集训队互测2010] Crash的数字表格 | 提高+/省选− (~CF 2200) | LCM-to-GCD reduction + $`T = dk`$ + multiplicative sieve for $`h(T)`$ |

### Tier 3: Stretch / Olympiad-Level (2300+ CF, Luogu NOI/省选, QOJ ICPC/CCPC)

| Platform & ID | Title | Rating / Difficulty | Key Technique / Variant |
| --- | --- | --- | --- |
| [Codeforces 547C](https://codeforces.com/problemset/problem/547/C) | Mike and Foam | 2300 | Online dynamic coprime pair maintenance via square-free divisors & $`\mu`$ |
| [Codeforces 1614D2](https://codeforces.com/problemset/problem/1614/D2) | Divan and Kostomuksha (hard) | 2300 | Dirichlet suffix sum in $`O(V \log \log V)`$ + divisor DP |
| [Codeforces 1780F](https://codeforces.com/problemset/problem/1780/F) | Three Chairs | 2300 | Möbius inversion on coprime min/max pairs with index weighting |
| [Luogu P3327](https://www.luogu.com.cn/problem/P3327) | [SDOI2015] 约数个数和 | 省选/NOI− (~CF 2300) | Identity $`d(ij) = \sum_{x \mid i, y \mid j} [\gcd(x,y)=1]`$ + Möbius + floor division |
| [Luogu P4213](https://www.luogu.com.cn/problem/P4213) | 【模板】杜教筛 | 省选/NOI− (~CF 2400) | Du's sieve for $`\sum \mu`$ and $`\sum \varphi`$ up to $`2^{31}-1`$ |
| [Luogu P3768](https://www.luogu.com.cn/problem/P3768) | 简单的数学题 | 省选/NOI− (~CF 2500) | $`\sum ij \gcd(i,j)`$ reduced to $`i^2 \varphi(i)`$ + Du's sieve |
| [Codeforces 1043F](https://codeforces.com/problemset/problem/1043/F) | Make It One | 2500 | Minimum subset size with $`\gcd = 1`$ ($`\le 7`$) via Möbius inversion |
| [QOJ #5040](https://qoj.ac/problem/5040) | Dirichlet k-th root | ICPC East Continent Final 2019 (~CF 2600) | Formal Dirichlet series / Dirichlet convolution $k$-th root |
| [Codeforces 1285F](https://codeforces.com/problemset/problem/1285/F) | Classical? | 2900 | Monotonic stack + Möbius coprime-existence counting |

---

## 9. Pitfall Guardrails & Implementation Notes (`C++23`)

Tailored to `Raiden_Shougun`'s dominant non-AC verdict (`WRONG_ANSWER`: 52/126 submissions):

1. **Negative Modulo from $`\mu(d) = -1`$:** When computing modulo $P$, always normalize `ans = (ans % P + P) % P` (or `add(ans, mu[d] * val)` with explicit sign handling) so negative contributions do not corrupt unsigned or remainder arithmetic.
2. **64-bit Overflow in Floor Division & Prefix Sums:** Products like `(n / l) * (m / l)` or `S(n / l) * S(m / l)` overflow 32-bit `int` when $`n, m \ge 10^5`$. Cast intermediates to `int64_t` (or `__int128` when modulus $`P \approx 10^{10}`$).
3. **Division by Zero in 2D Floor Division:** Always iterate `l` up to `lim = min(n, m)`, NOT `max(n, m)`. If `l > n`, then `n / l == 0` causes `n / (n / l)` to trigger `SIGFPE` (`RUNTIME_ERROR`).
4. **Du's Sieve Memoization & Hash-Table TLE:** Avoid `std::unordered_map<long long, long long>` with default hash (vulnerable to collisions and slow constants). Prefer either an array indexed by `n / x` (size $`\le n / B`$, $O(1)$ lookup with zero hashing!) or a custom splitmix64 flat hash table.
5. **Linear Sieve `break` Condition:** In Euler's sieve, `if (i % p == 0) { mu[i * p] = 0; break; }` MUST be placed right after handling `p | i`. Missing `break` degrades complexity from $O(n)$ to $`O(n \log \log n)`$ and corrupts multiplicative recurrences that rely on `p == spf(i)`.

---

## 10. Primary Source Citations

### Tier 1: OI Wiki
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
1. Codeforces Problemset & API: [https://codeforces.com/apiHelp](https://codeforces.com/apiHelp) (Problems: `803F`, `1900D`, `900D`, `1559E`, `1575G`, `547C`, `1614D2`, `1780F`, `1043F`, `1285F`).
2. Luogu: [https://www.luogu.com.cn/](https://www.luogu.com.cn/) (Problems: `P3455`, `P2522`, `P2257`, `P1829`, `P3327`, `P4213`, `P3768`).
3. QOJ: [https://qoj.ac/](https://qoj.ac/) (Problems: `#5040`, `#9107`, `#10204`).

### Tier 4: International Cross-Checks
1. CP-Algorithms — Euler's Totient Function: [https://cp-algorithms.com/algebra/phi-function.html](https://cp-algorithms.com/algebra/phi-function.html)
2. CP-Algorithms — The Inclusion-Exclusion Principle: [https://cp-algorithms.com/combinatorics/inclusion-exclusion.html](https://cp-algorithms.com/combinatorics/inclusion-exclusion.html)
3. USACO Guide — Divisibility & Prefix Sums of Multiplicative Functions: [https://usaco.guide/gold/divisibility](https://usaco.guide/gold/divisibility), [https://usaco.guide/adv/multiplicative](https://usaco.guide/adv/multiplicative)
