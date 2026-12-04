# Ghi chú Nghiên cứu Nguồn Gốc: Toán học Chứng minh Độ phức tạp Thuật toán (算法复杂度证明的数学基础)

- **Biên soạn (UTC):** 2026-12-04
- **Chủ đề mục tiêu:** Toán học — Các công cụ toán học nền tảng để chứng minh độ phức tạp thuật toán (Phân tích tiệm cận / Hệ thức truy hồi & Định lý chính / Phân tích khấu hao & thế năng / Đếm tổ hợp & đánh giá bất đẳng thức / Tổng số học / Phân tích xác suất & kỳ vọng / Cận dưới lý thuyết thông tin)
- **Hiệu chỉnh theo tài khoản:** `Raiden_Shougun` (Rating 1764, Expert; Dải luyện tập khuyến nghị 1800–2000; Ngôn ngữ ưu tiên `C++23`; các verdict không đạt `AC` chiếm ưu thế: `WRONG_ANSWER` 52/126, `RUNTIME_ERROR` 4/126, `TIME_LIMIT_EXCEEDED` 4/126; các bài kinh điển về chứng minh độ phức tạp đã giải gồm `438D`, `455D`, `484B`, `526F`, `997E` được loại trừ hoàn toàn khỏi danh sách gợi ý)
- **Thứ tự ưu tiên nguồn (`SPEC.md` §2.3):**
  1. OI Wiki (`https://oi-wiki.org/`)
  2. Tuyển tập Luận văn Đội tuyển Quốc gia Trung Quốc (国家集训队论文 / NOI & IOI China National Team Papers)
  3. API & Editorial chính thức của Codeforces (`https://codeforces.com/apiHelp`, `https://codeforces.com/problemset`), Luogu (`https://www.luogu.com.cn/`), và QOJ (`https://qoj.ac/`)
  4. Đối chiếu nguồn quốc tế (CP-Algorithms, USACO Guide)

---

## 1. Nguồn gốc từ OI Wiki (`https://oi-wiki.org/`)

### 1.1 Ký hiệu tiệm cận & Các định lý về Hệ thức truy hồi (复杂度简介 / 渐近符号 / 主定理) — `https://oi-wiki.org/basic/complexity/`

#### A. Định nghĩa hình thức của các cận tiệm cận

Với các hàm không âm $f(n), g(n)$ xác định trên $`\mathbb{N}`$:

- **Big-O (Cận trên tiệm cận):** $f(n) = O(g(n))$ khi và chỉ khi $`\exists c > 0, n_0 \in \mathbb{N}`$ sao cho $`0 \le f(n) \le c \cdot g(n)`$ với mọi $`n \ge n_0`$. Tương đương, $`\limsup_{n \to \infty} \frac{f(n)}{g(n)} < \infty`$.
- **Big-Omega (Cận dưới tiệm cận):** $`f(n) = \Omega(g(n))`$ khi và chỉ khi $`\exists c > 0, n_0 \in \mathbb{N}`$ sao cho $`f(n) \ge c \cdot g(n) \ge 0`$ với mọi $`n \ge n_0`$.
- **Big-Theta (Cận chặt tiệm cận):** $`f(n) = \Theta(g(n))`$ khi và chỉ khi $`f(n) = O(g(n))`$ và $`f(n) = \Omega(g(n))`$.
- **Little-o / Little-omega (Cận tiệm cận ngặt):** $f(n) = o(g(n))$ khi và chỉ khi $`\lim_{n \to \infty} \frac{f(n)}{g(n)} = 0`$; $`f(n) = \omega(g(n))`$ khi và chỉ khi $`\lim_{n \to \infty} \frac{f(n)}{g(n)} = \infty`$.
- **Hệ bậc tăng trưởng quan trọng:**

```math
1 \prec \alpha(n) \prec \log^* n \prec \log\log n \prec \log n \prec \log^k n \prec n^\varepsilon \prec \sqrt{n} \prec n \prec n \log n \prec n^2 \prec 2^n \prec n! \prec n^n
```

#### B. Định lý chính (Master Theorem / 主定理)

Xét hệ thức truy hồi chia để trị có dạng:

```math
T(n) = a T\!\left(\frac{n}{b}\right) + f(n), \quad a \ge 1,\; b > 1
```

Đặt số mũ tới hạn là $`c_{\text{crit}} = \log_b a`$. So sánh $f(n)$ với $`n^{\log_b a}`$:

1. **Trường hợp 1 (Chi phí tập trung ở lá):** Nếu $`f(n) = O(n^{\log_b a - \varepsilon})`$ với hằng số $`\varepsilon > 0`$ nào đó, thì $`T(n) = \Theta(n^{\log_b a})`$.
2. **Trường hợp 2 (Cân bằng trên mọi tầng — Mở rộng đa logarit):** Nếu $`f(n) = \Theta(n^{\log_b a} \log^k n)`$ với hằng số $`k \ge 0`$ nào đó, thì:

```math
T(n) = \Theta\!\left(n^{\log_b a} \log^{k+1} n\right)
```

*(Với $k = -1$, $`T(n) = \Theta(n^{\log_b a} \log\log n)`$; với $k < -1$, $`T(n) = \Theta(n^{\log_b a})`$. Sai lầm thường gặp: Trường hợp 2 yêu cầu khoảng cách đa logarit, trong khi $`f(n) = \frac{n}{\log n}`$ với $a=2, b=2$ rơi vào trường hợp mở rộng $k = -1$, chứ không phải Trường hợp 1!)*
3. **Trường hợp 3 (Chi phí tập trung ở gốc):** Nếu $`f(n) = \Omega(n^{\log_b a + \varepsilon})`$ với hằng số $`\varepsilon > 0`$ nào đó **và** thỏa mãn **điều kiện chính quy (regularity condition)** $`a f(n/b) \le c f(n)`$ với hằng số $c < 1$ và $n$ đủ lớn, thì $`T(n) = \Theta(f(n))`$.

#### C. Định lý Akra–Bazzi (Akra-Bazzi 定理) — Hệ thức truy hồi chia không đều

Khi kích thước các bài toán con không bằng nhau (ví dụ: $`T(n) = T(n/3) + T(2n/3) + O(n)`$, hoặc thuật toán trung vị của các trung vị $`T(n) = T(n/5) + T(7n/10) + O(n)`$), Định lý chính (Master Theorem) không áp dụng được. Với:

```math
T(x) = g(x) + \sum_{i=1}^{k} a_i T(b_i x + h_i(x))
```

trong đó $`a_i > 0`$, $`0 < b_i < 1`$, $`|h_i(x)| = O(x / \log^2 x)`$, và $g(x)$ thỏa mãn điều kiện tăng trưởng đa thức, gọi $p$ là nghiệm thực duy nhất của phương trình:

```math
\sum_{i=1}^{k} a_i b_i^p = 1
```

Khi đó:

```math
T(x) = \Theta\!\left(x^p \left(1 + \int_1^x \frac{g(u)}{u^{p+1}}\,du\right)\right)
```

- **Ví dụ 1 (Median-of-Medians):** $`a_1 = a_2 = 1`$, $`b_1 = 1/5`$, $`b_2 = 7/10`$. Vì $`1/5 + 7/10 = 9/10 < 1`$, nghiệm duy nhất thỏa mãn $p < 1$. Với $`g(u) = \Theta(u)`$, ta có $`\int_1^x u^{-p}\,du = \Theta(x^{1-p})`$, suy ra $`T(x) = \Theta(x^p \cdot x^{1-p}) = \Theta(x)`$.
- **Ví dụ 2 (Quicksort chia lệch $1/3$ và $2/3$):** $`(1/3)^p + (2/3)^p = 1 \implies p = 1`$, do đó $`T(x) = \Theta(x (1 + \int_1^x \frac{u}{u^2}\,du)) = \Theta(x \log x)`$.

#### D. Phương pháp thế (代入法) & Đổi biến

- **Cạm bẫy khi quy nạp bằng phương pháp thế:** Khi chứng minh $`T(n) \le c n \log n`$ hoặc $`T(n) \le c n`$ bằng quy nạp, thường cần trừ đi một số hạng bậc thấp hơn để khép kín bước quy nạp (ví dụ: với $`T(n) = 2T(\lfloor n/2 \rfloor) + 1`$, giả thuyết $`T(n) \le cn`$ thất bại vì $2c(n/2) + 1 = cn + 1 > cn$, trong khi giả thuyết $`T(n) \le cn - d`$ cho $`2(cn/2 - d) + 1 = cn - 2d + 1 \le cn - d`$ với mọi $`d \ge 1`$).
- **Đổi biến:** Với $`T(n) = 2T(\sqrt{n}) + \log n`$, đặt $`m = \log_2 n`$ (tức $`n = 2^m`$) và $`S(m) = T(2^m)`$: $`S(m) = 2S(m/2) + m \implies S(m) = \Theta(m \log m) \implies T(n) = \Theta(\log n \log\log n)`$.

---

### 1.2 Phân tích khấu hao (Amortized Analysis / 均摊复杂度) — `https://oi-wiki.org/basic/amortized-complexity/`

Phân tích khấu hao chứng minh một cận **tất định trong trường hợp xấu nhất (deterministic worst-case)** cho tổng chi phí của mọi dãy $m$ thao tác bất kỳ (không liên quan đến xác suất). OI Wiki trình bày ba phương pháp kinh điển tương đương nhau về mặt toán học:

1. **Phương pháp tổng hợp (Aggregate Method / 聚合分析):** Chặn trực tiếp tổng chi phí $`\sum_{i=1}^m c_i \le T(m)`$, rồi kết luận chi phí khấu hao $`\hat{c} = T(m)/m`$.
   - *Bộ đếm nhị phân (Binary Counter):* Bit thứ $k$ bị lật tối đa $`\lfloor m / 2^k \rfloor`$ lần, do đó $`\sum_{k=0}^{\infty} \lfloor m/2^k \rfloor < 2m \implies O(1)`$ khấu hao.
   - *Ngăn xếp / Hàng đợi đơn điệu & Hàm tiền tố KMP:* Mỗi phần tử được đẩy vào đúng một lần và lấy ra tối đa một lần; trong KMP, độ dài biên `j` tăng tối đa $1$ mỗi bước và không bao giờ giảm dưới $0$, nên tổng số lần giảm trong vòng `while` không vượt quá $n$.
2. **Phương pháp kế toán (Accounting Method / 记账法 / 核算法):** Gán cho mỗi loại thao tác một chi phí khấu hao $`\hat{c}_i`$; tích trữ phần tín dụng dư $`\hat{c}_i - c_i`$ lên các đối tượng cụ thể trong cấu trúc dữ liệu và duy trì bất biến rằng tổng tín dụng tích trữ luôn không âm: $`\sum_{i=1}^t \hat{c}_i \ge \sum_{i=1}^t c_i`$ với mọi $`t \in [1, m]`$.
3. **Phương pháp thế năng (Potential Method / 势能法):** Định nghĩa một hàm thế năng $`\Phi: \mathcal{S} \to \mathbb{R}`$ ánh xạ toàn bộ trạng thái $`D_i`$ của cấu trúc dữ liệu sang một số thực. Chi phí khấu hao của thao tác thứ $i$ được định nghĩa là:

```math
\hat{c}_i = c_i + \Phi(D_i) - \Phi(D_{i-1})
```

Cộng dồn từ $i = 1$ đến $m$ tạo thành một **tổng rút gọn (telescoping sum / 裂项相消)**:

```math
\sum_{i=1}^{m} c_i = \sum_{i=1}^{m} \hat{c}_i + \Phi(D_0) - \Phi(D_m)
```

Nếu $`\Phi(D_m) \ge \Phi(D_0)`$ (thường được đảm bảo nhờ $`\Phi(D_0) = 0`$ và $`\Phi(D_i) \ge 0`$ với mọi $i$), thì $`\sum_{i=1}^m c_i \le \sum_{i=1}^m \hat{c}_i`$.

---

### 1.3 Các chứng minh thế năng kinh điển trên OI Wiki

#### A. Độ phức tạp của Disjoint Set Union (`https://oi-wiki.org/ds/dsu-complexity/`)

- **Hàm Ackermann $`A_k(j)`$:** Định nghĩa bởi $`A_0(j) = j + 1`$ và $`A_k(j) = A_{k-1}^{(j+1)}(j)`$ (hợp hàm $`A_{k-1}`$ đúng $j + 1$ lần).
- **Hàm nghịch đảo Ackermann $`\alpha(n)`$:** $`\alpha(n) = \min\{k \ge 1 : A_k(1) \ge n\}`$. Với mọi giá trị thực tế $`n \le 2^{65536}`$, ta có $`\alpha(n) \le 4`$.
- **Chứng minh thế năng Tarjan–Seidel (Gộp theo hạng + Nén đường đi):**
  - Mỗi nút không phải gốc $x$ được gán bậc $`\text{level}(x) = \max\{k : r(p(x)) \ge A_k(r(x))\}`$ và chỉ số $`\text{iter}(x) = \max\{i : r(p(x)) \ge A_{\text{level}(x)}^{(i)}(r(x))\}`$, trong đó $r(x)$ là hạng (rank) của $x$.
  - Định nghĩa thế năng nút $`\phi(x) = (\alpha(n) - \text{level}(x)) \cdot r(x) - \text{iter}(x)`$ (và $`\alpha(n) \cdot r(x)`$ cho nút gốc), với tổng thế năng $`\Phi = \sum_x \phi(x)`$.
  - Mỗi bước `find` dọc theo đường đi được nén hoặc thuộc về nút cuối cùng của bậc nó trên đường đi (tối đa $`\alpha(n) + 1`$ nút như vậy), hoặc làm giảm ngặt $`\phi(x)`$ ít nhất $1$ đơn vị, từ đó chứng minh tổng độ phức tạp thời gian là $`O(m \alpha(n))`$ cho $m$ thao tác.
  - *Chỉ nén đường đi (không gộp theo hạng):* $`O(m \log_{1 + m/n} n)`$ khấu hao (trường hợp xấu nhất $`\Theta(\log n)`$ mỗi thao tác khi $m = O(n)$).

#### B. Bổ đề Truy cập của Splay Tree (`https://oi-wiki.org/ds/splay/`)

- Đặt $s(x)$ là kích thước cây con gốc $x$ và hạng $`r(x) = \lfloor \log_2 s(x) \rfloor`$, với thế năng toàn cục $`\Phi(T) = \sum_{x \in T} r(x)`$.
- **Bổ đề Truy cập (Access Lemma — Sleator & Tarjan, 1985):** Với mọi phép Splay đưa nút $x$ lên gốc $t$:
  - `Zig`: $`\hat{c} \le 1 + 3(r'(x) - r(x))`$.
  - `Zig-Zig` và `Zig-Zag`: Nhờ tính lõm của $`\log_2`$ (cụ thể, $`a + b \le c \implies \log_2 a + \log_2 b \le 2\log_2 c - 2`$), chi phí xoay thực tế bằng $2$ bị triệt tiêu hoàn toàn bởi số hạng $-2$, cho ra $`\hat{c} \le 3(r'(x) - r(x))`$.
  - Cộng dồn dọc theo đường đi splay tạo tổng rút gọn: $`\hat{c}_{\text{splay}}(x) \le 3(r(t) - r(x)) + 1 = O(\log n)`$.

#### C. Khấu hao Đoạn màu / ODT (颜色段均摊) — `https://oi-wiki.org/ds/odt/`

- **Hàm thế năng:** Đặt $`\Phi`$ là số đoạn đơn sắc cực đại trong `std::set`.
- Một thao tác gán đoạn (`assign(l, r, v)`) tách tối đa $2$ đoạn ở hai biên (làm tăng $`\Phi`$ tối đa $2$), xóa $k$ đoạn nằm hoàn toàn bên trong (làm giảm $`\Phi`$ đi $k$, chi trả cho $`O(k \log n)`$ thao tác xóa), và chèn $1$ đoạn mới.
- **Phân biệt quan trọng:** Dãy thao tác chỉ gồm gán đoạn có độ phức tạp khấu hao tất định là $`O((n + q)\log n)`$; việc thêm các truy vấn không gom đoạn (như cộng đoạn / lũy thừa đoạn) phá vỡ cận thế năng trừ khi dữ liệu sinh ngẫu nhiên đều (khi đó độ phức tạp kỳ vọng là $`O(q \log\log n)`$).

---

### 1.4 Tổng số học & Các cận trên OI Wiki

#### A. Chia khối theo thương nguyên (数论分块 / 整除分块) — `https://oi-wiki.org/math/number-theory/sqrt-decomposition/`

- **Bổ đề (Số thương nguyên phân biệt):** Tập hợp $`\{\lfloor n / i \rfloor : 1 \le i \le n\}`$ có lực lượng tối đa $`2\lfloor \sqrt{n} \rfloor`$.
  - *Chứng minh:* Với $`i \le \lfloor \sqrt{n} \rfloor`$, có tối đa $`\lfloor \sqrt{n} \rfloor`$ giá trị $i$ phân biệt. Với $`i > \lfloor \sqrt{n} \rfloor`$, ta có $`\lfloor n / i \rfloor < \sqrt{n}`$, nên có tối đa $`\lfloor \sqrt{n} \rfloor`$ giá trị thương nguyên phân biệt.
- **Đầu mút phải của khối:** Với đầu mút trái $l$, giá trị $r$ lớn nhất sao cho $`\lfloor n / r \rfloor = \lfloor n / l \rfloor`$ là $`r = \lfloor n / \lfloor n / l \rfloor \rfloor`$.
- **Mở rộng nhiều chiều:** Với cặp $`\{\lfloor n / i \rfloor, \lfloor m / i \rfloor\}`$, bước nhảy $`r = \min(\lfloor n / \lfloor n/l \rfloor \rfloor, \lfloor m / \lfloor m/l \rfloor \rfloor)`$ tạo ra tối đa $`2(\sqrt{n} + \sqrt{m})`$ khối.

#### B. Chuỗi điều hòa, Tổng nghịch đảo số nguyên tố & Sàng nguyên tố — `https://oi-wiki.org/math/number-theory/sieve/`

- **Chuỗi điều hòa (Harmonic Series):**

```math
H_n = \sum_{k=1}^{n} \frac{1}{k} = \ln n + \gamma + O\!\left(\frac{1}{n}\right), \quad \gamma \approx 0.5772156649
```

  - *Hệ quả trực tiếp:* Duyệt qua mọi bội số $`j = i, 2i, \dots \le n`$ với mọi $`1 \le i \le n`$ tốn $`\sum_{i=1}^n \lfloor n/i \rfloor = \Theta(n \log n)`$ thời gian (không phải $`O(n^2)`$!).
- **Định lý Mertens thứ hai (Sàng Eratosthenes):**

```math
\sum_{p \le n,\; p \text{ prime}} \frac{1}{p} = \ln\ln n + M + O\!\left(\frac{1}{\ln n}\right), \quad M \approx 0.261497
```

  - *Hệ quả trực tiếp:* Sàng Eratosthenes duyệt qua $`\sum_{p \le n} \lfloor n/p \rfloor = \Theta(n \log\log n)`$ phần tử; sàng tuyến tính Euler thăm mỗi hợp số $x$ đúng một lần thông qua ước nguyên tố nhỏ nhất của nó, đạt $O(n)$.
- **Các cận của hàm số ước $d(n)$:**
  - Bậc trung bình: $`\frac{1}{n}\sum_{k=1}^n d(k) = \ln n + (2\gamma - 1) + O(n^{-1/2})`$.
  - Cận trên trường hợp xấu nhất: $`d(n) = O(n^{\varepsilon})`$ với mọi $`\varepsilon > 0`$; cụ thể $`\max_{n \le 10^6} d(n) = 240`$, $`\max_{n \le 10^9} d(n) = 1344`$, $`\max_{n \le 10^{18}} d(n) = 103680`$ (các số siêu hợp — highly composite numbers, xấp xỉ thực tế khoảng $`O(n^{1/3})`$).

---

### 1.5 Các chứng minh độ phức tạp cấu trúc & tổ hợp trên OI Wiki

#### A. Gộp nhỏ vào lớn / DSU on Tree (启发式合并 / 树上启发式合并) — `https://oi-wiki.org/graph/dsu-on-tree/`

- **Lập luận gấp đôi (Doubling Argument):** Mỗi khi gộp hai tập $A, B$ bằng cách chèn tập nhỏ hơn vào tập lớn hơn, mọi phần tử $x$ bị di chuyển đều chuyển từ tập kích thước $s$ sang tập có kích thước $`\ge 2s`$. Vì kích thước cuối cùng $`\le n`$, mỗi phần tử bị di chuyển tối đa $`\lfloor \log_2 n \rfloor`$ lần.
- **Phân rã nặng-nhẹ (HLD) / DSU on Tree:** Chọn con nặng là con có kích thước cây con lớn nhất đảm bảo mọi cạnh nhẹ $(u, v)$ thỏa mãn $`2 \cdot \text{sz}(v) \le \text{sz}(u)`$. Mọi đường đi từ gốc tới lá chứa tối đa $`\lfloor \log_2 n \rfloor`$ cạnh nhẹ, nên mỗi đỉnh bị duyệt vét cạn (brute-force) tối đa $`\lfloor \log_2 n \rfloor + 1`$ lần, cho tổng chi phí $`O(n \log n)`$.

#### B. Chứng minh Quy hoạch động cái túi trên cây $`O(n^2)`$ và $O(nk)$ (树形背包复杂度证明)

- **Hiểu lầm phổ biến:** Việc gộp mảng DP của con có kích thước $`\text{sz}(u)`$ và $`\text{sz}(v)`$ trong DFS trông có vẻ như $`O(n^3)`$ do có ba vòng lặp lồng nhau.
- **Chứng minh đếm cặp theo LCA chính xác ($`O(n^2)`$):**
  - Khi gộp con $v$ vào tiền tố các con đã xử lý của $u$, vòng lặp bên trong chạy đúng $`\text{sz}_{\text{acc}}(u) \cdot \text{sz}(v)`$ lần.
  - Con số này bằng đúng số cặp đỉnh không có thứ tự $(x, y)$ trong đó $x$ thuộc các cây con đã xử lý trước đó của $u$ và $y$ thuộc cây con của $v$ — tức các cặp có **LCA duy nhất** là $u$.
  - Vì mọi cặp đỉnh trên cây đều có đúng một LCA duy nhất, cộng trên tất cả các phép gộp trong toàn bộ cây ta thu được:

```math
\sum_{u} \sum_{v \in \text{ch}(u)} \text{sz}_{\text{acc}}(u) \cdot \text{sz}(v) = \binom{n}{2} = O(n^2)
```

- **Chứng minh giới hạn sức chứa ($O(nk)$ khi sức chứa bị chặn bởi $k$):**
  - Chặn chặt các vòng lặp bên trong tại `min(sz_acc, k)` và `min(sz_v, k)` (và cập nhật `sz_acc += sz_v` **sau khi** gộp xong!).
  - Phân loại mọi phép gộp thành ba trường hợp:
    1. Cả $`\text{sz}_{\text{acc}} \ge k`$ và $`\text{sz}_v \ge k`$: có tối đa $n/k$ cây con đạt kích thước $`\ge k`$, nên chỉ có tối đa $n/k$ phép gộp loại này, tốn $`O((n/k) \cdot k^2) = O(nk)`$.
    2. Một phía $`\ge k`$, phía kia $< k$: phía nhỏ kích thước $s < k$ bị hấp thụ vào phía lớn và **không bao giờ** còn là phía nhỏ nữa; tổng mọi giá trị $s$ như vậy $`\le n`$, tốn $`O(k \sum s) = O(nk)`$.
    3. Cả hai phía $< k$: nếu kết quả vẫn $< k$, quy chi phí về các cặp LCA (mỗi đỉnh chỉ ghép cặp với $< k$ đỉnh trong lân cận độ rộng $k$ theo thứ tự DFS, nên tối đa $nk$ cặp); nếu kết quả vượt ngưỡng $`\ge k`$, sự kiện này xảy ra tối đa $n/k$ lần, tốn $`O((n/k) \cdot k^2) = O(nk)`$.
  - **Tổng cộng:** Chặt $O(nk)$.

#### C. Cân bằng căn bậc hai qua AM-GM & Bổ đề Tổng phân biệt — `https://oi-wiki.org/ds/block/`

- **Cân bằng AM-GM:** Với chi phí $`T(B) = A \cdot B + C / B`$, ta có $`T(B) \ge 2\sqrt{AC}`$, dấu bằng đạt tại $`B^* = \sqrt{C/A}`$.
- **Bổ đề Tổng phân biệt (不同元素个数根号界):** Nếu các số nguyên dương $`s_1, s_2, \dots, s_m`$ thỏa mãn $`\sum_{i=1}^m s_i = S`$, thì số giá trị **phân biệt** trong $`\{s_i\}`$ không vượt quá $`\lfloor \sqrt{2S} \rfloor`$.
  - *Chứng minh:* Nếu có $d$ số nguyên dương phân biệt, tổng của chúng ít nhất là $`1 + 2 + \dots + d = \frac{d(d+1)}{2} \le S \implies d < \sqrt{2S}`$.
  - *Ứng dụng:* So khớp xâu trên từ điển tổng độ dài $S$ (tối đa $`\sqrt{2S}`$ độ dài phân biệt), bài toán cái túi tổng tập con với tổng trọng số $S$ (gom nhóm nhị phân đạt $`O(S\sqrt{S})`$ hoặc bitset $`O(S\sqrt{S}/w)`$), phân nhóm đỉnh theo bậc trong đồ thị.
- **Liệt kê tam giác / Cận độ rậm đồ thị ($`O(m\sqrt{m})`$)**: Định hướng mọi cạnh vô hướng $(u, v)$ từ đỉnh bậc nhỏ sang đỉnh bậc lớn (nếu bằng bậc thì so sánh chỉ số đỉnh). Khi đó mọi đỉnh có bậc ra $`\text{deg}^+(u) \le \sqrt{2m}`$ (nếu $`\text{deg}^+(u) > \sqrt{2m}`$, thì $u$ có $`> \sqrt{2m}`$ đỉnh kề mà mỗi đỉnh đều có bậc $`> \sqrt{2m}`$, kéo theo $`2m = \sum \deg(v) > 2m`$, vô lý!). Duyệt $`u \to v \to w`$ theo các cạnh ra định hướng sẽ liệt kê toàn bộ chu trình độ dài 3 trong $`\sum_{(u,v) \in E} \text{deg}^+(v) \le m\sqrt{2m} = O(m\sqrt{m})`$.

---

### 1.6 Phân tích Độ phức tạp Xác suất & Ngẫu nhiên — `https://oi-wiki.org/geometry/random-incremental/`

#### A. Tính tuyến tính của kỳ vọng (期望线性性)

Với **mọi** biến ngẫu nhiên $`X_1, \dots, X_n`$ (**không** yêu cầu độc lập!):

```math
\mathbb{E}\!\left[\sum_{i=1}^{n} X_i\right] = \sum_{i=1}^{n} \mathbb{E}[X_i]
```

- **Chứng minh Quicksort ngẫu nhiên / Độ sâu Treap:** Gọi $`X_{i,j} \in \{0, 1\}`$ là biến chỉ thị sự kiện phần tử nhỏ thứ $i$ và nhỏ thứ $j$ ($i < j$) được so sánh với nhau. Chúng được so sánh khi và chỉ khi $i$ hoặc $j$ được chọn làm chốt (pivot) trước mọi phần tử trong $`\{i+1, \dots, j-1\}`$, sự kiện này xảy ra với xác suất $`\frac{2}{j - i + 1}`$. Do đó:

```math
\mathbb{E}[\text{comparisons}] = \sum_{1 \le i < j \le n} \frac{2}{j - i + 1} = \sum_{k=2}^{n} \frac{2(n - k + 1)}{k} = 2(n+1) H_n - 4n = \Theta(n \log n)
```

#### B. Phân tích ngược Seidel (后向分析) — Đường tròn bao nhỏ nhất của Welzl

- Hoán vị ngẫu nhiên $n$ điểm $`p_1, \dots, p_n`$. Duy trì đường tròn bao nhỏ nhất $`C_i`$ của tập $`\{p_1, \dots, p_i\}`$.
- Đường tròn bao nhỏ nhất được xác định duy nhất bởi tối đa $3$ điểm biên. Xét tiền tố $`\{p_1, \dots, p_i\}`$ theo chiều **ngược** (hỏi xem điểm nào trong $i$ điểm được chèn cuối cùng), xác suất để $`p_i \notin C_{i-1}`$ (tức $`p_i`$ là một trong $`\le 3`$ điểm biên xác định $`C_i`$) không vượt quá $`3 / i`$.
- Áp dụng cùng lập luận ngược cho vòng lặp tầng 2 ($`2 / j`$) và vòng lặp tầng 3 ($O(k)$):

```math
\mathbb{E}[T_1(n)] \le n + \sum_{i=1}^{n} \frac{3}{i} \cdot \mathbb{E}[T_2(i)], \quad \mathbb{E}[T_2(i)] \le i + \sum_{j=1}^{i} \frac{2}{j} \cdot O(j) = O(i) \implies \mathbb{E}[T_1(n)] = O(n)
```

#### C. Các bất đẳng thức tập trung (Markov, Chebyshev, Chernoff)

- **Bất đẳng thức Markov:** Với $`X \ge 0`$ và $a > 0$, $`\Pr[X \ge a] \le \frac{\mathbb{E}[X]}{a}`$.
- **Cận Chernoff (Dạng nhân):** Với các biến độc lập $`X_i \in \{0, 1\}`$ có $`\mu = \mathbb{E}[\sum X_i]`$ và $`\delta > 0`$:

```math
\Pr\!\left[\sum X_i \ge (1 + \delta)\mu\right] \le \exp\!\left(-\frac{\delta^2 \mu}{2 + \delta}\right)
```

- Được dùng để chuyển các cận kỳ vọng $`O(\log n)`$ thành các cận **với xác suất cao (with high probability — w.h.p.)** $`1 - n^{-c}`$ (ví dụ: chiều cao Treap, chiều cao Skip List, Randomized Quickselect).

---

## 2. Tuyển tập Luận văn Đội tuyển Quốc gia Trung Quốc (国家集训队论文 / NOI & IOI China)

### 2.1 吉如一 (2016) — 《区间最值操作与历史最值问题》 (IOI 2016 中国国家集训队论文集)

- **Đóng góp cốt lõi:** Giới thiệu **Segment Tree Beats (吉司机线段树)** và thiết lập khung mẫu **phân tích thế năng** có hệ thống cho các thao tác cây phân đoạn phi chuẩn (`chmin` / `chmax`).
- **Kiến trúc chứng minh chính:**
  - Định nghĩa tập nhãn nút $`S(u)`$ là tập các nhãn giá trị lớn nhất phân biệt bên trong cây con $u$, hoặc tương đương định nghĩa thế năng $`\Phi = \sum_{u} \mathbf{1}[\max(u) \neq \max(\text{parent}(u))]`$ (số lớp nhãn phân biệt trên các nút của cây).
  - *Khi không có cộng đoạn:* Mỗi lời gọi `chmin` làm tăng $`\Phi`$ tối đa $`O(\log n)`$ (tại $`O(\log n)`$ nút biên của phép phân rã đoạn), trong khi mỗi bước đệ quy đi sâu qua một nút thỏa `se < v < mx` đều gộp ngặt ít nhất hai lớp nhãn giá trị lớn nhất phân biệt, làm giảm $`\Phi`$ ít nhất $1$. Tổng độ phức tạp: $`O((n + m)\log n)`$.
  - *Khi có cả cộng đoạn + `chmin`:* Phép cộng đoạn có thể tách nhãn tại $`O(\log n)`$ nút biên, cộng thêm $`O(\log n)`$ vào $`\Phi`$ theo từng độ sâu nút; đặt trọng số thế năng theo độ sâu nút $`\Phi = \sum_u \text{depth}(u) \cdot \mathbf{1}[\dots]`$ chứng minh độ phức tạp thời gian khấu hao $`O((n + m)\log^2 n)`$.

### 2.2 李白天 (2020) — 《浅谈函数最值的动态维护》 (IOI 2020 中国国家集训队论文集)

- **Đóng góp cốt lõi:** Hình thức hóa **Kinetic Tournament Tree (KTT / 动能锦标赛树)** và liên kết bài toán duy trì bao hàm động với **dãy Davenport–Schinzel** $`\lambda_s(n)`$.
- **Công cụ toán học chủ chốt:**
  - **Cận Davenport–Schinzel:** Đường bao trên của $n$ hàm liên tục mà đồ thị đôi một cắt nhau tối đa $s$ lần có tối đa $`\lambda_s(n)`$ đoạn (`s = 1` cho $n$; `s = 2` cho $2n - 1$; `s = 3` cho $`\Theta(n \alpha(n))`$).
  - **Phân tích thế năng KTT:** Với các hàm tuyến tính $`k_i x + b_i`$ dưới các phép tăng toàn cục đơn điệu của $x$, định nghĩa thế năng nút là số nghịch thế theo thứ tự hệ số góc bên trong cây đấu loại; mỗi sự kiện "đảo ngôi" (defeat / meltdown) đưa đường thẳng có độ dốc lớn hơn lên trên, làm giảm ngặt thế năng, đạt độ phức tạp khấu hao $`O((n + q)\log^2 n)`$ (hoặc $`O(n \log^3 n)`$ khi có cập nhật đoạn).

### 2.3 陈丹琦 (2008) — 《从《Cash》谈一类分治算法的应用》 (2008 年国家集训队作业)

- **Đóng góp cốt lõi:** Hệ thống hóa **Chia để trị CDQ (CDQ Divide and Conquer / CDQ 分治)** cho các bài toán động ngoại tuyến (offline) và thứ tự bộ phận 3 chiều.
- **Suy diễn độ phức tạp qua Định lý chính (Master Theorem):**
  - Chia $n$ thao tác theo thứ tự thời gian tại điểm giữa `mid`, đệ quy giải `[l, mid]` và `[mid+1, r]`, và tính đóng góp chéo từ các cập nhật trong `[l, mid]` sang các truy vấn trong `[mid+1, r]` trong $`O(n \log n)`$ (bằng sắp xếp + cây Fenwick hoặc bao lồi đơn điệu) dẫn đến:

```math
T(n) = 2 T\!\left(\frac{n}{2}\right) + O(n \log n) \implies T(n) = O(n \log^2 n)
```

  - Theo Định lý chính (Master Theorem) Trường hợp 2 ($`a=2, b=2, c_{\text{crit}}=1, k=1`$), phương pháp này loại bỏ cây tìm kiếm nhị phân cân bằng động và chỉ phải trả thêm đúng một thừa số $`\log n`$.

### 2.4 董炜隽 (2018) — 《浅谈Splay与Treap的性质及其应用》 (IOI 2018 中国国家集训队论文集)

- **Đóng góp cốt lõi:** Đối chiếu trực tiếp hai mô hình chứng minh độ phức tạp kinh điển cho cây tìm kiếm nhị phân cân bằng:
  - **Splay Tree:** Độ phức tạp **khấu hao** tất định trường hợp xấu nhất $`O(\log n)`$ qua hàm thế năng logarit của Sleator–Tarjan $`\Phi = \sum_x \log_2 s(x)`$ (đồng thời trình bày Định lý Tối ưu Tĩnh, Định lý Ngón tay Động và Định lý Truy cập Tuần tự).
  - **Treap:** Độ sâu **kỳ vọng** $`O(\log n)`$ nhờ tính tuyến tính của kỳ vọng và đẳng thức số điều hòa $`\mathbb{E}[\text{depth}(i)] = H_i + H_{n-i+1} - 1 = O(\log n)`$ thông qua các biến chỉ thị quan hệ tổ tiên.

### 2.5 代晨昕 (2021) — 《后缀树的构建》 (IOI 2021 中国国家集训队论文集)

- **Đóng góp cốt lõi:** Trong Mục 4.3 ("算法时间复杂度证明"), xây dựng tường minh một **hàm thế năng** $`\Phi`$ dựa trên độ sâu nút hoạt động (active-node depth) / vị trí con trỏ liên kết hậu tố (suffix-link) để chứng minh thuật toán dựng cây hậu tố trực tuyến (thuật toán Ukkonen và các biến thể) chạy trong thời gian khấu hao $O(n)$ dù vòng lặp mở rộng một ký tự đơn lẻ có thể tốn $O(n)$ trong trường hợp xấu nhất.

### 2.6 徐明宽 (2017) — 《非常规大小分块算法初探》 (IOI 2017 中国国家集训队论文集)

- **Đóng góp cốt lõi:** Tổng quát hóa kỹ thuật cân bằng kích thước khối $`\sqrt{n}`$ chuẩn sang **kích thước khối phi chuẩn / động** và phân rã nhiều tầng (ví dụ $`n^{1/3}`$, $`n^{2/3}`$, hoặc $`\sqrt{n \log n}`$), chỉ ra cách tối ưu hóa AM-GM nhiều biến và Cauchy–Schwarz xác định ngưỡng kích thước khối tối ưu khi số lượng cập nhật và truy vấn hoặc chi phí trên từng khối bất đối xứng.

### 2.7 刘家骅 (2007) & 顾研 (2008) — Luận văn Đội tuyển Quốc gia về tư tưởng ngẫu nhiên hóa

- **刘家骅 (2007), 《浅谈随机化在信息学竞赛中的应用》** & **顾研 (2008), 《浅谈随机化思想在几何问题中的应用》:**
  - Phân biệt chặt chẽ giữa thuật toán **Las Vegas** (luôn đúng, thời gian chạy ngẫu nhiên được phân tích qua kỳ vọng / phân tích ngược) và thuật toán **Monte Carlo** (thời gian chạy tất định, xác suất sai bị chặn và giảm theo hàm mũ sau $k$ phép thử độc lập: $`\varepsilon^k`$).
  - Trình bày chi tiết phân tích ngược Seidel cho bài toán đường tròn bao nhỏ nhất $O(n)$ và các thuật toán dựng hình gia tăng ngẫu nhiên.

---

## 3. Siêu dữ liệu Bài tập Chính thức từ Codeforces, Luogu & QOJ

Tất cả các mã bài Codeforces dưới đây đã được đối chiếu với `data/cf_profile.json` (`solved_problem_ids`) và có **0 bài trùng lặp** với các bài đã giải (`438D`, `455D`, `484B`, `526F`, `997E` đều bị loại trừ).

| Nền tảng & Mã bài | Tên bài | Rating / Cấp độ | Tag chuẩn | Kỹ thuật Chứng minh Độ phức tạp cốt lõi |
| --- | --- | --- | --- | --- |
| [Codeforces 1350B](https://codeforces.com/problemset/problem/1350/B) | Orac and Models | 1400 | `dp`, `math`, `number theory` | Cận chuyển trạng thái theo chuỗi điều hòa $`\sum_{i=1}^n \lfloor n/i \rfloor = O(n \log n)`$ |
| [Luogu P2261](https://www.luogu.com.cn/problem/P2261) | [CQOI2007] 余数求和 | 普及+/提高- (~1500) | Số học, chia khối thương nguyên | Chứng minh số thương phân biệt $`\lvert \{\lfloor k/i \rfloor\} \rvert \le 2\sqrt{k}`$ ($`O(\sqrt{k})`$) |
| [Luogu P2014](https://www.luogu.com.cn/problem/P2014) | [CTSC1997] 选课 | 普及+/提高- (~1600) | DP trên cây, cái túi | Chứng minh đếm cặp LCA cho cái túi trên cây giới hạn sức chứa $O(nk)$ |
| [Codeforces 920F](https://codeforces.com/problemset/problem/920/F) | SUM and REPLACE | 1900 | `data structures`, `dsu` | Phương pháp thế năng: $d(x)$ hội tụ về $`\le 2`$ sau $`\le 6`$ bước $`\implies O((n+q)\log n)`$ |
| [Codeforces 1620E](https://codeforces.com/problemset/problem/1620/E) | Replace the Numbers | 1900 | `constructive algorithms`, `data structures`, `dsu`, `implementation` | Chứng minh gấp đôi cho gộp nhỏ vào lớn $`O(q \log q)`$ (hoặc duyệt ngược thời gian $O(q)$) |
| [Codeforces 1923E](https://codeforces.com/problemset/problem/1923/E) | Count Paths | 2000 | `data structures`, `dfs and similar`, `dp`, `dsu`, `trees` | Gộp map nhỏ vào lớn trên cây $`O(n \log^2 n)`$ / $`O(n \log n)`$ |
| [Codeforces 1207F](https://codeforces.com/problemset/problem/1207/F) | Remainder Problem | 2100 | `brute force`, `data structures`, `implementation` | Cân bằng ngưỡng AM-GM $`B = \sqrt{V}`$ cho truy vấn đồng dư ($`O(q\sqrt{V})`$) |
| [Luogu P1989](https://www.luogu.com.cn/problem/P1989) | 【模板】无向图三元环计数 | 提高+/省选- (~2000) | Đồ thị, định hướng theo bậc | Chứng minh định hướng theo bậc / độ rậm đồ thị $`\sum_{(u,v)} \text{deg}^+(v) = O(m\sqrt{m})`$ |
| [Codeforces 815C](https://codeforces.com/problemset/problem/815/C) | Karen and Supermarket | 2200 | `dp`, `trees` | Chứng minh đếm cặp LCA chính xác $`O(n^2)`$ cho cái túi trên cây ($`n \le 5000`$) |
| [Codeforces 600E](https://codeforces.com/problemset/problem/600/E) | Lomsat gelral | 2300 | `data structures`, `dfs and similar`, `dsu`, `trees` | DSU on Tree (đếm cạnh nhẹ phân rã nặng-nhẹ) $`O(n \log n)`$ |
| [Luogu P1742](https://www.luogu.com.cn/problem/P1742) | 最小圆覆盖 | 省选/NOI- (~2300) | Hình học tính toán, ngẫu nhiên | Phân tích ngược Seidel chứng minh thời gian kỳ vọng $O(n)$ |
| [Luogu P6242](https://www.luogu.com.cn/problem/P6242) | 【模板】线段树 3 | 省选/NOI- (~2600) | Segment Tree Beats | Chứng minh thế năng có trọng số độ sâu của 吉如一 (2016) $`O((n+m)\log^2 n)`$ |
| [Codeforces 1039D](https://codeforces.com/problemset/problem/1039/D) | You Are Given a Tree | 2800 | `data structures`, `dp`, `greedy`, `trees` | Cân bằng ngưỡng / số đáp án phân biệt ($`k \le \sqrt{n\log n}`$ vs tìm kiếm nhị phân) $`O(n\sqrt{n \log n})`$ |
| [QOJ #905](https://qoj.ac/problem/905) | 三元环枚举 (Triangle Enumeration) | ICPC / Olympiad (~2100) | Đồ thị, độ phức tạp | Chứng minh DAG định hướng theo bậc cho liệt kê tam giác $`O(m\sqrt{m})`$ |

---

## 4. Đối chiếu Nguồn Quốc tế (CP-Algorithms & USACO Guide)

### 4.1 CP-Algorithms (`https://cp-algorithms.com/`)

- **Sàng Eratosthenes (`https://cp-algorithms.com/algebra/sieve-of-eratosthenes.html`):** Đối chiếu chứng minh $`O(n \log\log n)`$ thông qua định lý Mertens thứ hai $`\sum_{p \le n} \frac{1}{p} \approx \ln\ln n`$ và lưu ý rằng việc dừng vòng lặp ngoài ở $`\sqrt{n}`$ chỉ cải thiện hằng số chứ không thay đổi cận tiệm cận.
- **Disjoint Set Union (`https://cp-algorithms.com/data_structures/disjoint_set_union.html`):** Đối chiếu cận khấu hao $`O(\alpha(n))`$ của Tarjan (gộp theo kích thước/hạng + nén đường đi) với $`O(\log n)`$ khấu hao khi chỉ nén đường đi.
- **Cận dưới lý thuyết thông tin (Mô hình so sánh):** Mọi thuật toán sắp xếp dựa trên so sánh đều tương ứng với một cây quyết định nhị phân có ít nhất $n!$ lá, nên chiều cao trường hợp xấu nhất tối thiểu là $`\lceil \log_2(n!) \rceil`$. Theo **công thức xấp xỉ Stirling**:

```math
n! = \sqrt{2\pi n}\left(\frac{n}{e}\right)^n \left(1 + \Theta\!\left(\frac{1}{n}\right)\right) \implies \log_2(n!) = n \log_2 n - n \log_2 e + \Theta(\log n) = \Omega(n \log n)
```

### 4.2 USACO Guide (`https://usaco.guide/`)

- **Độ phức tạp thời gian & Gộp nhỏ vào lớn (`https://usaco.guide/plat/merging`):** Đối chiếu lập luận gấp đôi cho gộp nhỏ vào lớn và nhấn mạnh **cạm bẫy `std::swap` trong C++**: ở C++11/23, `std::swap(a, b)` trên `std::set` / `std::map` / `std::vector` chạy trong $O(1)$ (hoán đổi con trỏ), trong khi phép gán sao chép `a = b` tốn $`O(|b|)`$ và phá hủy hoàn toàn chứng minh $`O(n \log n)`$!
- **Thực tế về tối ưu hằng số & bộ nhớ đệm (Cache):** Ngay cả khi hai thuật toán có cùng độ phức tạp tiệm cận $`O(n \log n)`$, xung đột băm của `std::unordered_map` (các test anti-hash trên Codeforces) khiến thời gian kỳ vọng $O(1)$ suy biến thành $O(n)$ trong trường hợp xấu nhất nếu không dùng hàm băm tùy chỉnh `splitmix64`; tương tự, thuật toán $`O(n \sqrt{n})`$ với tính cục bộ mảng chặt thường chạy nhanh hơn $`O(n \log^2 n)`$ sử dụng nhiều con trỏ rời rạc khi $`n \le 2 \times 10^5`$.

---

## 5. Bảng Tra cứu nhanh: Các Mẫu Chứng minh Độ phức tạp & Cạm bẫy Thường gặp

| Mẫu chứng minh | Đẳng thức / Công cụ Toán học | Cận điển hình | Cạm bẫy cần tránh |
| --- | --- | --- | --- |
| Truy hồi (chia đều) | Định lý chính (Master Theorem, $`c_{\text{crit}} = \log_b a`$) | $`O(n^{\log_b a} \log^{k+1} n)`$ | Quên khoảng cách đa thức $`\varepsilon > 0`$ ở Trường hợp 1 & 3 |
| Truy hồi (chia không đều) | Định lý Akra–Bazzi ($`\sum a_i b_i^p = 1`$) | $`O(x^p(1 + \int_1^x g(u)/u^{p+1}\,du))`$ | Ngộ nhận $T(n/3)+T(2n/3)+O(n)$ là $O(n)$ (thực tế là $`O(n \log n)`$) |
| Trạng thái toàn cục khấu hao | Thế năng $`\hat{c}_i = c_i + \Phi(D_i) - \Phi(D_{i-1})`$ | Tổng rút gọn $`\sum \hat{c}_i + \Phi_0 - \Phi_m`$ | Quên chứng minh $`\Phi(D_m) \ge \Phi(D_0)`$ hoặc bỏ qua chi phí hoàn tác (rollback) |
| Vòng lặp bội / ước số | Chuỗi điều hòa $`\sum_{i=1}^n \lfloor n/i \rfloor = O(n \log n)`$ | $`O(n \log n)`$ | Đếm nhầm `for (i) for (j += i)` thành $`O(n^2)`$ |
| Vòng lặp bội số nguyên tố | Mertens $`\sum_{p \le n} 1/p = \ln\ln n + O(1)`$ | $`O(n \log\log n)`$ | Nhầm lẫn $`\log\log n`$ với $`\log n`$ |
| Thương nguyên chia sàn | $`\lvert \{\lfloor n/i \rfloor\} \rvert \le 2\sqrt{n}`$ | $`O(\sqrt{n})`$ | Chia cho 0 khi $`\lfloor n/l \rfloor = 0`$ (với $l > n$) |
| Gộp nhỏ vào lớn | Tập chứa phần tử gấp đôi $`\le \log_2 n`$ lần | $`O(n \log n)`$ | Dùng phép gán sao chép `=` thay cho `std::swap` ($O(1)$) |
| Cái túi trên cây | Đếm cặp LCA duy nhất | $`O(n^2)`$ hoặc $O(nk)$ | Cập nhật `sz[u] += sz[v]` *trước* vòng lặp phá vỡ cận $O(nk)$ |
| Kích thước phân hoạch phân biệt | $`\sum s_i = S \implies`$ số giá trị phân biệt $`\le \sqrt{2S}`$ | $`O(\sqrt{S})`$ lớp | Bỏ qua các kích thước trùng lặp (phải gom nhóm kích thước giống nhau trước) |
| Kỳ vọng ngẫu nhiên | Tính tuyến tính của kỳ vọng + Phân tích ngược | Kỳ vọng $O(n)$ / $`O(n \log n)`$ | Lầm tưởng tính tuyến tính của kỳ vọng cần giả thiết độc lập (thực tế không cần!) |
