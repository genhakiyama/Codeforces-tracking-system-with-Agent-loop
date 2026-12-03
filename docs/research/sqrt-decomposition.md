# Primary Source Research Notes: Sqrt Decomposition (分块 / 根号分治 / 莫队)

- **Compiled (UTC):** 2026-12-03
- **Target Topic:** Sqrt Decomposition (`sqrt decomposition` / 分块思想 / 块状数组 / 根号分治 / 莫队算法 / 块状链表 / Sqrt Tree)
- **Account Calibration:** `Raiden_Shougun` (Rating 1764, Expert; Recommended Practice Band 1800–2000; Preferred Language `C++23`; dominant non-AC verdicts: `WRONG_ANSWER` 52/126, `RUNTIME_ERROR` 4/126, `TIME_LIMIT_EXCEEDED` 4/126; already-solved sqrt problem `455D` explicitly excluded from recommendations)
- **Source Priority Order (`SPEC.md` §2.3):**
  1. OI Wiki (`https://oi-wiki.org/`)
  2. Chinese National Team Papers (国家集训队论文 / NOI & IOI China National Team Papers)
  3. Official Codeforces API & Editorials (`https://codeforces.com/apiHelp`, `https://codeforces.com/problemset`)
  4. International Cross-Checks (CP-Algorithms, USACO Guide)

---

## 1. OI Wiki Primary Sources (`https://oi-wiki.org/`)

### 1.1 Sqrt Decomposition & Block Arrays (分块思想 / 块状数组) — `https://oi-wiki.org/ds/decompose/`

*(Also indexed under `https://oi-wiki.org/ds/block-array/` and `https://oi-wiki.org/ds/`.)*

#### A. Canonical Definition & Complexity Balancing

- **Core Idea:** Partition a sequence of length $n$ into $`\lceil n / B \rceil`$ contiguous blocks of size $B$ (typically $`B \approx \sqrt{n}`$). Each index $`i \in [0, n-1]`$ belongs to block $`\text{bel}[i] = \lfloor i / B \rfloor`$, with block $b$ covering $`[L_b, R_b] = [bB, \min(n-1, (b+1)B - 1)]`$.
- **Two-Part Query/Update Decomposition:** Any interval $[l, r]$ decomposes into:
  1. At most **2 partial (boundary) blocks** (散块), each containing $< B$ elements, handled element-by-element (or via local rebuild).
  2. At most $`\lfloor n / B \rfloor`$ **complete (interior) blocks** (整块), handled in $O(1)$ per block via block-level aggregates and lazy tags.
- **Exact Cost Balance (General Block Size $B$):**
  - If a partial block costs $`O(B \cdot f_1)`$ and each complete block costs $`O(f_2)`$, one operation costs:

    ```math
    T(B) = O\!\left(B \cdot f_1 + \frac{n}{B} \cdot f_2\right)
    ```

  - By AM-GM, the optimum is $`B^* = \sqrt{\frac{n \cdot f_2}{f_1}}`$, yielding $`T(B^*) = O(\sqrt{n \cdot f_1 f_2})`$.
  - **Example (Range Add + Range Count $< x$):** Maintaining a sorted copy of each block gives $`f_1 = \log B`$ (or $O(B)$ merge-sort rebuild of two sorted halves in $O(B)$ without an extra $`\log B`$!) for updates and $`f_2 = \log B`$ (binary search per full block) for queries. Optimal $`B = \sqrt{n \log n}`$ gives $`O(\sqrt{n \log n})`$ per query/update.
- **Why Sqrt Decomposition Succeeds Where Segment Trees Fail:**
  - Segment trees require an **associative monoid** (and distributive endomorphisms for lazy tags) to merge two child intervals in $O(1)$.
  - Block decomposition only requires maintaining information across *contiguous full blocks* plus brute-forcing $O(B)$ boundary elements — allowing **non-mergable** queries such as **online range mode (区间众数)**, **block-sorted order statistics**, and **block-exit jump pointers**.

#### B. Sqrt Balancing (根号平衡) — Asymmetric $`O(1) / O(\sqrt{n})`$ Trade-offs

- **Definition:** When an algorithm performs $U$ updates and $Q$ queries with $`U \gg Q`$ or $`Q \gg U`$ (such as inside Mo's algorithm where pointer moves happen $`O(n\sqrt{m})`$ times but queries happen only $O(m)$ times), choose a block structure that pushes the $`\sqrt{n}`$ factor onto the rarer operation:
  - $O(1)$ **Point Update / $`O(\sqrt{n})`$ Prefix/Range Query (Value-Range Blocking / 值域分块):** Maintain element count `cnt[v]` and block count `bcnt[v / B]`. Point update increments both in $O(1)$. Finding the $k$-th smallest element or range sum over values scans $`\le \lceil V/B \rceil`$ blocks and $`\le B`$ elements inside the target block in $`O(\sqrt{V})`$.
  - $`O(\sqrt{n})`$ **Point Update / $O(1)$ Prefix/Range Query:** Maintain prefix sums within each block and prefix sums across blocks. Updating index $i$ updates $O(B)$ suffix entries in block $`\text{bel}[i]`$ and $O(n/B)$ block prefix sums; querying a prefix sum reads two array entries in $O(1)$.
- **Canonical Application:** Combining Mo's algorithm ($`O(n\sqrt{m})`$ updates, $O(m)$ queries) with $O(1)$-update / $`O(\sqrt{n})`$-query value-range blocking eliminates the $`\log n`$ factor of a Fenwick/segment tree, reducing $`O(n\sqrt{m}\log n)`$ to $`O(n\sqrt{m} + m\sqrt{n})`$.

#### C. Operation Batching / Sqrt Decomposition on Time (定期重构 / 对操作分块)

- **Mechanism:** Divide the stream of $q$ operations into batches of size $`B \approx \sqrt{q}`$.
  - Maintain a **static global structure** (built in $`O(T_{\text{build}})`$) reflecting all committed updates before the current batch.
  - Keep the $`\le B`$ updates inside the current batch in a small buffer.
  - For each query, combine the static structure's answer with brute-force checks against all $`\le B`$ buffered updates ($`O(B \cdot T_{\text{check}})`$).
  - Once the buffer reaches size $B$, rebuild the global structure from scratch and clear the buffer.
- **Total Complexity:**

  ```math
  O\!\left(\frac{q}{B} \cdot T_{\text{build}} + q \cdot B \cdot T_{\text{check}}\right) \implies B^* = \sqrt{\frac{T_{\text{build}}}{T_{\text{check}}}}
  ```

- **Classic Tree Example (CF 342E — Xenia and Tree):** `T_build = O(n)` (multi-source BFS from all red nodes), `T_check = O(\log n)` (LCA distance via binary lifting, or $O(1)$ via Euler tour + Sparse Table RMQ). Choosing $`B = \sqrt{q}`$ with $O(1)$ LCA gives $`O((n + q)\sqrt{q})`$.

---

### 1.2 Block Linked List (块状链表) — `https://oi-wiki.org/ds/block-list/`

- **Definition:** A doubly/singly linked list where each node stores a fixed-capacity array (chunk) of size $`\Theta(\sqrt{n})`$. Combines $O(1)$ structural splicing of linked lists with contiguous memory locality of arrays.
- **Invariants & Maintenance:**
  - Target block size $`B = \Theta(\sqrt{n})`$.
  - **Split (`split(node, pos)`):** When a block's size exceeds $2B$ after insertion, split it into two blocks of size $`\approx B`$ in $O(B)$.
  - **Merge (`maintain()`):** Whenever two adjacent blocks satisfy `size(u) + size(v) <= B`, merge them in $O(B)$ to prevent fragmentation into $`\Theta(n)`$ tiny blocks.
- **Complexity:** Positional lookup, range insertion, range deletion, and range substring extraction all run in $`O(\sqrt{n})`$ amortized time (and $`O(\sqrt{n})`$ worst-case per operation if split/merge are performed eagerly).

---

### 1.3 Sqrt Tree (根号树) — `https://oi-wiki.org/ds/sqrt-tree/`

- **Definition:** A recursive block decomposition structure for any **associative semigroup** operation $`\oplus`$ (no idempotency or invertibility required — works for matrix multiplication, range product mod $M$, min/max, etc.).
- **Construction:**
  - Divide array of size $n$ into blocks of size $`B = \lceil \sqrt{n} \rceil`$.
  - Precompute for every block: `prefix[i]` (product from block start to $i$) and `suffix[i]` (product from $i$ to block end) in $O(n)$.
  - Precompute `between[b1][b2]` (product of complete blocks $`b_1 \dots b_2`$) in $`O((\sqrt{n})^2) = O(n)`$ (or $O(n)$ via a second-level index array of size $`\sqrt{n}`$ when supporting updates).
  - Recurse inside each block of size $`\sqrt{n}`$ to handle queries where $l$ and $r$ lie in the **same block**.
- **Complexity:**
  - **Recursion depth:** $`T(n) = \sqrt{n} \cdot T(\sqrt{n}) + O(n) \implies O(n \log \log n)`$ build time and $`O(n \log \log n)`$ memory.
  - **Static Range Query:** By padding $n$ to a power of $2$, the highest layer where $l$ and $r$ fall in different blocks is found in $O(1)$ using `std::bit_width(l ^ r)` (or `__builtin_clz`), so any range query `[l, r]` is answered in $O(1)$ (at most 2 semigroup merges: `suffix[l] ⊕ between[bl+1][br-1] ⊕ prefix[r]`).
  - **Point Update:** Rebuilding the affected block + `between` table takes $`O(\sqrt{n})`$ (using an index Sqrt Tree on the $`\sqrt{n}`$ block aggregates).

---

### 1.4 Mo's Algorithm Family (莫队算法) — `https://oi-wiki.org/misc/mo-algo/`

1. **Ordinary Mo's Algorithm (普通莫队) — `https://oi-wiki.org/misc/mo-algo-intro/`**
   - **Preconditions:** Offline range queries $`[l_i, r_i]`$ with no modifications, where state transition from $[l, r]$ to $`[l \pm 1, r]`$ or $`[l, r \pm 1]`$ takes $O(1)$ (or $O(f)$).
   - **Block Size Proof:** Let $n$ be array length, $m$ be query count, and block size be $B$.
     - Queries are sorted by $`(\lfloor l_i / B \rfloor,\ r_i)`$.
     - Within each block of $l$, $r$ moves monotonically at most $n$ times across all queries in that block; over $`\lceil n / B \rceil`$ blocks, total $r$-pointer moves $`\le \frac{n^2}{B}`$.
     - Between consecutive queries in the same block, $l$ moves at most $B$; crossing into the next block moves $l$ at most $2B$. Total $l$-pointer moves $`\le mB + n`$.
     - Total moves: $`O\!\left(\frac{n^2}{B} + mB\right)`$. Minimized at $`B^* = \frac{n}{\sqrt{m}}`$ (clamped to $`\ge 1`$), giving $`O(n\sqrt{m})`$ total pointer moves!
     - *(Pitfall guardrail: using $`B = \sqrt{n}`$ instead of $`B = n/\sqrt{m}`$ degrades performance when $n$ and $m$ differ significantly, e.g., $`n = 10^5, m = 10^6`$.)*
   - **Odd-Even Parity Sort Optimization (奇偶性排序):** Sort queries in odd blocks by $r$ ascending and even blocks by $r$ descending. When transitioning from block $b$ to $b+1$, the $r$-pointer sweeps back instead of resetting across the entire array — cutting $r$-pointer movement and practical runtime by **~30–50%**.
   - **Hilbert Curve Ordering:** Sorting queries by the 2D Hilbert curve order of $(l, r)$ achieves $`O(n\sqrt{m})`$ with even smaller constant factor on clustered/adversarial query distributions.
   - **Critical Pointer Update Order:** Always **expand** `[curL, curR]` *before* **shrinking** it:

     ```cpp
     while (curL > q.l) add(--curL);
     while (curR < q.r) add(++curR);
     while (curL < q.l) del(curL++);
     while (curR > q.r) del(curR--);
     ```

     Shrinking before expanding can transiently produce `curL > curR + 1`, corrupting frequency arrays (e.g., negative counts) and causing `WRONG_ANSWER` or `RUNTIME_ERROR`.

2. **Mo's Algorithm with Point Updates (带修改莫队 / 3D Mo's) — `https://oi-wiki.org/misc/mo-algo-with-update/`**
   - **State:** Augment each query with timestamp $`t_i`$ (number of point updates preceding query $i$): $`(l_i, r_i, t_i)`$.
   - **Sorting:** Sort by $`(\lfloor l / B \rfloor,\ \lfloor r / B \rfloor,\ t)`$.
   - **Complexity Derivation:** With $n$ elements, $q$ queries, and $c$ updates:
     - $l$-moves: $O(qB)$; $r$-moves: $`O(qB + \frac{n^2}{B})`$; $t$-moves: $`O\!\left(\frac{n^2 c}{B^2}\right)`$.
     - Balancing $`qB = \frac{n^2 c}{B^2}`$ gives $`B^* = (n^2 c / q)^{1/3}`$ (when $`n \approx q \approx c`$, $`B^* = n^{2/3}`$), yielding $`O(n^{5/3})`$ total moves.

3. **Rollback Mo's Algorithm (回滚莫队 / 不删除莫队) — `https://oi-wiki.org/misc/mo-algo-rollback/`**
   - **Use Case:** When `add(x)` is $O(1)$ (e.g., updating a max frequency or max distance between equal values) but `del(x)` cannot be done in $O(1)$ without a heap/set.
   - **Algorithm:**
     - Queries inside a single block ($`r - l \le B`$): answer by brute force in $O(B)$ and clear.
     - Group remaining queries by $`\text{bel}[l]`$ and sort strictly by $r$ ascending (no parity flip!).
     - Initialize `curR = R_b` (right boundary of block $b$) and `curL = R_b + 1`.
     - As $r$ increases monotonically, expand `curR` permanently using `add`.
     - Save snapshot of answer; temporarily move `curL` left to `q.l` using `add`; record answer; then **rollback** `curL` back to `R_b + 1` (undoing counts and restoring the saved answer snapshot).
   - **Complexity:** $`O(n\sqrt{m})`$ with zero `del` calls.

4. **Tree Mo's Algorithm (树上莫队) — `https://oi-wiki.org/misc/mo-algo-tree/`**
   - **Euler Bracket Tour (括号序):** Record each node $u$ twice during DFS: entry `in[u]` and exit `out[u]` (array of length $2n$).
   - **Path Mapping for $(u, v)$ with `in[u] <= in[v]`:**
     - If $`u = \text{LCA}(u, v)`$: query interval `[in[u], in[v]]`.
     - Otherwise: query interval `[out[u], in[v]]`, and **separately toggle** $`\text{LCA}(u, v)`$ before reading the answer (then toggle it back).
   - **Parity Toggle Trick:** Maintain `vis[u]`. Nodes visited twice in the interval belong to off-path subtrees and cancel out; nodes visited once lie strictly on the simple path $`u \leadsto v`$.

5. **Secondary Offline Mo's Algorithm (莫队二次离线) — `https://oi-wiki.org/misc/mo-algo-secondary-offline/`**
   - **Problem:** When each pointer move $x$ queries its contribution $f(x, [l, r])$ against the current range in $O(k)$, naive Mo's costs $`O(n\sqrt{m} \cdot k)`$.
   - **Reduction:** If $f(x, [l, r]) = f(x, [1, r]) - f(x, [1, l-1])$ (prefix-differentiable), moving $`r \to r'`$ contributes $`\sum_{x=r+1}^{r'} f(x, [1, x-1]) - \sum_{x=r+1}^{r'} f(x, [1, l-1])`$.
     - The first sum depends only on $x$ and is precomputed in $`O(n \cdot k)`$.
     - The second sum attaches a single offline range task `[r+1, r']` to prefix `l-1` (only $O(m)$ attached tasks total, $O(m)$ memory!).
     - Sweep prefix $`1 \dots n`$ once: perform $O(n)$ updates (cost $`O(n \cdot k)`$) and $`O(n\sqrt{m})`$ $O(1)$ queries (via sqrt-balanced array/table).
   - **Total Complexity:** Drops from $`O(n\sqrt{m} \cdot k)`$ to $`O(n\sqrt{m} + n \cdot k)`$ in $O(n + m)$ space.

### 1.5 Tree Block Decomposition (树分块) — `https://oi-wiki.org/ds/tree-decompose/`

- **Royal Federation Algorithm (王室联邦分块, SCOI 2005 / BZOJ 1086):** DFS maintaining a stack of unassigned vertices. For each child $v$ of $u$, recurse; once the stack grows by $`\ge B`$ since before visiting $v$, pop those vertices into a new block with **provincial capital (省会)** $u$. Remaining stack vertices at root merge into the last block.
  - **Guaranteed Invariants:** Every block has size in $[B, 3B]$, and every block together with its capital forms a connected subtree of diameter $`\le 3B`$ (each vertex in the block has a path to its capital lying entirely inside the block $`\cup \{\text{capital}\}`$).

---

## 2. Chinese National Team Papers (国家集训队论文 / NOI & IOI China Papers)

### 2.1 王悦同 (2014), 《根号算法——不只是分块》

- **Venue:** 2014年全国青少年信息学奥林匹克（NOI）国家集训队论文 (Author: Wang Yuetong, Nanjing Foreign Language School / Tsinghua University).
- **Key Theoretical Insights & Framework:**
  - Refutes the misconception that "sqrt algorithms = sequence blocking." Formulates **Sqrt Balancing / Heavy-Light Threshold Decomposition (根号分治)** as a universal complexity-balancing principle across sequences, graphs, strings, and number theory.
  - **Canonical Threshold Taxonomy:**
    1. **Step-size / Modulus threshold ($`d \le B`$ vs $d > B$):** Precompute/maintain answers for small steps/moduli $`\le B`$ in $O(nB)$; simulate large steps $> B$ directly in $O(n/B)$ per query (e.g., CF 1207F, CF 797E, CF 103D, CF 1921F, CF 1580C).
    2. **Graph degree threshold (Heavy vertices $`\deg(u) > \sqrt{m}`$ vs Light vertices $`\deg(u) \le \sqrt{m}`$):** At most $`2m / \sqrt{m} = 2\sqrt{m}`$ heavy vertices exist. Direct edges from lower-degree to higher-degree (breaking ties by ID) so every vertex has out-degree $`\le \sqrt{2m}`$ — immediately yielding $`O(m\sqrt{m})`$ triangle counting (三元环计数) and dynamic neighbor queries (CF 398D).
    3. **Sum-of-sizes / Frequency threshold ($`\sum |S_i| = N`$):** At most $`\sqrt{N}`$ distinct sets/strings/values can have size/frequency $`> \sqrt{N}`$. Pair heavy objects with everything in $`O(N\sqrt{N})`$; process light objects by brute-force pairwise/bucket inspection (e.g., CF 1446D2, string length sets).
    4. **Time-axis threshold (Operation Batching):** Buffer $`\le B`$ updates and periodically rebuild global state.

### 2.2 徐明宽 (2017), 《非常规大小分块算法初探》

- **Venue:** 2017年IOI中国国家候选队论文集 (CTSC 2017) (Author: Xu Mingkuan).
- **Key Theoretical Insights:**
  - **Non-Standard Block Sizes ($`B \ne \sqrt{n}`$):** Shows that fixing $`B = \sqrt{n}`$ is often strictly suboptimal when preprocessing, update, query, or word-level bit-parallel operations have asymmetric costs.
  - **Generalized Balance:** For cost $`A \cdot B^\alpha + C \cdot (n / B)^\beta`$, the optimal block size is $`B^* = \Theta\!\left((C n^\beta / A)^{1/(\alpha + \beta)}\right)`$ (e.g., $`B = n^{2/3}`$ in 3D Mo's; $`B = \sqrt{n \log n}`$ when full blocks incur a $`\log n`$ binary search; $`B = \frac{1}{2}\log_2 n`$ in Four Russians / $`\pm 1`$ RMQ micro-blocks).
  - **Multi-Level Blocking & Constant-Factor Tuning:** Demonstrates cache-friendly power-of-two block sizes and micro-block lookup tables that bridge theoretical $O(1)$ queries with practical contest speed.

### 2.3 苏煜 (2008/2009), 《对块状链表的一点研究》

- **Venue:** 2008年信息学国家集训队论文 (circulated 2009) (Author: Su Yu, High School Affiliated to Shanxi University).
- **Key Theoretical Insights:**
  - Systematic formalization of **Block Linked List (块状链表)** as a practical, low-constant alternative to balanced BSTs (Splay/Treap) for dynamic sequence editing (NOI 2003 *Editor*).
  - Proves that maintaining block sizes within $[B/2, 2B]$ via eager split ($> 2B$) and adjacent merge ($`\text{sz}_u + \text{sz}_v \le B`$) guarantees at most $2n/B$ blocks and $`O(\sqrt{n})`$ worst-case time for locate, insert, delete, and substring extraction.

### 2.4 罗剑桥 (2013), 《浅谈分块思想在一类数据处理问题中的应用》 & 王子昱 (2013), 《分块方法的应用》

- **Venue:** 2013年NOI国家集训队论文 (Authors: Luo Jianqiao; Wang Ziyu).
- **Key Theoretical Insights:**
  - **Online Range Mode Theorem (`[Violet] 蒲公英`, Luogu P4168):**
    - *Lemma:* For any query $[l, r]$ spanning full blocks $`[b_l, b_r]`$, the mode of $[l, r]$ MUST belong to the set $`\{\text{mode}(b_l, b_r)\} \cup \{a_i : i \text{ in partial blocks of } [l, r]\}`$.
    - *Proof:* Any value $v$ absent from both partial blocks has the exact same frequency in $[l, r]$ as in the full-block span $`[b_l, b_r]`$, so it cannot strictly beat $`\text{mode}(b_l, b_r)`$ (nor tie with a smaller value).
    - *Complexity:* Precomputing full-block pair modes $f[i][j]$ and block-prefix frequencies (or sorted position lists per value) answers online range mode queries in $`O(\sqrt{n})`$ time and $O(n)$ space (using position-list binary/pointer scanning from `mode_cnt` upward, achieving $`O(n\sqrt{n})`$ time and $O(n)$ space!).
  - **Value-Range Blocking (值域分块):** Balancing $O(1)$ updates against $`O(\sqrt{V})`$ queries.

### 2.5 许昊然 (2013), 《浅谈数据结构题的几个非经典解法》

- **Venue:** 2013年NOI国家集训队论文 (Author: Xu Haoran / Claris).
- **Key Theoretical Insights:**
  - Contrasts **sqrt-on-time periodic rebuilding (定期重构)** with **binary grouping (二进制分组)**, **parallel binary search (整体二分)**, and **CDQ divide-and-conquer (CDQ分治)** — clarifying when $`O(n\sqrt{n})`$ sqrt-on-time is strictly simpler or necessary (e.g., forced-online queries where CDQ/offline fails, or non-decomposable queries where binary grouping cannot merge answers).

### 2.6 莫涛 (2010), 国家集训队作业《小Z的袜子》 & lxl (2018), 二次离线莫队

- **Origin of Mo's Algorithm (莫涛, 2010年NOI国家集训队, BZOJ 2038 / Luogu P1494):** Introduced offline block-sorted two-pointer queries and established the **Manhattan Minimum Spanning Tree (曼哈顿距离最小生成树)** geometric equivalence: treating queries as points $`(l_i, r_i) \in [1, n]^2`$, the total pointer movement equals the Manhattan tour length, proving the $`\Theta(n\sqrt{m})`$ bound.
- **Secondary Offline Mo's Algorithm (lxl, 2018, Ynoi / 第十四分块, Luogu P4887):** Decouples $O(k)$ contribution evaluation from $`O(n\sqrt{m})`$ pointer transitions into $`O(n\sqrt{m} + n \cdot k)`$ time and $O(n + m)$ memory.

---

## 3. Official Codeforces Problem Metadata & Verification

All candidate problems below were cross-verified against `data/cf_profile.json` (`solved_problem_ids` — 61 solved problems).
- **Explicitly Excluded (Already Solved):** `455D` (*Sereja and Fun*, classic deque-per-block sqrt decomposition).
- **Zero-Overlap Verification:** None of the 15 problems below appear in `solved_problem_ids`.

| Tier | Problem ID & URL | Name | Verified Rating | Canonical CF Tags | Specific Sqrt Variant / Sub-Technique |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **Foundational** | [1198B](https://codeforces.com/problemset/problem/1198/B) *(Div. 2: 1199D)* | Welfare State | 1600 | `binary search`, `data structures`, `implementation` | Block lazy-max warm-up (vs suffix-max baseline) |
| **Core Target (1800–2000)** | [220B](https://codeforces.com/problemset/problem/220/B) | Little Elephant and Array | 1800 | `constructive algorithms`, `data structures` | Introductory Mo's algorithm (frequency counting with $`a_i \le n`$ filter) |
| **Core Target (1800–2000)** | [1921F](https://codeforces.com/problemset/problem/1921/F) | Sum of Progression | 1900 | `brute force`, `data structures`, `dp`, `implementation`, `math` | Step-size sqrt decomposition ($`d \le B`$ weighted prefix sums vs $d > B$ brute force) |
| **Core Target (1800–2000)** | [797E](https://codeforces.com/problemset/problem/797/E) | Array Queries | 2000 | `brute force`, `data structures`, `dp` | Step-threshold sqrt decomposition ($`k \le B`$ backward DP vs $k > B$ direct jump simulation) |
| **Core / Upper-Target** | [103D](https://codeforces.com/problemset/problem/103/D) | Time to Raid Cowavans | 2100 | `brute force`, `data structures`, `sortings` | Offline step-size sqrt decomposition with $O(n)$ memory (group small $b$ queries to avoid $`O(n\sqrt{n})`$ MLE!) |
| **Core / Upper-Target** | [1207F](https://codeforces.com/problemset/problem/1207/F) | Remainder Problem | 2100 | `brute force`, `data structures`, `implementation` | Dynamic modulo-threshold sqrt decomposition ($`x \le B`$ 2D table vs $x > B$ direct step scan) |
| **Core / Upper-Target** | [1790F](https://codeforces.com/problemset/problem/1790/F) | Timofey and Black-White Tree | 2100 | `brute force`, `dfs and similar`, `divide and conquer`, `graphs`, `greedy`, `shortest paths`, `trees` | Sqrt-on-time batching / pruned BFS distance updates on trees |
| **Stretch** | [86D](https://codeforces.com/problemset/problem/86/D) | Powerful array | 2200 | `data structures`, `implementation`, `math`, `two pointers` | Canonical Mo's algorithm ($`\sum c_x^2 \cdot x`$, `long long` overflow & odd-even parity sort) |
| **Stretch** | [617E](https://codeforces.com/problemset/problem/617/E) | XOR and Favorite Number | 2200 | `data structures` | Mo's algorithm on prefix XOR array ($[l-1, r]$ indexing trap!) |
| **Stretch** | [1580C](https://codeforces.com/problemset/problem/1580/C) | Train Maintenance | 2200 | `brute force`, `data structures`, `implementation` | Periodic-cycle sqrt decomposition ($`x+y \le B`$ modular bucket vs $x+y > B$ difference array) |
| **Stretch** | [342E](https://codeforces.com/problemset/problem/342/E) | Xenia and Tree | 2400 | `data structures`, `dfs and similar`, `divide and conquer`, `trees` | Sqrt decomposition on time (batching $`\sqrt{q}`$ red updates + multi-source BFS + LCA) |
| **Stretch** | [375D](https://codeforces.com/problemset/problem/375/D) | Tree and Queries | 2400 | `data structures`, `dfs and similar`, `trees` | Subtree Euler-tour Mo's algorithm + $O(1)$ frequency-of-frequency maintenance |
| **Stretch** | [551E](https://codeforces.com/problemset/problem/551/E) | GukiZ and GukiZiana | 2500 | `binary search`, `data structures`, `implementation` | Block array with sorted blocks + lazy addition + binary search for leftmost/rightmost $y$ |
| **Stretch** | [940F](https://codeforces.com/problemset/problem/940/F) | Machine Learning | 2600 | `brute force`, `data structures` | 3D Mo's algorithm with point updates ($`B = n^{2/3}`$, $`O(n^{5/3})`$) + MEX bound $`\le \sqrt{2n}`$ |
| **Stretch** | [13E](https://codeforces.com/problemset/problem/13/E) | Holes | 2700 | `data structures`, `dsu` | Block jump pointers (`next_out[i]`, `steps[i]`, `last[i]`) with $`O(\sqrt{n})`$ single-block rebuild |
| **Stretch (Olympiad)** | [1446D2](https://codeforces.com/problemset/problem/1446/D2) | Frequency Problem (Hard Version) | 3000 | `data structures`, `greedy`, `two pointers` | Heavy/light frequency threshold ($`\text{freq} > \sqrt{n}`$ vs $`\le \sqrt{n}`$ sliding window) |

---

## 4. International Cross-Checks

### 4.1 CP-Algorithms (`https://cp-algorithms.com/`)

- **`https://cp-algorithms.com/data_structures/sqrt_decomposition.html`** — Cross-verifies block array range-sum mechanics, division-free block boundary loops (avoiding expensive `%` and `/` inside hot inner loops by computing `c_l = l / B`, `c_r = r / B` once), and Mo's algorithm with odd-even sorting.
- **`https://cp-algorithms.com/data_structures/sqrt_tree.html`** — Cross-verifies Sqrt Tree $`O(n \log \log n)`$ build, $O(1)$ static query via power-of-two bit-width layer lookup, and $`O(\sqrt{n})`$ point update via an index Sqrt Tree.

### 4.2 USACO Guide (`https://usaco.guide/`)

- **`https://usaco.guide/plat/sqrt`** — Cross-verifies the three main Platinum-level pillars of sqrt decomposition: (1) Block Decomposition on Arrays, (2) Sqrt Decomposition on Queries / Operations Batching (using CF 342E as the canonical example), and (3) Mo's Algorithm (including odd-even sorting and Hilbert curve ordering).

---

## 5. Key Implementation Pitfalls & Guardrails (Tailored to `WRONG_ANSWER` / `RUNTIME_ERROR` / `TLE`)

1. **Same-Block Edge Case (`bel[l] == bel[r]`):** In block arrays, always branch on `if (bl == br)` and run a single loop `for (int i = l; i <= r; ++i)` — otherwise left-partial and right-partial loops double-count or double-update indices in `[l, r]`.
2. **Mo's Pointer Order (`expand` before `shrink`):** Always execute `curL > q.l` and `curR < q.r` *before* `curL < q.l` and `curR > q.r` to guarantee `curL <= curR + 1` at all times.
3. **Prefix-XOR Off-by-One (CF 617E):** Subarray $[l, r]$ has XOR $`P_r \oplus P_{l-1}`$, so Mo's queries run on $[l-1, r]$ — initialize `curL = 0, curR = -1` (or `1, 0`) and watch array bounds at index `0`.
4. **Memory Limit Trap ($`O(n\sqrt{n})`$ 2D DP tables, e.g., CF 103D):** Storing a $`n \times \sqrt{n}`$ `int64_t` table for $`n = 3 \times 10^5`$ uses $`\sim 1.3\text{ GB}`$ (MLE!). Process small-step queries **offline grouped by step size** $b$ to reduce memory to $O(n)$.
5. **Block Size Calibration & Integer Division Overhead:**
   - Avoid `i / B` inside inner loops; precompute `bel[i]`, `L[b]`, `R[b]` or use a compile-time constant `constexpr int B = ...` (especially power-of-two `B = 256` or `512` when applicable).
   - For Mo's algorithm, use $`B = \max(1, \lfloor n / \sqrt{m} \rfloor)`$ rather than $`\sqrt{n}`$; for 3D Mo's, use $`B = \max(1, \lfloor n^{2/3} \rfloor)`$.
6. **64-bit Overflow (`WRONG_ANSWER`):** Frequency-squared sums (`cnt[x] * cnt[x] * x` in CF 86D) and weighted arithmetic progressions (`k * a[i]` in CF 1921F) overflow 32-bit `int`; use `int64_t` (`long long`) everywhere in accumulators.
