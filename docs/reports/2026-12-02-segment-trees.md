# Deep Algorithm Report: Segment Trees (线段树)

- **Generated (UTC):** 2026-12-02
- **Target Account:** `Raiden_Shougun` (Rating **1764**, Expert; Target Practice Band **1800–2000**; Preferred Language **C++23 (GCC 14-64, msys2)**)
- **Research Notes:** [segment-trees.md](../research/segment-trees.md)
- **Profile Snapshot:** `data/cf_profile.md`

---

## 1. Executive Context & Personalization

### 1.1 Why Segment Trees Are Priority #1 for `Raiden_Shougun`

Your profile snapshot (`data/cf_profile.md`) shows rapid upward momentum—five consecutive positive contests from 1240 to **1764 (Expert)**, capped by rank 154 in Codeforces Round 1137 (Div. 2). Crossing into **Candidate Master (1900+)** requires turning 1800–2000 Div. 2 D/E data-structure problems into reliable, one-shot ACs.

In `Weak / Under-Practiced Core Tags`, **`segment trees` ranks #1 (`solved=0`)** because Codeforces groups segment-tree problems under the broader `data structures` tag (where you have 14 solves). Notably, your solved history already includes three high-difficulty segment-tree problems: `438D` (2300, potential-pruned range modulo), `526F` (3000, range-add + min-count), and `997E` (3000, historical min-count sum). This reveals an important asymmetry:
- **Strength:** Strong mathematical and algorithmic maturity (29 `greedy`, 25 `math`, 18 `constructive algorithms`, plus 2300–3000 peak solves).
- **Bottleneck:** **Implementation reliability under contest pressure.** Across your last 126 submissions, **`WRONG_ANSWER` accounts for 52 verdicts (41.3%)**, nearly 1:1 with `OK` (61), alongside `RUNTIME_ERROR` (4), `TIME_LIMIT_EXCEEDED` (4), and `MEMORY_LIMIT_EXCEEDED` (1).

### 1.2 Coaching Objectives for This Report

1. **Unify the theory** via OI Wiki's algebraic monoid/endomorphism framework and Chinese National Team papers (Zhang Kunwei 2010, Ji Ruyi 2016, Ren Xuandi 2018) so every segment-tree variant derives from first principles rather than ad-hoc hacks.
2. **Eliminate `WRONG_ANSWER` / `RE` / `TLE` / `MLE` leaks** with clean, reusable **C++23** templates (`GCC 14-64`) and an explicit invariant checklist tailored to your verdict profile.
3. **Provide a zero-overlap 12-problem ladder** spanning Foundational (1600–1700), Core Target Band (1800–2000), and Stretch (2100–2600), strictly excluding all 61 IDs in `solved_problem_ids` (including `438D`, `526F`, and `997E`).

---

## 2. Progressive Intuition (Hint-First Modeling)

Before reaching for a segment tree template, decompose any range-query problem through a four-stage **hint-first** lens:

1. **Observation 1 (Why static structures fail):** Prefix sums answer static range queries in $O(1)$, and Sparse Tables answer static idempotent queries ($`\min, \max, \gcd`$) in $O(1)$, but a single point update invalidates $O(n)$ precomputed entries. Conversely, direct array updates take $O(1)$ but range queries take $O(n)$.
2. **Observation 2 (Dyadic hierarchy):** Partition $[1, n]$ recursively at midpoints $`m = \lfloor (l+r)/2 \rfloor`$ until unit intervals $[i, i]$. Any point belongs to only $`O(\log n)`$ ancestor intervals (so point updates touch $`O(\log n)`$ nodes), and any query range $[L, R]$ decomposes into $`O(\log n)`$ disjoint canonical intervals (so range queries combine $`O(\log n)`$ precomputed summaries).
3. **Observation 3 (The Two Algebraic Questions):**
   - **Merge Question (Monoid):** *If I know the summary of $[l, m]$ and $[m+1, r]$, what minimal extra state lets me compute the summary of $[l, r]$ in $O(1)$?*
   - **Deferred-Update Question (Endomorphism / Lazy Tag):** *If I apply an operation to every element in $[l, r]$, can I update the node's summary in $O(1)$ and compose two pending operations into a single tag?*

### Hint-First Walkthrough: Affine Range Updates + Range Sum (Luogu P3373)

Suppose an array $`a[1 \dots n]`$ must support range multiply ($`a_i \leftarrow a_i \cdot c`$), range add ($`a_i \leftarrow a_i + d`$), and range sum $`\sum_{i=L}^R a_i \pmod p`$.

- **Hint 1 (Naive bottleneck):** A single tag cannot represent both operations if they interleave: multiplying after adding scales the pending addition, while adding after multiplying does not scale the multiplier.
- **Hint 2 (Unify both operations into one family):** Both $`x \mapsto cx`$ and $`x \mapsto x + d`$ are special cases of the affine map $`f_{a,b}(x) = ax + b`$: multiply is $(c, 0)$, add is $(1, d)$, and identity is $(1, 0)$.
- **Hint 3 (Check closure under composition):** Applying a newer parent tag $`(a_p, b_p)`$ on top of an older child tag $`(a_c, b_c)`$ yields:

  ```math
  a_p(a_c x + b_c) + b_p = (a_p a_c)x + (a_p b_c + b_p)
  ```

  Because the result is still affine ("**multiply first, then add / 先乘后加**"), the family is closed under composition with zero division required.
- **Hint 4 (Check summary update):** For an interval of length $`\ell`$ with current sum $S$:

  ```math
  \sum_{i=1}^{\ell} (a x_i + b) = a S + \ell b
  ```

  Thus both node updates and tag compositions run in $O(1)$, yielding $`O(\log n)`$ per operation.

---

## 3. Formal Theory & Proofs (OI Wiki + Chinese National Team Papers)

### 3.1 Dyadic Decomposition & Query Node-Visit Bound

Let $T$ be the segment tree over $[1, n]$, where each internal node covering $[l, r]$ ($l < r$) has children $[l, m]$ and $[m+1, r]$ with $`m = \lfloor (l+r)/2 \rfloor`$.

**Theorem 1 (Query Complexity — OI Wiki `ds/seg/`).** *Any range query $`[L, R] \subseteq [1, n]`$ visits at most $`4\lceil \log_2 n \rceil`$ nodes.*

**Proof.** Classify every visited node $u$ at depth $d$ into:
- **Boundary (partially overlapping) nodes:** $`[l_u, r_u] \not\subseteq [L, R]`$ and $`[l_u, r_u] \cap [L, R] \neq \emptyset`$. Such a node must contain either $L$ or $R$ (or both) strictly inside or on its boundary without being wholly contained in $[L, R]$. Since intervals at depth $d$ are pairwise disjoint, at most **2** nodes at depth $d$ can be boundary nodes (one straddling $L$, one straddling $R$).
- **Fully covered (terminal) nodes:** $`[l_u, r_u] \subseteq [L, R]`$. A terminal node is visited only as a child of a boundary node at depth $d - 1$, and recursion stops immediately at $u$.

At each depth $d$, at most 2 boundary nodes expand into at most 4 children at depth $d + 1$, of which at most 2 remain boundary nodes and at most 2 terminate. Because tree height is at most $`\lceil \log_2 n \rceil + 1`$, the total number of visited nodes is bounded by $`4\lceil \log_2 n \rceil = O(\log n)`$. $`\blacksquare`$

### 3.2 Heap-Indexed $4n$ Space Bound Proof

**Theorem 2 ($4n$ Array Bound — OI Wiki `ds/seg/`).** *Under 1-indexed binary heap numbering (`lc = 2p`, `rc = 2p + 1`), every node index in a segment tree over $`n \ge 1`$ elements is strictly less than $4n$.*

**Proof.** The tree has height $`h = \lceil \log_2 n \rceil + 1`$ (root at depth $1$, deepest leaves at depth $h$). In the worst case, a leaf resides at the rightmost position of level $h$, giving the maximum possible node index of a full binary tree of height $h$:

```math
\max(\text{idx}) \le 2^h - 1 = 2^{\lceil \log_2 n \rceil + 1} - 1 < 2^{(\log_2 n + 1) + 1} - 1 = 2^{\log_2 n + 2} - 1 = 4n - 1 < 4n
```

The bound is asymptotically tight when $`n = 2^k + 1`$ (e.g., $`n = 5 \implies h = 4`$, max index $13 < 20$, and as $`k \to \infty`$, $`\max(\text{idx}) / n \to 4`$). Allocating `4 * n` entries is therefore both necessary and sufficient for all $`n \ge 1`$. $`\blacksquare`$

### 3.3 Algebraic Formulation: Monoids & Endomorphism Actions

Following OI Wiki (`ds/seg/`) and modern algebraic formulations:
- **Value Monoid $`(S, \oplus, e)`$:** Node summaries form a monoid:
  1. *Associativity:* $`(a \oplus b) \oplus c = a \oplus (b \oplus c)`$.
  2. *Identity:* $`e \oplus a = a \oplus e = a`$.
  - **Crucial note:** *Commutativity is NOT required.* This is why segment trees maintain non-commutative objects such as bracket-matching states (`380C`), matrix products (dynamic DP), and prefix/suffix monotone runs (`1567E`).
- **Lazy Tag Action $`(F, \circ, \mathrm{id})`$:** Lazy tags are endomorphisms $`f: S \to S`$ satisfying:
  1. *Homomorphism (Distributivity over merge):* $`f(a \oplus b) = f(a) \oplus f(b)`$.
  2. *Closure under composition:* For all $`f, g \in F`$, $`g \circ f \in F`$ where $`(g \circ f)(x) = g(f(x))`$.
  3. *Identity tag:* $`\mathrm{id}(x) = x`$.

**Invariant of Lazy Propagation:** At every moment, the true summary of any leaf $i$ equals $`(f_{u_1} \circ f_{u_2} \circ \dots \circ f_{u_k})(s_i)`$, where $`u_1, \dots, u_k`$ are the ancestors of $i$ from root to leaf. Pushing down a node $u$ replaces $`(f_u, f_c, s_c)`$ with $`(\mathrm{id}, f_u \circ f_c, f_u(s_c))`$ for each child $c$, preserving the invariant for every leaf in $u$'s subtree.

### 3.4 Potential Analysis of Segment Tree Beats (Ji Ruyi, 2016)

In *《区间最值操作与历史最值问题》* (IOI 2016 China National Team Paper; OI Wiki `ds/seg-beats/`), **Ji Ruyi (吉如一)** analyzed range `chmin` ($`a_i \leftarrow \min(a_i, v)`$) combined with range sum queries.

Each node stores `(mx, se, cnt, sum)`: the maximum value `mx`, the **strictly** second-largest value `se` ($`-\infty`$ if all elements in the node are equal), the multiplicity `cnt` of `mx`, and the interval `sum`. Updating a fully covered node with `chmin(v)` follows a three-way pruning rule:
1. $`v \ge \text{mx}`$: No element changes; return immediately.
2. $`\text{se} < v < \text{mx}`$: Exactly the `cnt` elements equal to `mx` become $v$. Update $`\text{sum} \leftarrow \text{sum} + \text{cnt} \cdot (v - \text{mx})`$, $`\text{mx} \leftarrow v`$, attach a lazy `chmin` tag, and return.
3. $`v \le \text{se}`$: Recurse into both children and `pushup`.

**Theorem 3 (Pure `chmin` + Range Sum — Ji Ruyi, 2016).** $m$ *range `chmin` updates and range sum queries on an array of size $n$ run in amortized $`O((n + m)\log n)`$ time.*

**Proof Sketch (Tag-Class Potential).** Assign every node $u$ a virtual tag $`t_u = \text{mx}_u`$ if $u$ is the root or $`\text{mx}_u < \text{mx}_{\text{parent}(u)}`$ (representing a distinct maximum-value class). Define the potential $`\Phi`$ as the total number of nodes holding a virtual tag. Initially, $`\Phi \le 2n`$.
- Each `chmin` visits $`O(\log n)`$ boundary nodes, creating at most $`O(\log n)`$ new virtual tags (increasing $`\Phi`$ by $`O(\log n)`$).
- Whenever recursion enters Case 3 ($`v \le \text{se}_u`$) at a node $u$, the subtree of $u$ contains at least two distinct virtual tag values ($`\text{mx}_u`$ and $`\text{se}_u`$, both $`\ge v`$). After the recursive call completes, all elements $`\ge v`$ in $u$'s subtree are clamped to $v$, collapsing all those distinct tag values into a single class at $u$ and strictly decreasing $`\Phi`$ by at least $1$.
- Hence the total number of Case 3 recursive steps across all $m$ operations is bounded by $`O((n + m)\log n)`$. $`\blacksquare`$

**Theorem 4 (`chmin` + Range Addition — Ji Ruyi, 2016).** *When range addition (`add`) is combined with `chmin`, the amortized complexity is $`O((n + m)\log^2 n)`$.*

**Proof Sketch (Depth-Weighted Potential).** Range addition can invalidate the virtual-tag structure along $`O(\log n)`$ boundary nodes by pushing tags downward. Replace $`\Phi`$ with the **depth-weighted potential**:

```math
\Phi = \sum_{u \text{ has virtual tag}} \text{depth}(u)
```

Initially $`\Phi = O(n \log n)`$. Each range `add` modifies at most $`O(\log n)`$ boundary nodes, each of depth $`\le \log n`$, increasing $`\Phi`$ by at most $`O(\log^2 n)`$. Each Case 3 recursion destroys at least one tag of depth $`\ge 1`$, paying $O(1)$ per unit decrease of $`\Phi`$. Thus total work is $`O((n + m)\log^2 n)`$. $`\blacksquare`$

### 3.5 Historical Extrema & Tag Lifespan (Ji Ruyi, 2016)

To answer historical maximum queries ($`\max_{t \le \text{now}} a_i^{(t)}`$) under range addition, Ji Ruyi formalized **tag lifespan (标记的生存周期)**: between two consecutive `pushdown`s of node $u$, the incoming additive updates $`\delta_1, \dots, \delta_k`$ produce a current cumulative tag $`\text{add}_u = \sum_{i=1}^k \delta_i`$ and a **historical peak prefix** $`\text{his\_add}_u = \max_{0 \le j \le k} \sum_{i=1}^j \delta_i \ge 0`$.

When pushing parent $p$'s tag $`(\text{add}_p, \text{his\_add}_p)`$ onto child $c$'s tag $`(\text{add}_c, \text{his\_add}_c)`$, any prefix of $p$'s lifespan appended after $c$'s current state reaches $`\text{add}_c + \text{his\_add}_p`$:

```math
\text{his\_mx}_c \leftarrow \max(\text{his\_mx}_c,\ \text{mx}_c + \text{his\_add}_p), \qquad \text{his\_add}_c \leftarrow \max(\text{his\_add}_c,\ \text{add}_c + \text{his\_add}_p)
```

```math
\text{mx}_c \leftarrow \text{mx}_c + \text{add}_p, \qquad \text{add}_c \leftarrow \text{add}_c + \text{add}_p
```

When combined with `chmin` (as in Luogu P6242), partition elements inside each node into **maximum elements** and **non-maximum elements**, maintaining dual-channel tags `(add1, his_add1)` for maximums and `(add2, his_add2)` for non-maximums; a `chmin` in Case 2 simply shifts `add1` by $`v - \text{mx}`$ while leaving `add2` untouched.

### 3.6 Amortized Complexity of Segment Tree Merging (Ren Xuandi, 2018)

In *《解决树上连通块问题的一些技巧和工具》* (IOI 2018 China National Team Paper; OI Wiki `ds/seg-merge-split/`), **Ren Xuandi (任轩笛)** systematized **Overall DP via Segment Tree Merging (线段树合并维护整体 DP)**.

**Theorem 5 (Amortized Merging).** *Merging a forest of dynamic value segment trees containing $N$ total point insertions over coordinate domain $[1, V]$ takes $`O(N \log V)`$ total time and space.*

**Proof.** Let $`\Phi`$ be the total number of currently allocated nodes across all trees. Each point insertion allocates at most $`\lceil \log_2 V \rceil + 1`$ nodes, so $`\Phi`$ increases by at most $`O(N \log V)`$ in total. In `merge(u, v)`, if `u == 0` or `v == 0`, the call returns in $O(1)$ without recursing. If both `u` and `v` are non-empty, `merge` recurses into `(ls[u], ls[v])` and `(rs[u], rs[v])` and absorbs node `v` into `u`, permanently decreasing $`\Phi`$ by $1$. Therefore, the total number of non-trivial recursive calls across all merges is bounded by the total number of allocated nodes, $`O(N \log V)`$. $`\blacksquare`$

---

## 4. Variants, Extensions & Constant-Factor Optimizations

| Variant | Update / Query Time | Space | Core Mechanism / Invariant | Primary Source |
| :--- | :--- | :--- | :--- | :--- |
| **Recursive Lazy SegTree** | $`O(\log n)`$ / $`O(\log n)`$ | $4n$ | Monoid $`(S, \oplus, e)`$ + Endomorphism $`(F, \circ, \mathrm{id})`$ | OI Wiki `ds/seg/` |
| **Iterative / zkw SegTree** | $`O(\log n)`$ (2–3× faster) | $2M$ ($`M=2^{\lceil\log_2(n+2)\rceil}`$) | Bottom-up open-interval bitwise traversal (`s ^ t ^ 1`); permanent tags (`标记永久化`) | Zhang Kunwei (2010), OI Wiki `ds/seg/` |
| **Segment Tree Binary Walk** | $`O(\log n)`$ | $4n$ | Descend left/right checking predicate on accumulated prefix (eliminates $`\log^2 n`$ binary search) | OI Wiki `ds/seg/`, CP-Algorithms |
| **Dynamic Allocation (动态开点)** | $`O(\log V)`$ | $`O(M \log V)`$ | Explicit `ls[p], rs[p]` pool for sparse $`V \le 10^9`$; allocate missing children in `pushdown` | OI Wiki `ds/seg/` |
| **Segment Tree Beats** | $`O(\log n)`$ / $`O(\log^2 n)`$ amort. | $4n$ | `(mx, se, cnt, sum)` three-way pruning + dual-channel historical tags | Ji Ruyi (2016), OI Wiki `ds/seg-beats/` |
| **Persistent (主席树)** | $`O(\log V)`$ | $`O((n+m)\log V)`$ | Path copying ($`O(\log V)`$ cloned nodes per update); prefix difference for range $k$-th | OI Wiki `ds/persistent-seg/` |
| **Merge & Split (合并/分裂)** | $`O(N \log V)`$ total / $`O(\log V)`$ split | $`O(N \log V)`$ | Node-destruction potential for tree DP merging; detached-prefix splitting | Ren Xuandi (2018), OI Wiki `ds/seg-merge-split/` |
| **Li Chao Tree (李超线段树)** | $`O(\log V)`$ line / $`O(\log^2 V)`$ seg | $4V$ or $`O(M\log V)`$ | Permanent tag storing dominant line at midpoint $m$; push losing line into 1 half | OI Wiki `ds/li-chao-tree/` |
| **Graph Construction (优化建图)** | $`O(\log n)`$ edges/op | $`O(n + m\log n)`$ edges | Out-tree (parent $`\to`$ child, wt 0) + In-tree (child $`\to`$ parent, wt 0) sharing leaves | OI Wiki `ds/seg/` |
| **Offline D&C (线段树分治)** | $`O(Q \log Q \cdot T_{\text{op}})`$ | $`O(Q \log Q)`$ | Attach object lifetime $`[t_l, t_r]`$ to time-tree nodes; DFS with rollback DSU/basis | OI Wiki `misc/seg-offline/` |
| **Nested Trees (树套树)** | $`O(\log^2 n)`$ | $`O(n \log^2 n)`$ | Outer Fenwick/SegTree + inner dynamic SegTree/BST for 2D / dynamic $k$-th | OI Wiki `ds/treetree/seg-seg/` |
| **Scanline / Coverage Tree** | $`O(\log V)`$ | $4V$ | Non-pushdown `cover_cnt` + `covered_len` (updates come in matched `+1/-1` pairs) | Xue Mao (2004), Lin Tao (2004) |

### Key Constant-Factor & Architectural Notes

1. **zkw Segment Tree & Permanent Tags (Zhang Kunwei, 2010):** When range updates are commutative (e.g., range add + range sum/min), storing tags permanently along the $`O(\log n)`$ canonical nodes and accumulating ancestor tags on the way up avoids `pushdown` entirely—essential for tight time/memory limits (like `1354D` with $`n, q \le 10^6`$ and 28 MB RAM) and persistent range updates.
2. **Segment Tree Walk vs. Binary Search + Query:** Whenever you need "first index $`r \ge l`$ where $`P(\text{query}(l, r))`$ fails" (e.g., `1208D`, `1439C`), walking the tree directly cuts $`O(\log^2 n)`$ to $`O(\log n)`$ with cleaner code.
3. **Fenwick Outer + Dynamic SegTree Inner:** In nested 2D problems, replacing the outer segment tree with a Fenwick tree halves memory and reduces runtime constant factors by ~3–4× while keeping $`O(\log^2 n)`$ complexity (OI Wiki `ds/treetree/fenwick-seg/`).

---

## 5. Idiomatic Reference Implementation (`C++23`) & Pitfall Guardrails

The following self-contained **C++23** file (compiled and verified with `-std=c++23 -O2 -Wall -Wextra -Wshadow`) provides:
1. A generic **Algebraic Lazy Segment Tree** (`LazySegTree`) with `max_right` binary walk, instantiated for **Affine (`mul` + `add`) + Range Sum** (Luogu P3373).
2. A compact **Segment Tree Beats** (`SegTreeBeats`) implementing Ji Ruyi's `chmin` + `add` + `sum` / `max`.
3. A deterministic **randomized brute-force stress harness** verifying both structures across thousands of operations—mirroring the exact stress-testing workflow recommended to cut your `WRONG_ANSWER` rate.

```cpp
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <limits>
#include <random>
#include <vector>

using i64 = std::int64_t;

// ============================================================================
// 1. Generic Algebraic Lazy Segment Tree (1-indexed heap, 4*n space, C++23)
//    Supports point_set, range_apply, range_query, and O(log n) max_right walk.
// ============================================================================
template <class S, auto op, auto e, class F, auto mapping, auto composition, auto id>
class LazySegTree {
public:
    LazySegTree() = default;
    explicit LazySegTree(const std::vector<S>& init) : n_(static_cast<int>(init.size())) {
        if (n_ == 0) return;
        tree_.assign(4 * n_, e());
        lazy_.assign(4 * n_, id());
        has_lazy_.assign(4 * n_, 0);
        build(1, 0, n_ - 1, init);
    }

    void point_set(int idx, const S& val) {
        assert(0 <= idx && idx < n_);
        point_set(1, 0, n_ - 1, idx, val);
    }

    // Apply tag f to [ql, qr] (0-indexed, inclusive)
    void range_apply(int ql, int qr, const F& f) {
        if (ql > qr || qr < 0 || ql >= n_) return;
        range_apply(1, 0, n_ - 1, std::max(0, ql), std::min(n_ - 1, qr), f);
    }

    // Query op(a[ql..qr]) (0-indexed, inclusive); returns e() if empty
    S range_query(int ql, int qr) {
        if (ql > qr || qr < 0 || ql >= n_) return e();
        return range_query(1, 0, n_ - 1, std::max(0, ql), std::min(n_ - 1, qr));
    }

    // Returns largest r in [l, n] such that pred(op(a[l..r-1])) == true.
    // Requires pred(e()) == true and monotonicity of pred over prefixes.
    template <class Pred>
    int max_right(int l, Pred pred) {
        assert(0 <= l && l <= n_);
        assert(pred(e()));
        if (l == n_) return n_;
        S acc = e();
        return max_right(1, 0, n_ - 1, l, acc, pred);
    }

private:
    int n_ = 0;
    std::vector<S> tree_;
    std::vector<F> lazy_;
    std::vector<std::uint8_t> has_lazy_;

    void apply_node(int p, const F& f) {
        tree_[p] = mapping(f, tree_[p]);
        lazy_[p] = has_lazy_[p] ? composition(f, lazy_[p]) : f;
        has_lazy_[p] = 1;
    }

    void pushdown(int p) {
        if (!has_lazy_[p]) return;
        apply_node(p << 1, lazy_[p]);
        apply_node(p << 1 | 1, lazy_[p]);
        lazy_[p] = id();
        has_lazy_[p] = 0;
    }

    void build(int p, int l, int r, const std::vector<S>& init) {
        if (l == r) {
            tree_[p] = init[l];
            return;
        }
        int m = l + (r - l) / 2;
        build(p << 1, l, m, init);
        build(p << 1 | 1, m + 1, r, init);
        tree_[p] = op(tree_[p << 1], tree_[p << 1 | 1]);
    }

    void point_set(int p, int l, int r, int idx, const S& val) {
        if (l == r) {
            tree_[p] = val;
            lazy_[p] = id();
            has_lazy_[p] = 0;
            return;
        }
        pushdown(p);
        int m = l + (r - l) / 2;
        if (idx <= m) point_set(p << 1, l, m, idx, val);
        else point_set(p << 1 | 1, m + 1, r, idx, val);
        tree_[p] = op(tree_[p << 1], tree_[p << 1 | 1]);
    }

    void range_apply(int p, int l, int r, int ql, int qr, const F& f) {
        if (ql <= l && r <= qr) {
            apply_node(p, f);
            return;
        }
        pushdown(p);
        int m = l + (r - l) / 2;
        if (ql <= m) range_apply(p << 1, l, m, ql, qr, f);
        if (qr > m) range_apply(p << 1 | 1, m + 1, r, ql, qr, f);
        tree_[p] = op(tree_[p << 1], tree_[p << 1 | 1]);
    }

    S range_query(int p, int l, int r, int ql, int qr) {
        if (ql <= l && r <= qr) return tree_[p];
        pushdown(p);
        int m = l + (r - l) / 2;
        if (qr <= m) return range_query(p << 1, l, m, ql, qr);
        if (ql > m) return range_query(p << 1 | 1, m + 1, r, ql, qr);
        return op(range_query(p << 1, l, m, ql, qr),
                  range_query(p << 1 | 1, m + 1, r, ql, qr));
    }

    template <class Pred>
    int max_right(int p, int l, int r, int ql, S& acc, Pred& pred) {
        if (r < ql) return n_;
        if (l >= ql) {
            S nxt = op(acc, tree_[p]);
            if (pred(nxt)) {
                acc = nxt;
                return n_;
            }
            if (l == r) return l;
        }
        pushdown(p);
        int m = l + (r - l) / 2;
        int res = max_right(p << 1, l, m, ql, acc, pred);
        if (res != n_) return res;
        return max_right(p << 1 | 1, m + 1, r, ql, acc, pred);
    }
};

// Instantiation: Range Affine (a*x + b) + Range Sum mod 998244353 (Luogu P3373)
constexpr i64 MOD = 998244353;

struct SumNode {
    i64 sum;
    int len;
};
struct AffineTag {
    i64 mul;
    i64 add;
};

SumNode op_sum(const SumNode& a, const SumNode& b) {
    i64 s = a.sum + b.sum;
    if (s >= MOD) s -= MOD;
    return {s, a.len + b.len};
}
SumNode e_sum() { return {0, 0}; }
SumNode map_affine(const AffineTag& f, const SumNode& x) {
    return {(f.mul * x.sum + f.add * x.len) % MOD, x.len};
}
// Parent tag f applied AFTER child tag g: f(g(x)) = (f.mul*g.mul)x + (f.mul*g.add + f.add)
AffineTag comp_affine(const AffineTag& f, const AffineTag& g) {
    return {(f.mul * g.mul) % MOD, (f.mul * g.add + f.add) % MOD};
}
AffineTag id_affine() { return {1, 0}; }

// ============================================================================
// 2. Segment Tree Beats (Ji Ruyi 2016): Range chmin + Range add + Sum / Max
// ============================================================================
class SegTreeBeats {
public:
    static constexpr i64 NEG_INF = std::numeric_limits<i64>::min() / 4;

    explicit SegTreeBeats(const std::vector<i64>& a) : n_(static_cast<int>(a.size())) {
        tr_.resize(4 * n_);
        build(1, 0, n_ - 1, a);
    }

    void range_add(int ql, int qr, i64 v) { range_add(1, 0, n_ - 1, ql, qr, v); }
    void range_chmin(int ql, int qr, i64 v) { range_chmin(1, 0, n_ - 1, ql, qr, v); }
    i64 range_sum(int ql, int qr) { return range_sum(1, 0, n_ - 1, ql, qr); }
    i64 range_max(int ql, int qr) { return range_max(1, 0, n_ - 1, ql, qr); }

private:
    struct Node {
        i64 sum = 0;
        i64 mx = NEG_INF;
        i64 se = NEG_INF;
        int cnt = 0;
        int len = 0;
        i64 add = 0;
    };

    int n_ = 0;
    std::vector<Node> tr_;

    void pushup(int p) {
        const Node& L = tr_[p << 1];
        const Node& R = tr_[p << 1 | 1];
        Node& cur = tr_[p];
        cur.sum = L.sum + R.sum;
        cur.len = L.len + R.len;
        if (L.mx == R.mx) {
            cur.mx = L.mx;
            cur.cnt = L.cnt + R.cnt;
            cur.se = std::max(L.se, R.se);
        } else if (L.mx > R.mx) {
            cur.mx = L.mx;
            cur.cnt = L.cnt;
            cur.se = std::max(L.se, R.mx);
        } else {
            cur.mx = R.mx;
            cur.cnt = R.cnt;
            cur.se = std::max(L.mx, R.se);
        }
    }

    void apply_add(int p, i64 v) {
        Node& cur = tr_[p];
        cur.sum += v * cur.len;
        cur.mx += v;
        if (cur.se != NEG_INF) cur.se += v;
        cur.add += v;
    }

    void apply_chmin(int p, i64 v) {
        Node& cur = tr_[p];
        if (v >= cur.mx) return;
        cur.sum += (v - cur.mx) * cur.cnt;
        cur.mx = v;
    }

    void pushdown(int p) {
        if (tr_[p].add != 0) {
            apply_add(p << 1, tr_[p].add);
            apply_add(p << 1 | 1, tr_[p].add);
            tr_[p].add = 0;
        }
        // Implicit chmin tag: parent's mx is strictly smaller than child's mx
        apply_chmin(p << 1, tr_[p].mx);
        apply_chmin(p << 1 | 1, tr_[p].mx);
    }

    void build(int p, int l, int r, const std::vector<i64>& a) {
        if (l == r) {
            tr_[p] = {a[l], a[l], NEG_INF, 1, 1, 0};
            return;
        }
        int m = l + (r - l) / 2;
        build(p << 1, l, m, a);
        build(p << 1 | 1, m + 1, r, a);
        pushup(p);
    }

    void range_add(int p, int l, int r, int ql, int qr, i64 v) {
        if (ql <= l && r <= qr) {
            apply_add(p, v);
            return;
        }
        pushdown(p);
        int m = l + (r - l) / 2;
        if (ql <= m) range_add(p << 1, l, m, ql, qr, v);
        if (qr > m) range_add(p << 1 | 1, m + 1, r, ql, qr, v);
        pushup(p);
    }

    void range_chmin(int p, int l, int r, int ql, int qr, i64 v) {
        if (v >= tr_[p].mx) return;
        if (ql <= l && r <= qr && v > tr_[p].se) {
            apply_chmin(p, v);
            return;
        }
        pushdown(p);
        int m = l + (r - l) / 2;
        if (ql <= m) range_chmin(p << 1, l, m, ql, qr, v);
        if (qr > m) range_chmin(p << 1 | 1, m + 1, r, ql, qr, v);
        pushup(p);
    }

    i64 range_sum(int p, int l, int r, int ql, int qr) {
        if (ql <= l && r <= qr) return tr_[p].sum;
        pushdown(p);
        int m = l + (r - l) / 2;
        i64 res = 0;
        if (ql <= m) res += range_sum(p << 1, l, m, ql, qr);
        if (qr > m) res += range_sum(p << 1 | 1, m + 1, r, ql, qr);
        return res;
    }

    i64 range_max(int p, int l, int r, int ql, int qr) {
        if (ql <= l && r <= qr) return tr_[p].mx;
        pushdown(p);
        int m = l + (r - l) / 2;
        i64 res = NEG_INF;
        if (ql <= m) res = std::max(res, range_max(p << 1, l, m, ql, qr));
        if (qr > m) res = std::max(res, range_max(p << 1 | 1, m + 1, r, ql, qr));
        return res;
    }
};

// ============================================================================
// 3. Deterministic Randomized Stress Harness (Brute-Force Oracle)
// ============================================================================
int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    std::mt19937_64 rng(20261202);

    // Stress-test LazySegTree (Affine + Sum + max_right on non-negative weights)
    {
        const int n = 37;
        std::vector<i64> brute(n);
        std::vector<SumNode> init(n);
        for (int i = 0; i < n; ++i) {
            brute[i] = static_cast<i64>(rng() % 100);
            init[i] = {brute[i], 1};
        }
        LazySegTree<SumNode, op_sum, e_sum, AffineTag, map_affine, comp_affine, id_affine> seg(init);

        for (int step = 0; step < 2000; ++step) {
            int l = static_cast<int>(rng() % n);
            int r = static_cast<int>(rng() % n);
            if (l > r) std::swap(l, r);
            int type = static_cast<int>(rng() % 3);
            if (type == 0) {
                i64 a = static_cast<i64>(rng() % 10);
                i64 b = static_cast<i64>(rng() % 100);
                seg.range_apply(l, r, {a, b});
                for (int i = l; i <= r; ++i) brute[i] = (a * brute[i] + b) % MOD;
            } else if (type == 1) {
                i64 v = static_cast<i64>(rng() % 100);
                seg.point_set(l, {v, 1});
                brute[l] = v;
            } else {
                i64 expected = 0;
                for (int i = l; i <= r; ++i) expected = (expected + brute[i]) % MOD;
                assert(seg.range_query(l, r).sum == expected);
            }
        }
    }

    // Stress-test SegTreeBeats (chmin + add + sum + max)
    {
        const int n = 41;
        std::vector<i64> brute(n);
        for (int i = 0; i < n; ++i) brute[i] = static_cast<i64>(rng() % 201) - 100;
        SegTreeBeats beats(brute);

        for (int step = 0; step < 2000; ++step) {
            int l = static_cast<int>(rng() % n);
            int r = static_cast<int>(rng() % n);
            if (l > r) std::swap(l, r);
            int type = static_cast<int>(rng() % 4);
            if (type == 0) {
                i64 v = static_cast<i64>(rng() % 41) - 20;
                beats.range_add(l, r, v);
                for (int i = l; i <= r; ++i) brute[i] += v;
            } else if (type == 1) {
                i64 v = static_cast<i64>(rng() % 201) - 100;
                beats.range_chmin(l, r, v);
                for (int i = l; i <= r; ++i) brute[i] = std::min(brute[i], v);
            } else if (type == 2) {
                i64 expected = 0;
                for (int i = l; i <= r; ++i) expected += brute[i];
                assert(beats.range_sum(l, r) == expected);
            } else {
                i64 expected = SegTreeBeats::NEG_INF;
                for (int i = l; i <= r; ++i) expected = std::max(expected, brute[i]);
                assert(beats.range_max(l, r) == expected);
            }
        }
    }

    std::cout << "All LazySegTree and SegTreeBeats stress tests passed!\n";
    return 0;
}
```

### Pitfall & Invariant Guardrail Checklist (Calibrated to `Raiden_Shougun`'s Verdict Profile)

- **Preventing `WRONG_ANSWER` (52/126 submissions — 41.3%):**
  1. **Lazy Composition Direction:** Always verify `composition(parent, child)` applies `child` first and `parent` second. For affine tags, `(a_p, b_p) ∘ (a_c, b_c) = (a_p a_c, a_p b_c + b_p)`—never add before multiplying.
  2. **Non-Commutative Merge Order:** Always write `op(left_child, right_child)` in `pushup`, `range_query`, and `max_right`. Never assume `op(a, b) == op(b, a)`.
  3. **Missing `pushdown`:** Every descending operation—including `point_set`, `range_query`, and `max_right`—must call `pushdown(p)` before reading children.
  4. **Sentinel & Zero-Tag Collisions:** For range-assign problems (like `1478E` or `558E`), `0` is a valid assigned value; use an explicit `has_lazy` flag (as in `LazySegTree` above) or a sentinel outside the value domain (e.g., `-1`). In `SegTreeBeats`, initialize `se = NEG_INF` (never `0`, which breaks negative arrays!).
  5. **64-bit Overflow:** Always compute `sum += 1LL * len * val` with `int64_t` (`i64`) before multiplying; `int * int` overflows silently on $`n \le 2 \times 10^5, v \le 10^9`$.
  6. **30-Second Stress Test Rule:** Whenever you write a custom lazy tag or monoid in a Div. 2 D/E, test it against a 15-line brute-force loop on $`n \le 20, q \le 500`$ before submitting.
- **Preventing `RUNTIME_ERROR` (4/126):**
  - Allocate `4 * n` for recursive trees (Theorem 2). Guard against empty intervals (`ql > qr`).
  - In dynamic/persistent segment trees, **never hold raw references or pointers into a growing `std::vector<Node>`** (`tr[p].ls = new_node()` triggers UB if `push_back` reallocates); either `reserve()` upfront or assign to a local `int child = new_node(); tr[p].ls = child;`.
- **Preventing `TIME_LIMIT_EXCEEDED` (4/126) & `MEMORY_LIMIT_EXCEEDED` (1/126):**
  - Always include `std::ios::sync_with_stdio(false); std::cin.tie(nullptr);`.
  - When $`n = 10^6`$ with tight memory (e.g., `1354D` has a **28 MB** limit!), avoid `std::vector` of heavy structs or `4n` 64-bit nodes; use `int32_t` counts, iterative zkw (`2M`), or a Fenwick tree with binary lifting.

---

## 6. Curated Topic Problemset (Personalized Practice Ladder)

All **12 problems** below are **verified unsolved** for `Raiden_Shougun` (strictly zero overlap with the 61 IDs in `solved_problem_ids` in `data/cf_profile.json`). Already-solved segment-tree problems (`438D`, `526F`, `997E`) are intentionally excluded.

### Tier 1: Foundational / Warm-up (1600–1700) — Lock In Mechanics & Clean Monoids

| Problem | Rating | Specific Variant / Sub-technique Tested | 1-Line Non-Spoiler Starting Hint |
| :--- | :---: | :--- | :--- |
| [1234D — Distinct Characters Queries](https://codeforces.com/problemset/problem/1234/D) | 1600 | Point update, 26-bit bitmask monoid merge | Represent each interval's character set as a single 32-bit integer mask merged with bitwise OR. |
| [339D — Xenia and Bit Operations](https://codeforces.com/problemset/problem/339/D) | 1700 | Complete binary tree ($`2^n`$ leaves), level-alternating OR/XOR merge | Track each node's height above the leaves so `pushup` chooses OR on odd heights and XOR on even heights. |

### Tier 2: Core Target Band (1800–2000) — Primary Rating-Push Drills

| Problem | Rating | Specific Variant / Sub-technique Tested | 1-Line Non-Spoiler Starting Hint |
| :--- | :---: | :--- | :--- |
| [920F — SUM and REPLACE](https://codeforces.com/problemset/problem/920/F) | 1900 | Potential-pruned range update (divisor count $d(x)$) | Precompute $d(x)$ up to $`10^6`$ and skip any subtree whose maximum value is already $`\le 2`$. |
| [1208D — Restore Permutation](https://codeforces.com/problemset/problem/1208/D) | 1900 | $`O(\log n)`$ segment tree binary walk on prefix sums | Process the array from right to left and walk the tree to find the smallest unused value whose prefix sum exceeds $`s_i`$. |
| [1354D — Multiset](https://codeforces.com/problemset/problem/1354/D) | 1900 | Value segment tree $k$-th order statistic under tight 28 MB memory | Maintain frequency counts over $[1, n]$ using compact 32-bit integers and descend left/right by comparing $k$ with the left child's count. |
| [1478E — Nezzar and Binary String](https://codeforces.com/problemset/problem/1478/E) | 1900 | Reverse-time lazy range-assign + range-sum | Work backwards from the target string $f$ to $s$: each interval must be forced to its strict majority bit before the query. |
| [380C — Sereja and Brackets](https://codeforces.com/problemset/problem/380/C) | 2000 | Non-commutative monoid merge `(matched, open, close)` | When merging left and right intervals, pair `min(L.open, R.close)` unmatched brackets across the boundary. |
| [242E — XOR on Segment](https://codeforces.com/problemset/problem/242/E) | 2000 | Bit-decomposed lazy flip (20 bits) + range sum | Decompose each number into 20 independent bits so XOR by $x$ flips the `ones` count to `len - ones` on every bit set in $x$. |

### Tier 3: Stretch / Olympiad-Level (2100–2600) — Advanced Variants & National Team Techniques

| Problem | Rating | Specific Variant / Sub-technique Tested | 1-Line Non-Spoiler Starting Hint |
| :--- | :---: | :--- | :--- |
| [1555E — Boring Segments](https://codeforces.com/problemset/problem/1555/E) | 2100 | Two pointers + lazy range-add / global-min coverage | Sort segments by weight and map each segment $[l, r]$ to unit edges $[l, r-1]$ so full connectivity equals global minimum $> 0$. |
| [600E — Lomsat gelral](https://codeforces.com/problemset/problem/600/E) | 2300 | Dynamic segment tree merging on trees (Ren Xuandi 2018 overall DP) | Give each vertex a dynamic value segment tree over colors tracking `(max_freq, color_sum)` and merge children bottom-up in $`O(n \log n)`$. |
| [1439C — Greedy Shopping](https://codeforces.com/problemset/problem/1439/C) | 2400 | Monotone array lazy `chmax` (range-assign on suffix) + binary walk | Exploit non-increasing monotonicity so `chmax` on $[1, x]$ reduces to range-assigning a single contiguous subinterval, then greedily jump via tree walks. |
| [786B — Legacy](https://codeforces.com/problemset/problem/786/B) | 2600 | Segment tree optimized graph construction (in-tree/out-tree) + Dijkstra | Build a downward out-tree and an upward in-tree sharing leaves with 0-weight internal edges to expand each range-edge into $`O(\log n)`$ edges. |

---

## 7. Primary Source Citations

### 7.1 OI Wiki Primary Sources (Priority 1)

1. **OI Wiki — Segment Tree (线段树):** `https://oi-wiki.org/ds/seg/` — dyadic decomposition, $4n$ space proof, monoid/endomorphism lazy propagation, affine tags (Luogu P3373), dynamic allocation, iterative zkw segment tree, and segment tree optimized graph construction.
2. **OI Wiki — Segment Tree Beats & Historical Extrema (区间最值操作 & 区间历史最值):** `https://oi-wiki.org/ds/seg-beats/` — `(mx, se, cnt, sum)` pruning, potential proofs, tag lifespan, and dual-channel historical extrema (Luogu P6242).
3. **OI Wiki — Persistent Segment Tree (可持久化线段树):** `https://oi-wiki.org/ds/persistent-seg/` — path copying, static range $k$-th smallest (Luogu P3834), and permanent tags.
4. **OI Wiki — Segment Tree Merging & Splitting (线段树合并与分裂):** `https://oi-wiki.org/ds/seg-merge-split/` — amortized $`O(N \log V)`$ merge proof and $`O(\log V)`$ split.
5. **OI Wiki — Li Chao Segment Tree (李超线段树):** `https://oi-wiki.org/ds/li-chao-tree/` — permanent-tag midpoint line/segment dominance (`[HEOI2013] Segment`, Luogu P4097).
6. **OI Wiki — Nested Segment Trees (树套树):** `https://oi-wiki.org/ds/treetree/seg-seg/` and `https://oi-wiki.org/ds/treetree/fenwick-seg/` — 2D segment trees and Fenwick-outer optimizations.
7. **OI Wiki — Offline Segment Tree Divide and Conquer (线段树分治):** `https://oi-wiki.org/misc/seg-offline/` — time-axis interval decomposition with rollback structures.

### 7.2 Chinese National Team Papers & Monographs (Priority 2)

1. **Lin Tao (林涛), 2004** — *《线段树的应用》* (*Applications of Segment Trees*), 2004年国家集训队论文.
2. **Xue Mao (薛矛), 2004** — *《解决动态统计问题的两把利刃——剖析线段树与矩形切割》* (*Two Sharp Blades for Dynamic Statistics: Dissecting Segment Trees and Rectangle Cutting*), 2004年国家集训队论文.
3. **Zhang Kunwei (张昆玮 / zkw), 2010** — *《统计的力量——线段树全接触》* (*The Power of Statistics: Complete Contact with Segment Trees*), Tsinghua / NOI Winter Camp Monograph (zkw segment tree, permanent tags, differential values).
4. **Ji Ruyi (吉如一), 2016** — *《区间最值操作与历史最值问题》* (*Interval Most-Value Operations and Historical Most-Value Problems*), IOI 2016 中国国家候选队论文集 (Segment Tree Beats potential proofs, tag lifespan, HDU 5306 / Luogu P4314 / P6242).
5. **Ren Xuandi (任轩笛), 2018** — *《解决树上连通块问题的一些技巧和工具》* (*Techniques and Tools for Tree Connected Component Problems*), IOI 2018 中国国家候选队论文集 (Overall DP via Segment Tree Merging).

### 7.3 Official Codeforces API & Problemset Metadata (Priority 3)

- **Codeforces API:** `https://codeforces.com/apiHelp` (used via `scripts/sync_cf_profile.py` to generate `data/cf_profile.json` and verify `solved_problem_ids`).
- **Curated Unsolved Problems:** `1234D`, `339D`, `920F`, `1208D`, `1354D`, `1478E`, `380C`, `242E`, `1555E`, `600E`, `1439C`, `786B`.
- **Excluded Already-Solved Problems:** `438D`, `526F`, `997E`.

### 7.4 International Cross-Checks (Priority 4 — Supplement Only)

- **CP-Algorithms — Segment Tree:** `https://cp-algorithms.com/data_structures/segment_tree.html`
- **USACO Guide — Segment Tree Beats:** `https://usaco.guide/advanced/seg-tree-beats`
- **USACO Guide — Persistent Data Structures:** `https://usaco.guide/advanced/persistent`
