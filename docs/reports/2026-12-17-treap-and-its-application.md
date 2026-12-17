# Deep Dive: Treap and Its Applications

- **Date:** 2026-12-17
- **Handle:** `Raiden_Shougun` (rating 1764, expert; recommended practice band 1800–2000)
- **Research notes:** [treap-and-its-application.md](../research/treap-and-its-application.md)
- **Verification status:** OI Wiki claims are from search summaries, not a page fetch. Codeforces ratings come from a search summary. Luogu tiers come from a search summary. No QOJ problem ID could be verified. See [Section 7](#7-primary-source-citations).

## 1. Executive Context & Personalization

- **Weak-tag gap:** `data/cf_profile.md` lists `segment trees` as solved=0 and `divide and conquer` as a weak tag. `data structures` is a strong tag (14 solved). Treap fills the gap for sequence and ordered-set problems that segment trees handle awkwardly: insert or delete at a position, split and concatenate, cyclic shifts.
- **Band fit:** the practice band is 1800–2000. Treap problems on Codeforces start near 1800 (863D) and reach 2800 (702F). Most of the value is in 2000–2300 problems that need a split/merge mindset.
- **Language:** C++23. The reference code in Section 5 is C++23, uses a `vector` pool, and `mt19937_64` priorities.
- **Verdict pattern:** 52 `WRONG_ANSWER` against 61 `OK`, and 4 `TIME_LIMIT_EXCEEDED`. Treap bugs are mostly WA: a stale `size`, a missed lazy push-down, a wrong split boundary. Section 5 has a stress-test guardrail aimed at that pattern.
- **Prerequisite check:** Codeforces 455D (Serega and Fun) is the classic implicit-Treap problem, but it is already in `solved_problem_ids`, so it is excluded from the problemset.

## 2. Progressive Intuition

Work through these hints in order. Stop as soon as the next step is obvious.

1. **Hint 1.** A plain BST degrades when keys arrive in sorted order. What property of the insertion order makes the shape good on average?
2. **Hint 2.** Suppose each key gets a random number. Which tree shapes could you force by also demanding an order on those numbers?
3. **Hint 3.** Try tiny cases by hand: three keys with three different random numbers. How many valid trees are there?
4. **Hint 4.** Next, ask a different question: if you had two ordered trees, what is the cheapest way to cut one by a key, or to glue two together? Which single node must be the new root when gluing?
5. **Hint 5.** Now suppose the "key" is only the position in a sequence. What extra number per node lets you find the $`k`$-th element?
6. **Hint 6.** For a range operation, which trees do you need to isolate the range, and what must you do to a lazy flag before descending past it?

Section 3 states the mechanism and proves it.

## 3. Formal Theory & Proofs

### 3.1 Definition

A treap stores nodes with a key $`k_v`$ and a priority $`p_v`$. It satisfies:

- BST order: the keys in the left subtree are less than $`k_v`$ and the keys in the right subtree are greater.
- Heap order: $`p_v`$ is greater than the priorities of its children (max-heap here; OI Wiki uses the equivalent convention up to sign).

**Lemma 1 (uniqueness).** For distinct keys and distinct priorities, exactly one treap exists.

*Proof.* The root must be the node with maximum priority. By BST order the nodes with smaller keys form the left subtree and the larger keys form the right subtree. Apply the argument recursively to both sides. Each choice is forced. $`\square`$

So the treap is the Cartesian tree of the sequence of priorities in key order. This is the same argument given in OI Wiki's Treap page and in the 董炜隽 paper (Section 7).

### 3.2 Expected depth

Sort the keys and call the node of rank $`i`$ node $`i`$. Priorities are i.i.d. continuous random variables.

**Lemma 2.** For $`i \ne j`$, node $`j`$ is an ancestor of node $`i`$ if and only if $`j`$ has the largest priority among the $`|i-j|+1`$ nodes with ranks between $`i`$ and $`j`$ inclusive.

*Proof.* Let $`I`$ be the set of nodes with ranks between $`i`$ and $`j`$ inclusive, and let $`m`$ be the node of maximum priority in $`I`$. Every node of $`I`$ lies in the subtree of $`m`$ or is $`m`$ itself. Reason: the lowest common ancestor $`c`$ of $`i`$ and $`j`$ has a rank in $`I`$ by BST order, and it has a higher priority than both nodes unless it is one of them, so $`c = m`$. Hence $`m`$ is an ancestor of both $`i`$ and $`j`$, or equal to one of them.

- If $`j = m`$, then $`j`$ is an ancestor of $`i`$.
- If $`j \ne m`$, then $`m`$ is the lowest common ancestor and $`m \ne j`$. Either $`m = i`$, so $`i`$ is an ancestor of $`j`$, or $`i`$ and $`j`$ lie in different subtrees of $`m`$. In both cases $`j`$ is not an ancestor of $`i`$. $`\square`$

By symmetry among the interval nodes:

```math
\Pr[j \text{ is an ancestor of } i] = \frac{1}{|i-j|+1}
```

Summing over $`j`$ gives the expected number of ancestors, which is the expected depth (counting the root as depth 0):

```math
\mathbb{E}[\operatorname{depth}(i)] = \sum_{j \ne i} \frac{1}{|i-j|+1} \le 2\left(H_n - 1\right) = O(\log n)
```

Here $`H_n = \sum_{m=1}^{n} 1/m`$ and the inequality holds because the left and right sides contribute at most $`H_n-1`$ each. This is the Aragon and Seidel argument for randomized search trees.

> [!NOTE]
> The expectation bounds the depth of one node. For a high-probability bound, here is a sketch. Node $`i`$ has depth at least $`d`$ only if enough of the indicator events "node $`j`$ is an ancestor of $`i`$" occur. These events are independent across $`j`$ on each side of $`i`$ (Seidel and Aragon, 1996, via the backwards analysis of the priorities). The sum of independent indicators has mean $`\mu \le 2\ln n`$, and the Chernoff bound $`\Pr[X \ge (1+\delta)\mu] \le \left(e^{\delta}/(1+\delta)^{1+\delta}\right)^{\mu}`$ with $`1+\delta = c`$ for a large constant $`c`$ gives $`\Pr[\operatorname{depth}(i) \ge c\,2\ln n] \le n^{-2}`$. A union bound over $`n`$ nodes gives height $`O(\log n)`$ with probability at least $`1 - 1/n`$. I took the independence claim from memory and did not check it against the paper, so verify it before citing.

### 3.3 Split and merge

**`merge(a, b)`** requires every key in `a` to be smaller than every key in `b`. Let `x` be the root of `a` and `y` the root of `b`.

- If $`p_x > p_y`$, then `x` stays root. Its left subtree is unchanged and its right subtree becomes `merge(x.right, b)`.
- Otherwise `y` stays root and its left subtree becomes `merge(a, y.left)`.

*Correctness.* By induction on $`|a|+|b|`$. The new root has the largest priority overall, so heap order holds at the root. BST order holds because all keys of `a` are less than all keys of `b`. The recursive call preserves both invariants on the smaller instance.

**`split(t, k)`** returns `(a, b)` where `a` holds the elements that go left and `b` the rest. For a split by position, `a` holds the first $`k`$ elements. If the left subtree plus the root fit inside the first $`k`$, the root goes to `a` and we recurse on the right child. Otherwise the root goes to `b` and we recurse on the left child.

*Cost.* Each call descends one root-to-leaf path and does $`O(1)`$ work per node. By Section 3.2 the expected path length is $`O(\log n)`$. The output of `split` is a pair of valid treaps with the original priorities, and Lemma 1 says it is the unique treap of its key set. So the result has the same distribution as a treap built directly on those keys. This is why many operations in sequence keep the expected bound.

### 3.4 Derived operations

| Operation | Implementation | Expected cost |
| --- | --- | --- |
| Insert key `x` | split by key, merge left, new node, right | $`O(\log n)`$ |
| Delete key `x` | three-way split, drop the middle root, merge | $`O(\log n)`$ |
| Rank, k-th, predecessor | descend with subtree sizes | $`O(\log n)`$ |
| Range operation on positions `[l, r)` | split twice, tag the middle, merge twice | $`O(\log n)`$ |
| Persistent version | copy nodes on the split and merge paths | $`O(\log n)`$ new nodes |

### 3.5 Rotating treap versus FHQ treap

The rotating treap inserts as in a plain BST and then rotates up while the heap order is broken. Deletion rotates the node down until it is a leaf. The FHQ (范浩强) treap uses only `split` and `merge`. It is shorter, supports sequence operations, and persistent versions. The rotating version cannot support split and merge directly, so it cannot do range reversal.

### 3.6 Source mapping

- OI Wiki Treap page: definition, rotating and FHQ treap, complexity. Reached through search summaries only.
- 董炜隽 national team paper (2018), 《浅谈Splay与Treap的性质及其应用》: properties of Treap, finger search, weight-balance. I did not open the paper, so I give no page numbers.
- Aragon and Seidel, *Randomized Search Trees* (1989, 1996): the expected-depth argument. This is cited from memory.

## 4. Variants, Extensions & Constant-Factor Optimizations

- **Implicit treap (sequence).** Key is the position. Needs `size`. Supports insert at index, delete at index, range reverse, cyclic shift, range sum. Codeforces 863D, 899F, and 38G fit here.
- **Lazy tags.** Reverse, add, assign. Rule: push down at the top of `split` and `merge` before reading or changing children. Pull up after the children change.
- **Persistent treap.** Replace in-place edits by creating a copy of each node on the path. Each operation adds $`O(\log n)`$ nodes. With lazy tags you must copy a node before pushing its tag, so memory is larger by a constant factor. Luogu P3835 and P5055 are the templates.
- **Treap with merge of two arbitrary treaps (union).** Used in problems like 702F, where sets of values are split by threshold and then merged back. The merge of two overlapping treaps is more expensive than the ordered merge, and its amortized bound needs a separate argument. I did not verify it from a primary source, so treat the claim as unconfirmed.
- **Augmented data.** Store subtree sum, minimum, or maximum subarray sum (Luogu P2042). The combine function must be associative and respect reversal (swap prefix and suffix values when flipping).
- **Constant-factor tips.**
  - Build from a sorted array in $`O(n)`$ with a stack (Cartesian tree construction) when the initial array is large.
  - Pre-allocate the node pool with `reserve` and index nodes by `int`.
  - Prefer split/merge by size to avoid comparing keys.
  - Use a 64-bit priority to make ties negligible.
  - Fast I/O: `ios::sync_with_stdio(false); cin.tie(nullptr);`.
  - Treap is typically slower than a segment tree or Fenwick tree by a constant factor of about 3 to 10 on the same operations (a rule of thumb, not a measured value from this run). Choose the simpler structure when the problem allows an offline solution.
- **Alternatives.** Splay trees have amortized bounds. Scapegoat and weight-balanced trees give deterministic bounds. A treap is the shortest to code.

## 5. Idiomatic Reference Implementation (C++23) & Pitfall Guardrails

The code below is an implicit FHQ treap with lazy reverse and subtree sums. It compiled with `g++ -std=c++23 -O2 -Wall -Wextra` and passed 300 randomized stress rounds, each checking reverse and range sum against a `std::vector` brute force. The test `main` is part of the snippet.

```cpp
#include <bits/stdc++.h>
using namespace std;

struct Treap {
    struct Node {
        int l = 0, r = 0, sz = 0;
        uint64_t pri = 0;
        long long val = 0, sum = 0;
        bool rev = false;
    };
    vector<Node> t;
    mt19937_64 rng{static_cast<uint64_t>(chrono::steady_clock::now().time_since_epoch().count())};
    int root = 0;

    explicit Treap(size_t cap = 0) { t.reserve(cap + 1); t.emplace_back(); }  // node 0 = null

    int make(long long v) {
        t.push_back({0, 0, 1, rng(), v, v, false});
        return (int)t.size() - 1;
    }
    void pull(int u) {
        t[u].sz = t[t[u].l].sz + t[t[u].r].sz + 1;
        t[u].sum = t[t[u].l].sum + t[t[u].r].sum + t[u].val;
    }
    void apply_rev(int u) { if (u) { t[u].rev ^= true; swap(t[u].l, t[u].r); } }
    void push(int u) {
        if (t[u].rev) { apply_rev(t[u].l); apply_rev(t[u].r); t[u].rev = false; }
    }
    // first k elements -> a, rest -> b
    void split(int u, int k, int& a, int& b) {
        if (!u) { a = b = 0; return; }
        push(u);
        if (t[t[u].l].sz >= k) { b = u; split(t[u].l, k, a, t[u].l); }
        else { a = u; split(t[u].r, k - t[t[u].l].sz - 1, t[u].r, b); }
        pull(u);
    }
    int merge(int a, int b) {
        if (!a || !b) return a | b;
        if (t[a].pri > t[b].pri) { push(a); t[a].r = merge(t[a].r, b); pull(a); return a; }
        push(b); t[b].l = merge(a, t[b].l); pull(b); return b;
    }
    void push_back(long long v) { root = merge(root, make(v)); }
    void reverse(int l, int r) {  // 0-indexed, [l, r)
        int a, b, c; split(root, l, a, b); split(b, r - l, b, c);
        apply_rev(b); root = merge(merge(a, b), c);
    }
    long long range_sum(int l, int r) {
        int a, b, c; split(root, l, a, b); split(b, r - l, b, c);
        long long s = t[b].sum; root = merge(merge(a, b), c); return s;
    }
    void dump(int u, vector<long long>& o) {
        if (!u) return; push(u); dump(t[u].l, o); o.push_back(t[u].val); dump(t[u].r, o);
    }
};

int main() {
    mt19937 g(7);
    for (int it = 0; it < 300; ++it) {
        int n = g() % 40 + 1;
        Treap tr(n); vector<long long> v;
        for (int i = 0; i < n; ++i) { long long x = (long long)(g() % 2000001) - 1000000; v.push_back(x); tr.push_back(x); }
        for (int q = 0; q < 60; ++q) {
            int l = g() % n, r = g() % n + 1; if (l >= r) swap(l, r), r++; if (r > n) { l = 0; r = n; }
            if (g() & 1) { reverse(v.begin() + l, v.begin() + r); tr.reverse(l, r); }
            else assert(tr.range_sum(l, r) == accumulate(v.begin() + l, v.begin() + r, 0LL));
        }
        vector<long long> o; tr.dump(tr.root, o); assert(o == v);
    }
    puts("OK");
}
```

### Pitfall checklist (tuned to the user's WA/TLE history)

- [ ] Call `push(u)` at the start of `split` and `merge` for any lazy tag, before reading `t[u].l` or `t[u].r`.
- [ ] Call `pull(u)` after every change of a child pointer, including the node you return from `merge`.
- [ ] Keep node 0 as a null node with `sz = 0` and `sum = 0`. Never call `pull(0)` or modify node 0. `apply_rev` guards against 0.
- [ ] Use `long long` for sums. A sum of $`10^5`$ values of size $`10^9`$ overflows `int`.
- [ ] Use half-open ranges `[l, r)` consistently and convert 1-indexed problem input once, at the input boundary.
- [ ] For a split by value with duplicates, decide `<` or `<=` once and use the same rule in delete, rank, and insert.
- [ ] Recursion depth is the treap depth, about $`2\ln n`$ to $`3\ln n`$ on average, so it is safe. Do not use a deterministic priority such as an increasing counter, because it makes the tree a chain.
- [ ] Persistent version: copy a node before mutating it, including inside `push`.
- [ ] `RUNTIME_ERROR`: check `l < r <= n` before you split, and never index a node id past the pool. With `vector::push_back` a reference such as `t[u]` can dangle after `make()`, so call `make()` before you take references, as the code above does.
- [ ] `MEMORY_LIMIT_EXCEEDED`: the pool holds one node per inserted element, so reserve about $`n + q`$ nodes. A persistent treap needs about $`q \cdot c \log n`$ nodes, so budget it first and use `int` indices and 32-bit sizes where the limits allow.
- [ ] `COMPILATION_ERROR`: submit as C++23 (GCC 14 on your profile) and avoid non-portable headers. `bits/stdc++.h` is fine on Codeforces. Cast the `chrono` count to `uint64_t` before seeding, as the code above does, or narrowing fails to compile.
- [ ] Stress-test against a brute-force `vector` before submitting, as the `main` above does.

## 6. Curated Topic Problemset (Personalized Practice Ladder)

All Codeforces IDs here were checked against `solved_problem_ids` in `data/cf_profile.json` and none overlap. Codeforces ratings come from a search summary and not from the Codeforces API. Luogu levels (1 to 7, shown as level N/7) also come from a search summary. Direct page fetches are blocked in this sandbox, so nothing was checked against the Codeforces API. QOJ 16790 is included but unconfirmed (see the warning below).

### Foundational / Warm-up

| Platform & ID | Rating / Difficulty | Variant tested | Starting hint |
| --- | --- | --- | --- |
| Luogu [P3369](https://www.luogu.com.cn/problem/P3369) 普通平衡树 | Luogu level 5/7 (提高+/省选−) | Value treap: insert, delete, rank, k-th, predecessor, successor | Split by value, act on the middle, merge back. |
| Luogu [P3391](https://www.luogu.com.cn/problem/P3391) 文艺平衡树 | Luogu level 5/7 (提高+/省选−) | Implicit treap with lazy range reverse | Split out the range, flip a flag, and push it down before descending. |
| Luogu [P6136](https://www.luogu.com.cn/problem/P6136) 普通平衡树（数据加强版） | Luogu level 5/7 (提高+/省选−) | Value treap under a larger size and forced-online queries | The constant factor now matters: use an array pool and fast I/O. |
| Codeforces [863D](https://codeforces.com/problemset/problem/863/D) Yet Another Array Queries Problem | CF 1800 | Implicit treap, cyclic shift and reverse (an offline solution also exists) | Ask what happens to positions if you process the queries in reverse order. |

### Core Target Band (1800–2000 and just above)

Treap problems rated 1900–2000 are rare, and I could not verify any in this run. 863D (1800) is the closest. The 2100 and 2300 entries are the nearest verified-by-search substitutes, so treat them as a mild stretch.

| Platform & ID | Rating / Difficulty | Variant tested | Starting hint |
| --- | --- | --- | --- |
| Codeforces [899F](https://codeforces.com/problemset/problem/899/F) Letters Removing | CF 2100 | Implicit treap or ordered structure with deletion by position and per-character sets | Positions shift after deletion, so convert the original positions into current ranks. |
| Luogu [P3835](https://www.luogu.com.cn/problem/P3835) 可持久化平衡树 | Luogu level 6/7 (省选/NOI−) | Persistent value treap | Each version needs its own root, and an edit only copies the nodes on the path. |
| Codeforces [38G](https://codeforces.com/problemset/problem/38/G) Queue | CF 2300 | Implicit treap with a monotone aggregate to find the insert position | Which aggregate lets you binary-search the insert position on the tree? |

### Stretch / Olympiad-Level

| Platform & ID | Rating / Difficulty | Variant tested | Starting hint |
| --- | --- | --- | --- |
| QOJ [16790](https://qoj.ac/problem/16790) Bad Treap | ICPC NWRC 2019 (CF-equivalent unknown) | Treap properties and structure (unconfirmed) | Read what the statement says about the priorities before you code anything. |
| Luogu [P5055](https://www.luogu.com.cn/problem/P5055) 可持久化文艺平衡树 | Luogu level 6/7 (省选/NOI−) | Persistent implicit treap with lazy reverse and sum | Cloning on push-down is the key; count nodes before choosing the pool size. |
| Luogu [P2042](https://www.luogu.com.cn/problem/P2042) [NOI2005] 维护数列 | Luogu level 6/7 (省选/NOI−) | Sequence treap with insert, delete, assign, reverse, and maximum subarray sum | Store prefix, suffix, and best segment values, and swap prefix with suffix on reverse. |
| Codeforces [702F](https://codeforces.com/problemset/problem/702/F) T-Shirts | CF 2800 | Treap of budgets with split by threshold, lazy subtract, and merging overlaps | Think of the people as a set ordered by remaining budget, and look for a threshold that splits it. |

> [!WARNING]
> The QOJ problem above, `16790` "Bad Treap" (2019 ICPC Northwestern Russia Regional), comes from a search summary only. I could not open the page, so the ID, title, and difficulty are unconfirmed. Open the link and confirm before you rely on it.

Overlap check (run 2026-12-17): the intersection of the Section 6 Codeforces IDs {863D, 899F, 38G, 702F} with `solved_problem_ids` is empty (`[]`).

## 7. Primary Source Citations

- OI Wiki, Treap: https://oi-wiki.org/ds/treap/ (reached through search summaries, not fetched).
- OI Wiki related pages, unverified paths: https://oi-wiki.org/ds/bst/, https://oi-wiki.org/ds/persistent/, https://oi-wiki.org/ds/splay/.
- 董炜隽, 《浅谈Splay与Treap的性质及其应用》, IOI 2018 national candidate team paper collection (2018). Author, year, and title come from a search summary. I did not open the paper.
- 杨思雨, 《伸展树的基本操作与应用》, 2004. The relevance to implicit sequence maintenance comes from a search summary.
- Aragon and Seidel, "Randomized Search Trees", FOCS 1989 and Algorithmica 1996 (cited from memory).
- 范浩强's winter camp talk on non-rotating treaps (WC2012); the exact title is unverified, so I cite the author and event only.
- Codeforces: https://codeforces.com/problemset/problem/863/D, https://codeforces.com/problemset/problem/899/F, https://codeforces.com/problemset/problem/38/G, https://codeforces.com/problemset/problem/702/F.
- Luogu: https://www.luogu.com.cn/problem/P3369, https://www.luogu.com.cn/problem/P3391, https://www.luogu.com.cn/problem/P6136, https://www.luogu.com.cn/problem/P3835, https://www.luogu.com.cn/problem/P5055, https://www.luogu.com.cn/problem/P2042.
- QOJ: https://qoj.ac/problem/16790 (from a search summary, unconfirmed).
- Supplementary: https://usaco.guide/adv/treaps and https://cp-algorithms.com/data_structures/treap.html (the second is unverified).
