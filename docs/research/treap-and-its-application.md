# Research Notes: Treap and Its Application

- **Date compiled:** 2026-12-17
- **Target topic:** Treap (rotating Treap, FHQ / non-rotating Treap, implicit Treap, persistent Treap)
- **Source priority (`SPEC.md` §2.3):** OI Wiki, Chinese National Team papers, Codeforces / Luogu / QOJ, then international cross-checks.
- **Verification caveat:** this run had no direct network fetch (only a search tool), so each claim below is marked **[verified-by-search]** (search summary attributed to the named source) or **[unverified]** (must be re-checked on the primary page before use in a report).

---

## 1. OI Wiki (primary)

### 1.1 Pages

| Page | URL | Role |
| --- | --- | --- |
| Treap | https://oi-wiki.org/ds/treap/ | Canonical definition, rotating Treap, FHQ Treap, complexity |
| Balanced tree overview | https://oi-wiki.org/ds/bst/ | Context of BST variants |
| Persistent data structures | https://oi-wiki.org/ds/persistent/ | Path copying, persistent Treap |
| Splay | https://oi-wiki.org/ds/splay/ | Sibling structure to compare against |

Only the Treap page URL was surfaced by search; the other three are standard OI Wiki paths and are **[unverified]** until opened.

### 1.2 Claims **[verified-by-search, source: OI Wiki Treap page]**

- A Treap (树堆) is a weakly balanced BST whose nodes carry a key `val` (BST order) and a random `priority` (heap order). Random priorities make the shape equal to a BST built by inserting keys in random order.
- Rotating Treap keeps heap order with left/right rotations after insertion and deletion.
- FHQ Treap (无旋 Treap, by 范浩强) uses only two primitives:
  - `split` by value or by size, splitting one tree into two.
  - `merge` of two trees where every key of the left is less than every key of the right; the root with the higher (or lower) priority becomes the root.
- Insert is `split`, then `merge(merge(A, X), B)`. Delete is a three-way split, dropping the middle node's root, then merging back.
- Expected complexity of find, insert, delete, split and merge is $`O(\log n)`$.
- Because `split` and `merge` are top-down, path copying gives a persistent Treap with $`O(\log n)`$ extra nodes per operation.
- Implicit (sequence) Treap uses subtree size as the implicit key; range reverse uses a lazy `rev` tag that must be pushed down before every `split` and `merge`.

### 1.3 Complexity argument (standard, to cite from OI Wiki / Seidel–Aragon)

For nodes ranked $`i < j`$ by key, node $`j`$ is an ancestor of node $`i`$ exactly when $`j`$ has the highest priority among the $`|i-j|+1`$ nodes with keys between them. Hence:

```math
\Pr[j \text{ is an ancestor of } i] = \frac{1}{|i-j|+1}
```

and the expected depth of node $`i`$ is a harmonic-sum bound:

```math
\mathbb{E}[\operatorname{depth}(i)] = \sum_{j \ne i} \frac{1}{|i-j|+1} \le 2 H_n - 2 = O(\log n)
```

This derivation is **[unverified against the OI Wiki page]**; the original source is Aragon and Seidel, "Randomized Search Trees" (FOCS 1989, Algorithmica 1996).

---

## 2. Chinese National Team Papers (国家集训队论文)

| Author | Year | Title | Relevance | Status |
| --- | --- | --- | --- | --- |
| 董炜隽 (Guangzhou No. 6 High School) | 2018 (IOI 2018 候选队论文集) | 《浅谈Splay与Treap的性质及其应用》 | Basic operations of Splay and Treap, finger search, weighted balanced trees | [verified-by-search] author, year and title; page and section not checked |
| 杨思雨 | 2004 | 《伸展树的基本操作与应用》 | Splay companion; sequence maintenance idea reused by implicit Treap | [verified-by-search] |

Related, not a Treap paper: 范浩强's WC2012 talk (《谈谈各种数据结构》 per search) introduced the FHQ non-rotating Treap in China. This is a winter-camp lecture, not a national-team paper, and its exact title is **[unverified]**.

No national-team paper devoted solely to the FHQ Treap was found. Do not cite one without confirmation.

---

## 3. Problem sets (Luogu / Codeforces)

### 3.1 Luogu templates **[verified-by-search]**

| Problem | Title | Technique |
| --- | --- | --- |
| P3369 | 【模板】普通平衡树 | Rank, k-th, predecessor and successor with Treap |
| P3391 | 【模板】文艺平衡树 | Implicit Treap with range reverse |
| P3835 | 【模板】可持久化平衡树 | Persistent FHQ Treap |
| P5055 | 【模板】可持久化文艺平衡树 | Persistent implicit Treap with lazy tags |
| P2042 | [NOI2005] 维护数列 | Sequence Treap with maximum subarray sum |

Luogu difficulty labels were not retrieved **[unverified]**.

### 3.2 Codeforces candidates

| Problem | Title | Use | In user's solved set? | Rating |
| --- | --- | --- | --- | --- |
| 899F | Letters Removing | Implicit Treap or Fenwick with deletion | No | [unverified] |
| 455D | Serega and Fun | Implicit Treap, cyclic shift of range | **Yes, exclude** | [unverified] |

Note: a search summary called 455D "Sereja and Brackets"; that is wrong (it is *Serega and Fun*). Confirm title, ratings and tags through `https://codeforces.com/apiHelp` (`problemset.problems`) before recommending. Candidates to look up: 702F (T-Shirts, persistent / lazy Treap), 899F. Neither 702F nor 899F appears in `solved_problem_ids` in `data/cf_profile.json`, but their metadata is unverified.

QOJ (`https://qoj.ac/`) was not queried.

---

## 4. International cross-checks (supplementary)

- USACO Guide covers Treap and implicit Treap with `split` and `merge` (https://usaco.guide/adv/treaps) **[verified-by-search, URL path unverified]**.
- CP-Algorithms Treap article (https://cp-algorithms.com/data_structures/treap.html) covers the same `split`, `merge` and implicit key design **[unverified]**.
- Original paper: Aragon and Seidel, "Randomized Search Trees" (1989 / 1996) **[from memory]**.

---

## 5. Pitfalls to mention in a report

- Push down lazy tags before `split` and `merge`; recompute `size` after every structural change.
- Use a good RNG, for example `std::mt19937_64`, not `rand()`.
- Persistent Treap with lazy tags needs node cloning on push-down, and memory grows as $`O(q \log n)`$.
- Duplicate keys: decide `split` as `<=` or `<` consistently.

---

## 6. Open items

1. Open OI Wiki Treap page and confirm each claim in §1.2 and §1.3.
2. Confirm paper page numbers and the 范浩强 talk title.
3. Pull ratings and tags from the Codeforces API for 899F and 702F, and Luogu difficulty for §3.1.

## 7. Additions (2026-12-17, second revision)

- Fetching OI Wiki, papers, QOJ, and the Codeforces API is not possible in this sandbox (no network), so page and section references remain **[unverified]**.
- QOJ 16790 "Bad Treap" (2019 ICPC Northwestern Russia Regional) and QOJ 10836 "Balanced Tree" (JSCPC 2022) came from a search summary **[unverified]**.
- Codeforces 863D (1800), 899F (2100), 702F (2800), 38G (2300) ratings came from a search summary **[unverified]**.
- Chernoff-style height bound: independence of the ancestor indicators is from memory **[unverified]**.
