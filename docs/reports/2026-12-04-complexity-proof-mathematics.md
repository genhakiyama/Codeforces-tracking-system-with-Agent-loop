# Toán học Chứng minh Độ phức tạp Thuật toán: Lý thuyết Chuyên sâu, Chứng minh Thế năng & Luyện tập Thi đấu

- **Ngày biên soạn:** 2026-12-04
- **Chủ đề:** Toán học — Các công cụ toán học nền tảng để chứng minh độ phức tạp thuật toán (算法复杂度证明的数学基础)
- **Tài liệu nghiên cứu đi kèm:** [Ghi chú Nghiên cứu Nguồn Gốc](../research/complexity-proof-mathematics.md)
- **Hồ sơ mục tiêu:** `Raiden_Shougun` (Codeforces Rating `1764` · Expert · Dải luyện tập `1800–2000` · Ngôn ngữ ưu tiên `C++23`)

---

## 1. Bối cảnh Tổng quan & Cá nhân hóa

### 1.1 Vì sao Toán học Chứng minh Độ phức tạp là Nâng cấp Mang lại Đòn bẩy Lớn nhất cho Bạn

Hồ sơ Codeforces của bạn (`Raiden_Shougun`, hiện tại **1764 Expert**, tăng +524 rating qua năm kỳ thi gần nhất từ 1240 lên 1764) cho thấy một cấu trúc năng lực bất đối xứng:

- **Thế mạnh cốt lõi:** `greedy` (29), `math` (25), `constructive algorithms` (18), `data structures` (14), `dp` (11), và `number theory` (9). Bạn đã giải thành công nhiều bài kinh điển rating cao về chứng minh độ phức tạp như `438D` (thế năng phép chia lấy dư), `455D` (chia khối căn bậc hai), `484B` (chuỗi điều hòa), `526F` (chia để trị / cây phân đoạn), và `997E` (cây phân đoạn tổng lịch sử), cùng các bài chia để trị rating 3000.
- **Các Tag cốt lõi yếu / ít luyện cần ưu tiên cao:** `segment trees` (0 bài đã giải), `shortest paths` (1), `bitmasks` (2), `dsu` (2), `divide and conquer` (2), `implementation` (3), `strings` (3), và `graphs` (5).
- **Mô hình lỗi chiếm ưu thế:** Trên 126 bài nộp được phân tích, các verdict không đạt `AC` của bạn tập trung áp đảo vào **`WRONG_ANSWER` (52)**, tiếp theo là **`RUNTIME_ERROR` (4)** và **`TIME_LIMIT_EXCEEDED` (4)**.

Ở ngưỡng **1800–2400**, nút thắt hiếm khi nằm ở việc không biết *cách* viết một vòng lặp — mà nằm ở việc nhận ra một bước vét cạn (brute-force) trông như bậc hai hoặc bậc ba thực chất lại là $`O(n \log n)`$ hay $`O(n^2)`$, và **bảo toàn chính xác bất biến (invariant) làm cho chứng minh có hiệu lực** khi cài đặt bằng `C++23`. Làm chủ bộ công cụ chứng minh toán học dưới đây sẽ mở khóa trực tiếp các tag cốt lõi yếu nhất của bạn:

| Tag cốt lõi yếu | Cơ chế Chứng minh Độ phức tạp giúp mở khóa |
| --- | --- |
| `segment trees` (0 bài đã giải) | Hàm thế năng cho cây gộp nhãn / cập nhật lười (Segment Tree Beats — 吉如一, 2016) |
| `dsu` (2 bài đã giải) | Thế năng Ackermann $`O(m\alpha(n))`$ & lập luận gấp đôi gộp nhỏ vào lớn $`O(n \log n)`$ |
| `divide and conquer` (2 bài đã giải) | Mở rộng đa logarit của Định lý chính (Master Theorem) & Định lý Akra–Bazzi cho CDQ / chia không đều (陈丹琦, 2008) |
| `graphs` (5 bài đã giải) | Định hướng theo bậc $`O(m\sqrt{m})`$ (độ rậm đồ thị) & đếm cặp LCA cho cái túi trên cây $`O(n^2)`$ / $`O(nk)`$ |
| `implementation` (3 bài đã giải) | Tránh các lỗi phá vỡ chứng minh (`std::swap` so với sao chép, thứ tự cập nhật `sz`, chốt chặn chia cho `0`) |

### 1.2 Bản đồ Bảy Trụ cột Toán học

Mọi chứng minh độ phức tạp thời gian trong lập trình thi đấu đều quy về một (hoặc tổ hợp của) bảy động cơ toán học sau:

1. **Tiệm cận & Hệ thức truy hồi:** Định lý chính (Master Theorem), Định lý Akra–Bazzi, phương pháp thế trừ số hạng bậc thấp và phép đổi biến.
2. **Phân tích khấu hao (Amortized Analysis) & Thế năng:** Phương pháp tổng hợp (Aggregate Method), Phương pháp kế toán (Accounting Method), và Phương pháp thế năng (Potential Method — tổng rút gọn $`\sum \hat{c}_i + \Phi(D_0) - \Phi(D_m)`$).
3. **Tổng số học:** Chuỗi điều hòa $`H_n`$, định lý Mertens thứ hai $`\sum_{p \le n} 1/p`$, bổ đề $`2\sqrt{n}`$ thương nguyên phân biệt khi chia sàn, và các cận hàm số ước $`d(n)`$.
4. **Đếm cấu trúc & Tổ hợp:** Lập luận gấp đôi khi gộp nhỏ vào lớn, đếm cặp LCA duy nhất, bổ đề tổng phân biệt $`\sqrt{2S}`$, và định hướng cạnh theo bậc trên đồ thị.
5. **Bất đẳng thức & Cân bằng ngưỡng:** AM-GM, Cauchy–Schwarz, và tối ưu hằng số kích thước khối bất đối xứng.
6. **Phân tích Xác suất & Ngẫu nhiên:** Tính tuyến tính của kỳ vọng (không cần độc lập), phân tích ngược Seidel, và cận tập trung Chernoff.
7. **Cận dưới Lý thuyết Thông tin:** Đếm lá trên cây quyết định và công thức xấp xỉ Stirling.

---

## 2. Trực giác Tăng tiến (Khung Chẩn đoán Gợi ý Trước)

Khi gặp một bài toán ở kỳ thi Div. 2 D/E hoặc Div. 1 B/C và nghi ngờ thuật toán trông có vẻ "quá chậm" (như vòng lặp lồng nhau, gộp cây con đệ quy, hay duyệt vét cạn trên đoạn), đừng đoán mò. Hãy áp dụng **quy trình chẩn đoán gợi ý trước 3 tầng** sau đây trước khi đi vào chứng minh đầy đủ.

### Tầng 1 — Quan sát Cấu trúc (Điều gì Không thể Xảy ra Nhiều lần?)

Trước khi viết bất kỳ biến đổi đại số nào, hãy đặt một trong bốn câu hỏi chẩn đoán cho thao tác đắt nhất bên trong cùng:

- **Kiểm tra đơn điệu / Thế năng:** Mỗi bước đắt có làm giảm ngặt một đại lượng nguyên không âm đo "mức độ hỗn loạn" không (ví dụ: số giá trị phân biệt trong một đoạn, số đoạn đơn sắc, hay tổng $`\log_2 a_i`$)?
- **Kiểm tra gấp đôi:** Mỗi lần một phần tử bị chạm tới, kích thước cấu trúc chứa nó có tăng ít nhất gấp đôi không?
- **Kiểm tra quy phí theo cặp:** Mỗi lần lặp bên trong có thể tương ứng song ánh với một cặp đỉnh/phần tử $(x, y)$ duy nhất sẽ **không bao giờ** gặp lại nhau nữa không?
- **Kiểm tra đếm giá trị phân biệt:** Dù có $n$ phần tử, liệu có tối đa $`O(\sqrt{S})`$ giá trị hoặc thương nguyên *phân biệt* không?

### Tầng 2 — Bảng Chọn Động cơ Chứng minh

Đối chiếu mẫu mã nguồn bạn đang nhìn thấy với động cơ chứng minh toán học tương ứng:

| Mẫu mã nguồn quan sát được | Cận ngây thơ (Sai) | Cận chặt thực tế | Động cơ Chứng minh Toán học |
| --- | --- | --- | --- |
| `for (i = 1..n) for (j = i; j <= n; j += i)` | $`O(n^2)`$ | $`O(n \log n)`$ | Chuỗi điều hòa $`\sum_{i=1}^n \lfloor n/i \rfloor = n H_n`$ |
| `for (prime p <= n) for (j = p*p; j <= n; j += p)` | $`O(n \log n)`$ | $`O(n \log\log n)`$ | Định lý Mertens thứ hai $`\sum_{p \le n} 1/p \approx \ln\ln n`$ |
| Gộp bảng DP con `dp[u]` và `dp[v]` tới `min(sz, k)` | $`O(n k^2)`$ | $`O(nk)`$ | Đếm cặp LCA chính xác + ngưỡng cây con 3 trường hợp |
| Đệ quy đi xuống cây phân đoạn khi `se < v < mx` | $`O(nq)`$ | $`O((n+q)\log n)`$ | Thế năng lớp nhãn $`\Phi`$ (吉如一, 2016) |
| Gộp `std::map` nhỏ vào lớn bằng `std::swap` | $`O(n^2 \log n)`$ | $`O(n \log^2 n)`$ | Bổ đề gấp đôi (mỗi khóa di chuyển $`\le \log_2 n`$ lần) |
| Liệt kê tam giác qua `u -> v -> w` trên DAG định hướng bậc | $`O(nm)`$ | $`O(m\sqrt{m})`$ | Cận bậc ra $`\text{deg}^+(v) \le \sqrt{2m}`$ |
| Hoán vị ngẫu nhiên tập điểm cho Đường tròn bao nhỏ nhất | $`O(n^3)`$ | Kỳ vọng $`O(n)`$ | Phân tích ngược Seidel (xác suất điểm biên $`3/i`$) |

### Tầng 3 — Bài toán Minh họa Gợi ý Trước: "Vì sao Cập nhật Đoạn Vét cạn lại Qua được?"

Xét bài toán kinh điển mức 1900: cho mảng độ dài $`n \le 3 \times 10^5`$ với các phần tử $`a_i \le 10^6`$, hỗ trợ hai truy vấn: (1) thay mọi $`a_i`$ trong đoạn $[l, r]$ bằng $`d(a_i)`$ (số ước dương của nó), và (2) in ra $`\sum_{i=l}^r a_i`$.

- **Gợi ý 1 (Quan sát):** Điều gì xảy ra khi áp dụng lặp lại $`x \mapsto d(x)`$ cho bất kỳ $`x \le 10^6`$ nào? Thử tính một chuỗi: $`720720 \to 240 \to 20 \to 6 \to 4 \to 3 \to 2 \to 2`$. Khi $`a_i \le 2`$, ta có điểm bất động $`d(a_i) = a_i`$!
- **Gợi ý 2 (Hàm thế năng):** Đặt $`\Phi = \sum_{i=1}^n \text{steps}(a_i)`$, trong đó $`\text{steps}(x)`$ là số lần áp dụng $`d(\cdot)`$ cần thiết để đạt điểm bất động ($`\le 6`$ với mọi $`x \le 10^6`$).
- **Gợi ý 3 (Cơ chế cắt tỉa):** Lưu `max_val` tại mỗi nút cây phân đoạn (hoặc dùng con trỏ DSU trỏ tới "chỉ số còn hoạt động tiếp theo"). Mỗi khi một đoạn có `max_val <= 2`, thoát ngay trong $O(1)$ mà không đệ quy xuống dưới.
- **Gợi ý 4 (Khép kín độ phức tạp):** Mỗi lần chạm tới một lá làm giảm ngặt $`\Phi`$ đi $1$. Vì $`\Phi(D_0) \le 6n`$ và $`\Phi \ge 0`$, tổng số lần cập nhật lá trên **toàn bộ** $q$ truy vấn không vượt quá $`6n`$, đạt độ phức tạp thời gian tất định $`O((n + q)\log n)`$!

---

## 3. Lý thuyết Chuyên sâu & Chứng minh

### 3.1 Nền tảng Tiệm cận & Các định lý Hệ thức truy hồi

Nguồn: [OI Wiki — Complexity](https://oi-wiki.org/basic/complexity/) và 陈丹琦 (2008).

#### A. Định nghĩa Hình thức các Ký hiệu tiệm cận

Với các hàm không âm $`f(n), g(n)`$ trên $`\mathbb{N}`$:

- **Big-O:** $`f(n) = O(g(n))`$ khi và chỉ khi $`\exists c > 0, n_0 \in \mathbb{N}`$ sao cho $`0 \le f(n) \le c \cdot g(n)`$ với mọi $`n \ge n_0`$ (tương đương $`\limsup_{n \to \infty} f(n)/g(n) < \infty`$).
- **Big-Omega:** $`f(n) = \Omega(g(n))`$ khi và chỉ khi $`\exists c > 0, n_0 \in \mathbb{N}`$ sao cho $`f(n) \ge c \cdot g(n) \ge 0`$ với mọi $`n \ge n_0`$.
- **Big-Theta:** $`f(n) = \Theta(g(n))`$ khi và chỉ khi $`f(n) = O(g(n))`$ và $`f(n) = \Omega(g(n))`$.
- **Little-o / Little-omega:** $`f(n) = o(g(n))`$ khi và chỉ khi $`\lim_{n \to \infty} f(n)/g(n) = 0`$; $`f(n) = \omega(g(n))`$ khi và chỉ khi $`\lim_{n \to \infty} f(n)/g(n) = \infty`$.

Hệ bậc tăng trưởng tiệm cận chuẩn:

```math
1 \prec \alpha(n) \prec \log^* n \prec \log\log n \prec \log n \prec \log^k n \prec n^\varepsilon \prec \sqrt{n} \prec n \prec n \log n \prec n^2 \prec 2^n \prec n! \prec n^n
```

#### B. Định lý chính (Master Theorem / 主定理)

Xét các hệ thức truy hồi chia để trị có các bài toán con cùng kích thước:

```math
T(n) = a T\!\left(\frac{n}{b}\right) + f(n), \qquad a \ge 1,\; b > 1
```

Đặt số mũ tới hạn $`c_{\text{crit}} = \log_b a`$. Khai triển cây đệ quy độ sâu $`L = \log_b n`$ cho tổng chi phí $`T(n) = \Theta(n^{c_{\text{crit}}}) + \sum_{j=0}^{L-1} a^j f(n / b^j)`$, chia làm ba miền:

1. **Trường hợp 1 (Chi phí tập trung ở lá):** Nếu $`f(n) = O(n^{c_{\text{crit}} - \varepsilon})`$ với hằng số $`\varepsilon > 0`$ nào đó, tổng hình học bị chi phối bởi tầng lá: $`T(n) = \Theta(n^{\log_b a})`$.
2. **Trường hợp 2 (Cân bằng — Mở rộng đa logarit):** Nếu $`f(n) = \Theta(n^{c_{\text{crit}}} \log^k n)`$ với hằng số $k$ nào đó, thì:

```math
T(n) = \begin{cases}
\Theta\!\left(n^{\log_b a} \log^{k+1} n\right), & k > -1 \\
\Theta\!\left(n^{\log_b a} \log\log n\right), & k = -1 \\
\Theta\!\left(n^{\log_b a}\right), & k < -1
\end{cases}
```

3. **Trường hợp 3 (Chi phí tập trung ở gốc):** Nếu $`f(n) = \Omega(n^{c_{\text{crit}} + \varepsilon})`$ với hằng số $`\varepsilon > 0`$ nào đó **và** thỏa mãn **điều kiện chính quy (regularity condition)** $`a f(n/b) \le c f(n)`$ với hằng số $c < 1$ và $n$ đủ lớn, thì $`T(n) = \Theta(f(n))`$.

> **Ứng dụng — Chia để trị CDQ (陈丹琦, 2008, 《从《Cash》谈一类分治算法的应用》):** Chia $n$ thao tác theo thứ tự thời gian tại `mid`, đệ quy trên `[l, mid]` và `[mid+1, r]`, và tính đóng góp chéo trong $`O(n \log n)`$ cho ra:
>
> ```math
> T(n) = 2 T\!\left(\frac{n}{2}\right) + O(n \log n)
> ```
>
> Ở đây $`a = 2, b = 2, c_{\text{crit}} = 1, k = 1`$, nên Trường hợp 2 chứng minh ngay $`T(n) = O(n \log^2 n)`$ — thay thế các cây tìm kiếm nhị phân cân bằng động chỉ với cái giá là một thừa số $`\log n`$ phụ trội.

#### C. Định lý Akra–Bazzi (Hệ thức truy hồi chia không đều)

Khi các bài toán con có kích thước khác nhau, Định lý chính (Master Theorem) không dùng được. Với:

```math
T(x) = g(x) + \sum_{i=1}^{k} a_i T(b_i x + h_i(x)), \qquad a_i > 0,\; 0 < b_i < 1,\; |h_i(x)| = O\!\left(\frac{x}{\log^2 x}\right)
```

gọi $p$ là nghiệm thực duy nhất của phương trình:

```math
\sum_{i=1}^{k} a_i b_i^p = 1
```

Khi đó:

```math
T(x) = \Theta\!\left(x^p \left(1 + \int_1^x \frac{g(u)}{u^{p+1}}\,du\right)\right)
```

- **Chứng minh mẫu 1 (Chọn trung vị của các trung vị — Median-of-Medians):** $`T(n) = T(n/5) + T(7n/10) + \Theta(n)`$. Vì $`1/5 + 7/10 = 9/10 < 1`$, nghiệm duy nhất thỏa $p < 1$. Tích phân $`g(u) = \Theta(u)`$ cho $`\int_1^x u^{-p}\,du = \Theta(x^{1-p})`$, nên $`T(x) = \Theta(x^p \cdot x^{1-p}) = \Theta(x)`$.
- **Chứng minh mẫu 2 (Quicksort chia lệch 1/3 và 2/3):** $`(1/3)^p + (2/3)^p = 1 \implies p = 1`$. Tính tích phân được $`\int_1^x \frac{u}{u^2}\,du = \ln x`$, suy ra $`T(x) = \Theta(x \log x)`$ (không phải $O(x)$!).

#### D. Phương pháp thế & Phép đổi biến

- **Trừ đi số hạng bậc thấp:** Để chứng minh $`T(n) = 2T(\lfloor n/2 \rfloor) + 1 = O(n)`$ bằng quy nạp, giả thuyết $`T(n) \le cn`$ thất bại vì $`2c(n/2) + 1 = cn + 1 > cn`$. Làm mạnh giả thuyết quy nạp thành $`T(n) \le cn - d`$ cho ta $`2(cn/2 - d) + 1 = cn - 2d + 1 \le cn - d`$ với mọi $`d \ge 1`$.
- **Đổi biến:** Với $`T(n) = 2T(\sqrt{n}) + \log_2 n`$, đặt $`m = \log_2 n`$ ($`n = 2^m`$) và $`S(m) = T(2^m)`$:

```math
S(m) = 2S\!\left(\frac{m}{2}\right) + m \implies S(m) = \Theta(m \log m) \implies T(n) = \Theta(\log n \log\log n)
```

---

### 3.2 Phân tích khấu hao (Amortized Analysis) & Phương pháp thế năng

Nguồn: [OI Wiki — Amortized Complexity](https://oi-wiki.org/basic/amortized-complexity/), [DSU Complexity](https://oi-wiki.org/ds/dsu-complexity/), [Splay](https://oi-wiki.org/ds/splay/), [ODT](https://oi-wiki.org/ds/odt/), và Tuyển tập Luận văn Đội tuyển Quốc gia Trung Quốc.

Phân tích khấu hao chứng minh một cận **tất định trong trường hợp xấu nhất** trên *mọi* dãy $m$ thao tác bất kỳ (hoàn toàn không dùng yếu tố ngẫu nhiên).

#### A. Phương pháp thế năng (Định lý Tổng rút gọn)

Gọi $`D_0, D_1, \dots, D_m`$ là dãy trạng thái của cấu trúc dữ liệu với chi phí thực tế của từng thao tác là $`c_1, \dots, c_m`$. Chọn một hàm thế năng $`\Phi: \mathcal{S} \to \mathbb{R}`$ và định nghĩa chi phí khấu hao của thao tác thứ $i$ là:

```math
\hat{c}_i = c_i + \Phi(D_i) - \Phi(D_{i-1})
```

Cộng từ $i = 1$ đến $m$ ta thu được tổng rút gọn:

```math
\sum_{i=1}^{m} c_i = \sum_{i=1}^{m} \hat{c}_i + \Phi(D_0) - \Phi(D_m)
```

Mỗi khi $`\Phi(D_m) \ge \Phi(D_0)`$ (thường đảm bảo bằng cách chọn $`\Phi(D_0) = 0`$ và $`\Phi(D_i) \ge 0`$ với mọi $i$), ta có cận trên tất định $`\sum_{i=1}^m c_i \le \sum_{i=1}^m \hat{c}_i`$.

#### B. Disjoint Set Union: Chứng minh $`O(m \alpha(n))`$ của Tarjan–Seidel

Định nghĩa hàm Ackermann $`A_0(j) = j + 1`$ và $`A_k(j) = A_{k-1}^{(j+1)}(j)`$, cùng hàm nghịch đảo Ackermann $`\alpha(n) = \min\{k \ge 1 : A_k(1) \ge n\}`$ (do đó $`\alpha(n) \le 4`$ với mọi $`n \le 2^{65536}`$).

Khi kết hợp **Gộp theo hạng + Nén đường đi**, mỗi nút $x$ có hạng $`r(x)`$ tăng ngặt dọc theo con trỏ cha: $`r(p(x)) > r(x)`$. Với mỗi nút không phải gốc $x$ có $`r(x) \ge 1`$, định nghĩa:

```math
\text{level}(x) = \max\{k \ge 0 : r(p(x)) \ge A_k(r(x))\}, \qquad \text{iter}(x) = \max\{i \ge 1 : r(p(x)) \ge A_{\text{level}(x)}^{(i)}(r(x))\}
```

Gán cho mỗi nút thế năng:

```math
\phi(x) = \begin{cases}
\alpha(n) \cdot r(x), & \text{if } x \text{ is a root or } r(x) = 0 \\
(\alpha(n) - \text{level}(x)) \cdot r(x) - \text{iter}(x), & \text{otherwise}
\end{cases}
```

và tổng thế năng $`\Phi = \sum_{x=1}^n \phi(x) \ge 0`$.

- **Chi phí phép Union:** Nối gốc $x$ xuống dưới gốc $y$ chỉ làm tăng thế năng của $y$ (nếu $`r(y)`$ tăng thêm $1$, thì $`\Delta \Phi \le \alpha(n)`$), nên chi phí khấu hao của phép gộp là $`O(\alpha(n))`$.
- **Chi phí phép Find:** Dọc theo đường đi find độ dài $`\ell`$ được nén, phân hoạch các nút thành nhóm các nút *cuối cùng* mang bậc `level` của chúng trên đường đi (tối đa $`\alpha(n) + 1`$ nút như vậy) và nhóm các nút còn lại. Với mọi nút không phải cuối cùng $x$ có tổ tiên $y$ cùng bậc $k$:
  - $`r(p(x)) \ge A_k^{(\text{iter}(x))}(r(x))`$ và $`r(p(y)) \ge A_k(r(y)) \ge A_k(r(p(x)))`$, nên sau khi nén đường đi đặt $`p'(x)`$ về gốc, ta có $`r(p'(x)) \ge A_k^{(\text{iter}(x)+1)}(r(x))`$.
  - Do đó hoặc `iter(x)` tăng ít nhất $1$ (làm giảm $`\phi(x)`$ đi $1$), hoặc `iter(x)` chạm ngưỡng $`r(x) + 1`$, buộc `level(x)` tăng ít nhất $1$ (làm giảm $`\phi(x)`$ ít nhất $1$).
- Vì vậy, mọi bước vượt ngoài $`\alpha(n) + 1`$ nút cuối-mỗi-bậc đều được chi trả bởi mức giảm $`-1`$ của $`\Phi`$, chứng minh tổng độ phức tạp thời gian $`O(m \alpha(n))`$. *(Nếu không gộp theo hạng, chỉ nén đường đi sẽ suy biến thành $`O(m \log_{1+m/n} n)`$ khấu hao.)*

#### C. Bổ đề Truy cập của Splay Tree (Sleator–Tarjan 1985 & 董炜隽 2018)

Gọi $`s(x)`$ là kích thước cây con gốc $x$, $`r(x) = \lfloor \log_2 s(x) \rfloor`$, và $`\Phi(T) = \sum_{x \in T} r(x)`$. Nhờ tính lõm của $`\log_2`$: với các số thực dương $`a + b \le c`$, bất đẳng thức AM-GM cho $`ab \le (c/2)^2`$, suy ra:

```math
\log_2 a + \log_2 b \le 2 \log_2 c - 2
```

Trong phép xoay **Zig-Zig** (đưa $x$ vượt qua cha $p$ và ông $g$), chỉ có $`r(x), r(p), r(g)`$ thay đổi, với $`r'(x) = r(g)`$, $`r'(p) \le r'(x)`$, và $`s(x) + s'(g) \le s'(x)`$. Áp dụng bất đẳng thức tính lõm cho $`a = s(x), b = s'(g), c = s'(x)`$ ta được $`r(x) + r'(g) \le 2r'(x) - 2`$. Chi phí xoay thực tế bằng $2$ bị **triệt tiêu hoàn toàn** bởi số hạng $-2$:

```math
\hat{c}_{\text{zig-zig}} = 2 + (r'(x) + r'(p) + r'(g)) - (r(x) + r(p) + r(g)) \le 3(r'(x) - r(x))
```

Phép triệt tiêu tương tự cũng đúng với **Zig-Zag**, trong khi **Zig** (xảy ra tối đa một lần) thỏa $`\hat{c}_{\text{zig}} \le 1 + 3(r'(x) - r(x))`$. Cộng dồn dọc toàn bộ đường splay lên gốc $t$ tạo tổng rút gọn:

```math
\hat{c}_{\text{splay}}(x) \le 3(r(t) - r(x)) + 1 = O(\log n)
```

Trong luận văn 《浅谈Splay与Treap的性质及其应用》 (IOI 2018 中国国家集训队论文集), **董炜隽 (2018)** đối chiếu chứng minh thế năng khấu hao tất định này với **Treap**, nơi cận $`O(\log n)`$ là cận *kỳ vọng* thông qua tính tuyến tính của kỳ vọng (Mục 3.5).

#### D. Khấu hao Đoạn màu / ODT (颜色段均摊)

Duy trì các đoạn đơn sắc cực đại trong `std::set`, với thế năng $`\Phi`$ bằng số lượng đoạn hiện có. Mỗi phép gán đoạn `assign(l, r, v)` tách tối đa $2$ đoạn ở hai biên ($`\Delta\Phi \le +2`$), xóa $k$ đoạn nằm bên trong ($`\Delta\Phi = -k`$, chi trả cho $`O(k \log n)`$ thao tác xóa), và chèn thêm $1$ đoạn. Do đó dãy thao tác **chỉ gồm gán đoạn** chạy trong thời gian tất định $`O((n + q)\log n)`$. *(Cảnh báo: việc thêm các truy vấn không gom đoạn như cộng đoạn sẽ phá vỡ cận thế năng trước dữ liệu đối kháng, khiến ODT chỉ còn hiệu quả trên dữ liệu ngẫu nhiên đều với thời gian kỳ vọng $`O(q \log\log n)`$.)*

#### E. Các Bước đột phá về Thế năng trong Luận văn Đội tuyển Quốc gia Trung Quốc

1. **Segment Tree Beats — 吉如一 (2016), 《区间最值操作与历史最值问题》 (IOI 2016 国家集训队论文集):**
   - Thao tác: cập nhật đoạn `chmin(l, r, v)` gán $`a_i \leftarrow \min(a_i, v)`$. Mỗi nút lưu giá trị lớn nhất `mx`, giá trị lớn thứ hai ngặt `se`, và số lượng `cnt` phần tử đạt `mx`.
   - Quy tắc cắt tỉa: nếu `v >= mx`, thoát ngay; nếu `se < v < mx`, cập nhật lười `sum -= cnt * (mx - v)` và đặt `mx = v` trong $O(1)$; ngược lại (`v <= se`), đệ quy xuống cả hai con.
   - **Chứng minh thế năng lớp nhãn (chỉ có `chmin`):** Đặt $`\Phi`$ là số lớp nhãn giá trị lớn nhất phân biệt trên các nút của cây (tương đương $`\sum_u \mathbf{1}[\max(u) \neq \max(\text{parent}(u))]`$). Mỗi lời gọi `chmin` tách tối đa $`O(\log n)`$ nút biên (làm tăng $`\Phi`$ thêm $`O(\log n)`$), trong khi mỗi bước đệ quy bắt buộc (`v <= se`) gộp ít nhất hai lớp nhãn phân biệt trong cây con, làm giảm $`\Phi`$ ít nhất $1$. Tổng độ phức tạp: $`O((n + m)\log n)`$.
   - **Thế năng có trọng số độ sâu (`chmin` + cộng đoạn):** Phép cộng đoạn có thể tách các lớp nhãn tại $`O(\log n)`$ nút biên ở độ sâu lên tới $`\log n`$. Gắn trọng số độ sâu vào thế năng $`\Phi = \sum_u \text{depth}(u) \cdot \mathbf{1}[\max(u) \neq \max(\text{parent}(u))]`$ chứng minh độ phức tạp thời gian khấu hao $`O((n + m)\log^2 n)`$.

2. **Kinetic Tournament Tree (KTT) — 李白天 (2020), 《浅谈函数最值的动态维护》 (IOI 2020 国家集训队论文集):**
   - Kết nối bài toán duy trì đường bao hàm động với **dãy Davenport–Schinzel** $`\lambda_s(n)`$ (số đoạn tối đa của đường bao trên của $n$ hàm đôi một cắt nhau tối đa $s$ lần: $`\lambda_1(n) = n`$, $`\lambda_2(n) = 2n - 1`$, $`\lambda_3(n) = \Theta(n\alpha(n))`$).
   - Với các hàm tuyến tính $`k_i x + b_i`$ dưới các phép tăng toàn cục đơn điệu của $x$, KTT định nghĩa thế năng nút là số nghịch thế theo thứ tự hệ số góc trong cây đấu loại; mỗi lần "đảo ngôi" (defeat / meltdown) đẩy đường thẳng dốc hơn lên trên và làm giảm ngặt thế năng, đạt độ phức tạp thời gian khấu hao $`O((n + q)\log^2 n)`$ (hoặc $`O(n \log^3 n)`$ khi có cập nhật đoạn).

3. **Dựng Cây hậu tố Trực tuyến — 代晨昕 (2021), 《后缀树的构建》 (IOI 2021 国家集训队论文集, §4.3):**
   - Chứng minh thuật toán Ukkonen dựng cây hậu tố trực tuyến chạy trong thời gian khấu hao $O(n)$ bất chấp vòng lặp mở rộng từng ký tự có thể tốn $O(n)$ trong trường hợp xấu nhất, bằng cách định nghĩa thế năng $`\Phi`$ theo độ sâu nút hoạt động / vị trí con trỏ suffix-link: mỗi bước nhảy suffix-link làm giảm ngặt độ sâu hoạt động ít nhất $1$, trong khi mỗi ký tự thêm vào chỉ làm tăng độ sâu này tối đa $1$.

---

### 3.3 Tổng Số học & Các Cận

Nguồn: [OI Wiki — Sqrt Decomposition (Number Theory)](https://oi-wiki.org/math/number-theory/sqrt-decomposition/) và [OI Wiki — Sieve](https://oi-wiki.org/math/number-theory/sieve/).

#### A. Chuỗi điều hòa & Vòng lặp duyệt Bội số

```math
H_n = \sum_{k=1}^{n} \frac{1}{k} = \ln n + \gamma + O\!\left(\frac{1}{n}\right), \qquad \gamma \approx 0.5772156649
```

**Phác thảo chứng minh (Tiêu chuẩn tích phân):** Vì $`f(x) = 1/x`$ nghịch biến ngặt trên $`[1, \infty)`$, so sánh với tổng Riemann cho ta $`\ln(n+1) < H_n < 1 + \ln n`$.

- **Hệ quả trực tiếp:** Duyệt mọi bội số $`j = i, 2i, \dots \le n`$ cho từng $`1 \le i \le n`$ thực hiện tổng cộng $`\sum_{i=1}^n \lfloor n/i \rfloor \le n H_n = \Theta(n \log n)`$ lần lặp.

#### B. Định lý Mertens thứ hai & Sàng nguyên tố

```math
\sum_{p \le n,\; p \text{ prime}} \frac{1}{p} = \ln\ln n + M + O\!\left(\frac{1}{\ln n}\right), \qquad M \approx 0.261497
```

- **Sàng Eratosthenes:** Đánh dấu $`\sum_{p \le n} \lfloor n/p \rfloor = \Theta(n \log\log n)`$ lượt. *(Dừng vòng lặp ngoài tại $`\sqrt{n}`$ chỉ cải thiện hằng số; cận tiệm cận vẫn là $`\Theta(n \log\log n)`$.)*
- **Sàng tuyến tính Euler:** Thăm mỗi hợp số $x$ **đúng một lần** thông qua ước nguyên tố nhỏ nhất của nó, đạt đúng $O(n)$.

#### C. Chia khối theo Thương nguyên (整除分块): Bổ đề $`2\sqrt{n}`$

**Định lý:** Tập hợp $`Q(n) = \{\lfloor n / i \rfloor : 1 \le i \le n\}`$ có kích thước tối đa $`2\lfloor \sqrt{n} \rfloor`$.

- **Chứng minh:** Chia miền $`i \in [1, n]`$ tại ngưỡng $`s = \lfloor \sqrt{n} \rfloor`$:
  1. Với $`1 \le i \le s`$, chỉ có tối đa $s$ đầu vào $i$, tạo ra tối đa $s$ thương nguyên phân biệt.
  2. Với $`i > s`$, ta có $`\lfloor n / i \rfloor \le \lfloor n / (s + 1) \rfloor \le s`$, nên thương nguyên nằm trong tập $`\{1, 2, \dots, s\}`$, cho tối đa $s$ giá trị phân biệt.
  Tổng số thương nguyên phân biệt $`\le 2s = 2\lfloor \sqrt{n} \rfloor`$.
- **Đầu mút phải của khối:** Với đầu mút trái $`l \le n`$ có thương $`q = \lfloor n / l \rfloor`$, giá trị $r$ lớn nhất thỏa $`\lfloor n / r \rfloor = q`$ là $`r = \lfloor n / q \rfloor`$.
- **Mở rộng nhiều chiều:** Với cặp $`(\lfloor n/i \rfloor, \lfloor m/i \rfloor)`$, bước nhảy $`r = \min(\lfloor n / \lfloor n/l \rfloor \rfloor, \lfloor m / \lfloor m/l \rfloor \rfloor)`$ sinh tối đa $`2(\sqrt{n} + \sqrt{m})`$ khối.

#### D. Các cận của Hàm số ước $`d(n)`$

- **Bậc trung bình:** $`\frac{1}{n} \sum_{k=1}^n d(k) = \ln n + (2\gamma - 1) + O(n^{-1/2})`$.
- **Cận trên trường hợp xấu nhất:** $`d(n) = O(n^\varepsilon)`$ với mọi $`\varepsilon > 0`$; trong thực tế bị chặn bởi các số siêu hợp: $`\max_{n \le 10^6} d(n) = 240`$, $`\max_{n \le 10^9} d(n) = 1344`$, $`\max_{n \le 10^{18}} d(n) = 103680`$ (thường ước lượng xấp xỉ $`O(n^{1/3})`$).

---

### 3.4 Các Chứng minh Đếm Cấu trúc & Tổ hợp

Nguồn: [OI Wiki — DSU on Tree](https://oi-wiki.org/graph/dsu-on-tree/) và [OI Wiki — Block Decomposition](https://oi-wiki.org/ds/block/).

#### A. Gộp nhỏ vào lớn & DSU on Tree (Bổ đề Gấp đôi)

Khi gộp hai tập $A, B$ bằng cách chèn từng phần tử của tập nhỏ hơn vào tập lớn hơn:
- Mỗi phần tử $x$ bị di chuyển đều đi từ tập kích thước $s$ sang tập kích thước $`\ge 2s`$.
- Vì kích thước hợp cuối cùng không vượt quá $n$, $x$ chỉ bị di chuyển tối đa $`\lfloor \log_2 n \rfloor`$ lần.
- Tổng số thao tác chèn phần tử trên mọi phép gộp: $`\le n \log_2 n`$, đạt $`O(n \log n)`$ nếu mỗi thao tác chèn tốn $O(1)$ (hoặc $`O(n \log^2 n)`$ với `std::set` / `std::map`).

Trong **DSU on Tree**, chọn con có kích thước cây con lớn nhất làm **con nặng** đảm bảo mọi cạnh nhẹ $(u, v)$ thỏa $`2 \cdot \text{sz}(v) \le \text{sz}(u)`$. Mọi đường đi từ gốc tới lá cắt qua tối đa $`\lfloor \log_2 n \rfloor`$ cạnh nhẹ, nên mỗi đỉnh bị thêm vét cạn tối đa $`\lfloor \log_2 n \rfloor + 1`$ lần (tổng $`O(n \log n)`$).

#### B. Cái túi trên cây: Chứng minh Chính xác $`O(n^2)`$ và Giới hạn sức chứa $`O(nk)`$

Việc gộp bảng DP con `dp[u]` (kích thước tích lũy hiện tại $`\text{sz}_{\text{acc}}(u)`$) và `dp[v]` (kích thước $`\text{sz}(v)`$) trông như bậc ba vì có ba vòng lặp lồng nhau.

**1. Chứng minh không giới hạn sức chứa ($`O(n^2)`$):**
Mỗi lần lặp bên trong tương ứng song ánh với một cặp đỉnh không có thứ tự $(x, y)$ trong đó $x$ thuộc các cây con đã gộp trước đó của $u$ và $y$ thuộc cây con của $v$. **Tổ tiên chung gần nhất (LCA) duy nhất** của chúng là $u$. Vì mọi cặp đỉnh trên cây có đúng một LCA duy nhất:

```math
\sum_{u=1}^{n} \sum_{v \in \text{ch}(u)} \text{sz}_{\text{acc}}(u) \cdot \text{sz}(v) = \binom{n}{2} = \frac{n(n-1)}{2} = O(n^2)
```

**2. Chứng minh giới hạn sức chứa ($`O(nk)`$ khi sức chứa bị chặn bởi $k$):**
Chặn chặt các vòng lặp bên trong tại `min(sz_acc, k)` và `min(sz_v, k)`, và cập nhật `sz_acc += sz_v` **sau** vòng lặp gộp. Chia mọi phép gộp $(A, B)$ thành ba trường hợp:

1. **Cả $`|A| \ge k`$ và $`|B| \ge k`$:** Có tối đa $`\lfloor n/k \rfloor`$ cây con rời nhau đạt kích thước $`\ge k`$. Quá trình gộp chúng tạo thành một cây nhị phân có tối đa $`n/k - 1`$ phép gộp, mỗi phép tốn $`k^2`$, cho tổng chi phí $`O((n/k) \cdot k^2) = O(nk)`$.
2. **Một phía $`\ge k`$, phía kia $< k$:** Giả sử $`|A| \ge k`$ và $`|B| < k`$. Phía nhỏ $B$ bị hấp thụ vào một thành phần lớn ($`\ge k`$) và **không bao giờ** đóng vai trò phía nhỏ lần nào nữa! Do đó $`\sum |B| \le n`$, và tổng chi phí trên mọi phép gộp loại này là $`O(k \sum |B|) = O(nk)`$.
3. **Cả $`|A| < k`$ và $`|B| < k`$:**
   - Nếu $`|A| + |B| \ge k`$, phép gộp này sinh ra một thành phần mới có kích thước $`\ge k`$, điều này xảy ra tối đa $`n/k`$ lần, tốn $`O((n/k) \cdot k^2) = O(nk)`$.
   - Nếu $`|A| + |B| < k`$, quy mỗi lần lặp về cặp LCA duy nhất $(x, y)$. Trên thứ tự trải phẳng DFS, cả $x$ và $y$ cùng nằm trong một khối liên tiếp kích thước $< k$, nên mỗi đỉnh $x$ chỉ có thể ghép cặp với tối đa $k - 1$ đỉnh đứng trước nó trong các phép gộp dạng này, cho tổng tối đa $`n(k - 1) = O(nk)`$ lần lặp.

Cộng cả ba trường hợp chứng minh độ phức tạp thời gian trường hợp xấu nhất chặt $O(nk)$.

#### C. Cân bằng AM-GM & Bổ đề Tổng phân biệt $`\sqrt{2S}`$

- **Cân bằng AM-GM:** Với $`T(B) = A \cdot B + C / B`$ ($`A, C > 0`$), AM-GM cho $`T(B) \ge 2\sqrt{AC}`$, đạt dấu bằng tại $`B^* = \sqrt{C/A}`$.
- **Bổ đề Tổng phân biệt:** Nếu các số nguyên dương $`s_1, \dots, s_m`$ thỏa mãn $`\sum_{i=1}^m s_i = S`$, thì số giá trị **phân biệt** trong $`\{s_i\}`$ không vượt quá $`\lfloor \sqrt{2S} \rfloor`$.
  - *Chứng minh:* Nếu có $d$ số nguyên dương phân biệt, tổng của chúng ít nhất là $`1 + 2 + \dots + d = \frac{d(d+1)}{2} \le S \implies d < \sqrt{2S}`$.
  - *Ứng dụng:* So khớp xâu trên từ điển có tổng độ dài $S$ (tối đa $`\sqrt{2S}`$ độ dài phân biệt), bài toán cái túi tổng tập con với tổng trọng số $S$ (gom phần tử trùng + tách nhị phân đạt $`O(S\sqrt{S})`$ hoặc bitset $`O(S\sqrt{S}/w)`$).

#### D. Liệt kê Tam giác Đồ thị vô hướng: Chứng minh Định hướng theo bậc $`O(m\sqrt{m})`$

Định hướng mọi cạnh vô hướng $(u, v)$ từ đỉnh có bậc nhỏ hơn sang đỉnh có bậc lớn hơn (nếu bằng bậc thì theo chỉ số đỉnh nhỏ hơn). Đồ thị thu được là một DAG.

**Khẳng định:** Mọi đỉnh $u$ đều có bậc ra $`\text{deg}^+(u) \le \sqrt{2m}`$.

- **Chứng minh bằng phản chứng:** Giả sử $`\text{deg}^+(u) > \sqrt{2m}`$. Vì mọi đỉnh kề ra $v$ của $u$ đều thỏa $`\deg(v) \ge \deg(u) \ge \text{deg}^+(u) > \sqrt{2m}`$, cộng bậc của tất cả các đỉnh kề ra của $u$ ta được:

```math
2m = \sum_{w \in V} \deg(w) \ge \sum_{v \in N^+(u)} \deg(v) > \sqrt{2m} \cdot \sqrt{2m} = 2m
```

Vô lý! Vậy $`\text{deg}^+(u) \le \sqrt{2m}`$ với mọi đỉnh $u$.

Duyệt mọi cạnh có hướng $(u, v)$ và mọi đỉnh kề ra $`w \in N^+(v)`$ để kiểm tra xem cạnh $(u, w)$ có tồn tại hay không sẽ thăm mỗi chu trình độ dài 3 **đúng một lần** trong tổng thời gian:

```math
\sum_{(u, v) \in E} \text{deg}^+(v) \le \sum_{(u, v) \in E} \sqrt{2m} = m\sqrt{2m} = O(m\sqrt{m})
```

---

### 3.5 Phân tích Độ phức tạp Xác suất & Ngẫu nhiên

Nguồn: [OI Wiki — Random Incremental](https://oi-wiki.org/geometry/random-incremental/), 董炜隽 (2018), 刘家骅 (2007), và 顾研 (2008).

#### A. Tính tuyến tính của Kỳ vọng (KHÔNG cần Độc lập!)

Với **mọi** biến ngẫu nhiên $`X_1, \dots, X_n`$ (kể cả phụ thuộc chặt chẽ với nhau):

```math
\mathbb{E}\!\left[\sum_{i=1}^{n} X_i\right] = \sum_{i=1}^{n} \mathbb{E}[X_i]
```

- **Quicksort ngẫu nhiên / Độ sâu kỳ vọng của Treap (董炜隽, 2018):** Gọi $`X_{i, j} \in \{0, 1\}`$ là biến chỉ thị xem phần tử nhỏ thứ $i$ và nhỏ thứ $j$ ($i < j$) có được so sánh trong Quicksort hay không (tương đương, $i$ có là tổ tiên của $j$ trong Treap hay không). Với hoán vị độ ưu tiên ngẫu nhiên, $i$ và $j$ được so sánh khi và chỉ khi $i$ hoặc $j$ có độ ưu tiên nhỏ nhất trong đoạn $`\{i, i+1, \dots, j\}`$, xảy ra với xác suất $`\frac{2}{j - i + 1}`$. Theo tính tuyến tính của kỳ vọng:

```math
\mathbb{E}[\text{comparisons}] = \sum_{1 \le i < j \le n} \frac{2}{j - i + 1} = \sum_{k=2}^{n} \frac{2(n - k + 1)}{k} = 2(n+1) H_n - 4n = \Theta(n \log n)
```

Tương tự, với một nút Treap có hạng $i$ (tính gốc có độ sâu 1), $`\mathbb{E}[\text{depth}(i)] = \sum_{j=1}^{n} \frac{1}{|i - j| + 1} = H_i + H_{n-i+1} - 1 = O(\log n)`$.

#### B. Phân tích ngược Seidel — Đường tròn bao nhỏ nhất $O(n)$ của Welzl

Như trình bày chi tiết trong **刘家骅 (2007)** và **顾研 (2008)**, ta hoán vị ngẫu nhiên $n$ điểm $`p_1, \dots, p_n`$ và duy trì đường tròn bao nhỏ nhất $`C_i`$ của tập $`\{p_1, \dots, p_i\}`$.

- **Câu hỏi ngược:** Cố định tập *không thứ tự* $`S_i = \{p_1, \dots, p_i\}`$, mỗi điểm trong $i$ điểm có xác suất ngang nhau (bằng $`1/i`$) là điểm $`p_i`$ được chèn sau cùng.
- Vì $`C_i`$ được xác định duy nhất bởi tối đa **3** điểm biên, việc bỏ $`p_i`$ làm thu nhỏ đường tròn (tức $`p_i \notin C_{i-1}`$) chỉ xảy ra nếu $`p_i`$ nằm trong số $`\le 3`$ điểm biên xác định đó, với xác suất không vượt quá $`3 / i`$.
- Áp dụng đúng lập luận ngược tương tự cho vòng lặp tầng 2 (xác suất $`2 / j`$ phải cập nhật đường tròn qua 2 điểm) và vòng lặp tầng 3 ($O(k)$):

```math
\mathbb{E}[T_2(i)] \le i + \sum_{j=1}^{i} \frac{2}{j} \cdot O(j) = O(i) \implies \mathbb{E}[T_1(n)] \le n + \sum_{i=1}^{n} \frac{3}{i} \cdot \mathbb{E}[T_2(i)] = O(n)
```

#### C. Bất đẳng thức Tập trung & Las Vegas so với Monte Carlo

- **Bất đẳng thức Markov:** Với $`X \ge 0`$ và $a > 0$, $`\Pr[X \ge a] \le \mathbb{E}[X] / a`$.
- **Cận Chernoff (Dạng nhân):** Với các biến độc lập $`X_i \in \{0, 1\}`$ có $`\mu = \mathbb{E}[\sum X_i]`$ và $`\delta > 0`$:

```math
\Pr\!\left[\sum X_i \ge (1 + \delta)\mu\right] \le \exp\!\left(-\frac{\delta^2 \mu}{2 + \delta}\right)
```

- **Las Vegas so với Monte Carlo (刘家骅, 2007):** Thuật toán Las Vegas (Quicksort, Treap, Welzl) *luôn cho kết quả đúng* và có thời gian chạy ngẫu nhiên; thuật toán Monte Carlo (Miller–Rabin, kiểm tra tích ma trận Freivalds) có thời gian chạy tất định và sai số một phía $`\varepsilon`$, giảm theo hàm mũ còn $`\varepsilon^k`$ qua $k$ phép thử độc lập.

---

### 3.6 Cận dưới Lý thuyết Thông tin

Nguồn: Đối chiếu từ [CP-Algorithms](https://cp-algorithms.com/).

Mọi thuật toán sắp xếp tất định dựa trên so sánh trên $n$ phần tử phân biệt đều tương ứng với một cây quyết định nhị phân có ít nhất $n!$ lá (mỗi lá ứng với một hoán vị). Do đó chiều cao trong trường hợp xấu nhất ít nhất là $`\lceil \log_2(n!) \rceil`$. Áp dụng **công thức xấp xỉ Stirling**:

```math
n! = \sqrt{2\pi n}\left(\frac{n}{e}\right)^n \left(1 + \Theta\!\left(\frac{1}{n}\right)\right) \implies \log_2(n!) = n \log_2 n - n \log_2 e + \Theta(\log n) = \Omega(n \log n)
```

Cận dưới này lý giải *tại sao* các thuật toán sắp xếp $`O(n)`$ (Counting Sort, Radix Sort) bắt buộc phải bước ra ngoài mô hình so sánh bằng cách khai thác miền khóa nguyên bị chặn.

---

## 4. Biến thể, Mở rộng & Tối ưu Hằng số

### 4.1 Chọn Kích thước khối Phi chuẩn & Đa tầng (徐明宽, 2017)

Trong 《非常规大小分块算法初探》 (IOI 2017 国家集训队论文集), **徐明宽 (2017)** chỉ ra rằng việc đặt kích thước khối $`B = \sqrt{n}`$ một cách máy móc thường không tối ưu khi chi phí cập nhật, chi phí truy vấn hoặc số lượng thao tác ($n$ so với $q$) bất đối xứng:

- **AM-GM bất đối xứng:** Nếu tổng chi phí là $`c_1 A \cdot B + c_2 C / B`$, điểm tối ưu thực sự là $`B^* = \sqrt{\frac{c_2 C}{c_1 A}}`$. Chẳng hạn, với $q$ truy vấn trên mảng độ dài $n$ có chi phí $`n B + q \cdot (n / B)`$, chọn $`B = \sqrt{q}`$ cho ra $`O(n\sqrt{q})`$, trong khi $`B = \sqrt{n}`$ suy biến thành $`O(q\sqrt{n})`$ khi $`q \gg n`$!
- **Cân bằng ba biến (Thuật toán Mo có cập nhật $`n^{2/3}`$):** Với thuật toán Mo thêm chiều thời gian $t$, sắp xếp theo `(l / B, r / B, t)` cho chi phí $`O(n B + q B + \frac{n^2 q}{B^2})`$. Cân bằng $`q B = n^2 q / B^2`$ cho $`B = n^{2/3}`$ và tổng thời gian $`O(n^{2/3} q + n^{5/3})`$ (khi $n = q$ là $`O(n^{5/3})`$).
- **Căn bậc hai lệch log ($`\sqrt{n \log n}`$):** Khi một phía chịu thêm thừa số $`\log n`$ (ví dụ tìm kiếm nhị phân hoặc cây Fenwick trong khối), cân bằng $`B \log n = n / B`$ cho $`B = \sqrt{n / \log n}`$ và tổng chi phí $`O(\sqrt{n \log n})`$ mỗi thao tác (gặp trong CF 1039D).

### 4.2 Vì sao Chứng minh Khấu hao Sụp đổ khi có Bền vững (Persistence) & Hoàn tác (Rollback)

Một cạm bẫy cấu trúc cực kỳ quan trọng trong lập trình thi đấu: **độ phức tạp khấu hao KHÔNG bảo toàn dưới cấu trúc dữ liệu bền vững hoặc hoàn tác tùy ý!**

- **Cách tấn công:** Giả sử đối thủ kích hoạt một bước đắt $`O(n)`$ (vốn chỉ đạt khấu hao $`O(\log n)`$ vì nó triệt tiêu $`\Theta(n)`$ đơn vị thế năng $`\Phi`$), sau đó hoàn tác về trạng thái trước thao tác và lặp lại đúng thao tác đó $q$ lần. Tổng rút gọn $`\sum (\Phi(D_i) - \Phi(D_{i-1}))`$ không còn triệt tiêu nữa — tổng thời gian bùng nổ lên $`O(nq)`$.
- **Cách khắc phục:**
  - *DSU có hoàn tác (DSU with Rollback):* Bỏ nén đường đi (vốn là khấu hao) và **chỉ giữ Gộp theo kích thước/hạng**, đạt **trường hợp xấu nhất** $`O(\log n)`$ mỗi thao tác find/union và hoàn tác $O(1)$ qua ngăn xếp.
  - *Cây BST bền vững (Persistent BSTs):* Tuyệt đối không làm Splay Tree bền vững; hãy dùng **FHQ-Treap** (kỳ vọng $`O(\log n)`$ mỗi thao tác không cần khấu hao) hoặc **Cây cân bằng trọng số (Weight-Balanced Trees)** (trường hợp xấu nhất $`O(\log n)`$).

### 4.3 Thực tế về Tối ưu Hằng số & Tính cục bộ Bộ nhớ đệm trong `C++23`

1. **`std::swap` so với Sao chép trong Gộp nhỏ vào lớn:** Trong `C++11/23`, `std::swap(a, b)` trên `std::vector`, `std::set`, và `std::map` tốn $O(1)$ (hoán đổi con trỏ nội bộ). Viết `a = b` hoặc quên `std::move` biến $O(1)$ thành $`O(|b|)`$ và âm thầm phá hỏng chứng minh $`O(n \log n)`$!
2. **Test Anti-Hash trên Codeforces:** `std::unordered_map` chỉ có thời gian *kỳ vọng* $O(1)$ dưới hàm băm ngẫu nhiên; hàm băm số nguyên mặc định của `GCC` là hàm đồng nhất, dễ dàng bị hack trên Codeforces thành $`O(n^2)`$ `TIME_LIMIT_EXCEEDED`. Luôn dùng hàm băm tùy chỉnh `splitmix64` khởi tạo seed từ `std::chrono::steady_clock::now()`.
3. **Tính cục bộ bộ nhớ đệm (Cache Locality) so với Thừa số Log:** Trên CPU hiện đại, một thuật toán mảng phẳng $`O(n\sqrt{n})`$ truy cập bộ nhớ tuần tự thường chạy nhanh hơn một cấu trúc $`O(n \log^2 n)`$ nhảy con trỏ liên tục khi $`n \le 2 \times 10^5`$.

---

## 5. Cài đặt Tham khảo Chuẩn mực (`C++23`) & Hàng rào Phòng tránh Lỗi

Bộ mã `C++23` độc lập dưới đây cài đặt bốn thành phần cơ sở có chứng minh độ phức tạp chặt chẽ nhắm thẳng vào các tag yếu của bạn (`segment trees`, `graphs`, `trees`, `math`) kèm sẵn khung kiểm thử sinh test ngẫu nhiên (stress test) đối chiếu từng thành phần với thuật toán vét cạn (brute-force):

1. **Chia khối theo thương nguyên (`sum_floor_quotients`)** — $`O(\sqrt{n})`$ có chốt chặn chia cho 0 và chống tràn số bằng `__int128`.
2. **Cái túi trên cây giới hạn sức chứa (`tree_knapsack_nk`)** — chặt $`O(nk)`$ với bất biến cập nhật `sz[u] += sz[v]` sau khi gộp.
3. **Đếm tam giác bằng định hướng theo bậc (`count_triangles_m_sqrt_m`)** — định hướng DAG $`O(m\sqrt{m})`$.
4. **Segment Tree Beats (`SegTreeBeatsChmin`)** — thao tác `chmin` + tổng đoạn của 吉如一 (2016) trong thời gian khấu hao $`O((n+q)\log n)`$.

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

// 1. Chia khoi theo thuong nguyen: tinh sum_{i=1..n} floor(n / i) trong O(sqrt(n)).
// Chung minh: |{floor(n / i) : 1 <= i <= n}| <= 2 * floor(sqrt(n)).
i128 sum_floor_quotients(i64 n) {
    i128 ans = 0;
    for (i64 l = 1; l <= n;) {
        i64 q = n / l;        // q >= 1 vi l <= n (chot chan chia cho 0)
        i64 r = n / q;        // r lon nhat sao cho floor(n / r) == q
        ans += static_cast<i128>(r - l + 1) * q;
        l = r + 1;
    }
    return ans;
}

// 2. Cai tui tren cay gioi han suc chua trong dung O(n * k) (dem cap LCA + chung minh 3 truong hop).
// Tra ve tong trong so lon nhat cua tap dinh lien thong chua goc co kich thuoc <= k (chon nut phai chon cha).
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

            // BAT BIEN QUAN TRONG: can vong lap dung sz[u] va sz[v] cu TRUOC khi cap nhat sz[u] += sz[v]!
            for (int i = 1; i <= lim_u; ++i) {
                if (dp[u][i] == NEG_INF) continue;
                for (int j = 0; j <= lim_v && i + j <= k; ++j) {
                    if (dp[v][j] == NEG_INF) continue;
                    nxt[i + j] = std::max(nxt[i + j], dp[u][i] + dp[v][j]);
                }
            }
            nxt[0] = 0;
            dp[u] = std::move(nxt);
            sz[u] += sz[v];  // Cap nhat SAU vong lap gop de bao toan can O(nk)
        }
    };

    dfs(dfs, 1, 0);
    i64 best = 0;
    for (i64 x : dp[1]) best = std::max(best, x);
    return best;
}

// 3. Liet ke tam giac do thi vo huong trong O(m * sqrt(m)) bang DAG dinh huong theo bac.
// Chung minh: dinh huong tu bac nho sang bac lon (bang bac theo chi so) dam bao deg+(u) <= sqrt(2m).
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

// 4. Segment Tree Beats (Ji Ruyi, 2016): cap nhat doan chmin(l, r, v) + tong doan trong O((n + q) log n).
// The nang Phi = so lop nhan gia tri lon nhat phan biet tren cac nut cua cay.
class SegTreeBeatsChmin {
    static constexpr i64 NEG_INF = std::numeric_limits<i64>::lowest() / 4;

    struct Node {
        i64 sum = 0;
        i64 mx = NEG_INF;   // gia tri lon nhat trong doan
        i64 se = NEG_INF;   // gia tri lon thu hai NGAT (< mx)
        int cnt = 0;        // so lan xuat hien cua mx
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
        // Dieu kien tien quyet: v > tr_[u].se (nam ngat giua se va mx)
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
    // 1. Kiem chung chia khoi thuong nguyen voi thuat toan vet can
    for (i64 n : {1LL, 2LL, 17LL, 1000LL, 12345LL}) {
        i128 brute = 0;
        for (i64 i = 1; i <= n; ++i) brute += n / i;
        assert(sum_floor_quotients(n) == brute);
    }

    // 2. Kiem chung cai tui tren cay gioi han suc chua tren cay nho (n = 6, k = 3)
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
        // Tap con chua goc kich thuoc <= 3 tot nhat: {1, 3, 6} -> 5 + 4 + 7 = 16
        assert(tree_knapsack_nk(n, k, adj, val) == 16);
    }

    // 3. Kiem chung dem tam giac dinh huong theo bac voi thuat toan vet can O(n^3)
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

    // 4. Kiem thu sinh test ngau nhien (stress test) Segment Tree Beats voi vet can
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

### Hàng rào Kiểm tra Cạm bẫy & Bất biến (Cá nhân hóa theo Lịch sử Verdict của `Raiden_Shougun`)

Do các verdict không đạt `AC` của bạn tập trung chủ yếu vào **`WRONG_ANSWER` (52/126)** cùng một số ít **`RUNTIME_ERROR` (4)** và **`TIME_LIMIT_EXCEEDED` (4)**, hãy rà soát danh sách kiểm tra này trước khi nộp bất kỳ lời giải nào dựa trên chứng minh độ phức tạp:

- **Hàng rào phòng tránh `WRONG_ANSWER` (52 verdict):**
  1. **Giá trị lớn thứ hai ngặt (`se < mx`):** Trong Segment Tree Beats, `se` BẮT BUỘC phải nhỏ hơn ngặt `mx` (khi `L.mx == R.mx`, lấy `se = max(L.se, R.se)`; không bao giờ để `se == mx`, nếu không điều kiện `v > se` sẽ không bao giờ kích hoạt và cây lặp vô hạn hoặc tính sai `sum`).
  2. **Thứ tự cập nhật Cái túi trên cây:** Không bao giờ ghi đè `dp[u]` tại chỗ theo chiều tăng dần hoặc cập nhật `sz[u] += sz[v]` trước vòng lặp gộp; cả hai đều làm sai lệch chuyển trạng thái và phá vỡ chứng minh $`O(nk)`$.
  3. **Tràn số 64-bit / 128-bit:** Các tổng chia khối thương nguyên như $`\sum_{i=1}^n (n \bmod i)`$ có thể chạm $`O(n^2) \approx 10^{18}`$–$`10^{20}`$ — hãy dùng `__int128` cho các tích trung gian trước khi lấy dư.
  4. **Kiểm thử sinh test ngẫu nhiên (stress test) trước khi nộp:** Trước khi nộp cây phân đoạn dùng thế năng hoặc cái túi trên cây, hãy viết một bộ kiểm tra ngẫu nhiên 20 dòng so với thuật toán vét cạn (brute-force) (như hàm `main()` ở trên) với $`n \le 20`$ để bắt lỗi thiếu `push()` hoặc lệch biên $`\pm 1`$.
- **Hàng rào phòng tránh `RUNTIME_ERROR` (4 verdict):**
  1. **Chốt chặn chia cho 0 trong chia khối thương nguyên:** Luôn đảm bảo `l <= n` (tức `n / l >= 1`) trước khi tính `r = n / (n / l)`; trong chia khối nhiều chiều với $`m < n`$, xử lý tường minh trường hợp `m / l == 0` để không bao giờ chia cho 0.
  2. **Khử cạnh trùng khi đếm tam giác:** Cạnh song song hoặc khuyên tự nối sẽ phá hỏng phép đếm tam giác trên đơn đồ thị; hãy lọc sạch cạnh đầu vào nếu đề bài cho phép đa đồ thị.
- **Hàng rào phòng tránh `TIME_LIMIT_EXCEEDED` (4 verdict):**
  1. **Không bao giờ sao chép container khi gộp nhỏ vào lớn:** Luôn viết `if (a.size() < b.size()) std::swap(a, b);` (hoán đổi con trỏ $O(1)$).
  2. **Tránh dùng `std::unordered_map` không có hàm băm ngẫu nhiên:** Trên Codeforces, thay bằng `std::vector` + nén tọa độ, hoặc `std::unordered_map` kèm hàm băm tùy chỉnh `splitmix64`.
  3. **Nhập xuất nhanh (Fast I/O):** Luôn thêm `std::ios::sync_with_stdio(false); std::cin.tie(nullptr);` và tránh dùng `std::endl`.

---

## 6. Bộ Bài tập Tuyển chọn theo Chủ đề (Thang Luyện tập Cá nhân hóa)

Toàn bộ **14 bài tập** dưới đây đã được đối chiếu với `data/cf_profile.json` (`solved_problem_ids`) với **0 bài trùng lặp** (các bài kinh điển đã giải gồm `438D`, `455D`, `484B`, `526F`, `997E` đều bị loại trừ hoàn toàn).

### Tầng 1: Nền tảng / Khởi động (Dưới dải mục tiêu — Cố định Cơ chế Chứng minh)

| Nền tảng & Mã bài | Rating / Độ khó | Biến thể / Kỹ thuật con được kiểm tra | Gợi ý khởi đầu 1 dòng (không tiết lộ lời giải) |
| --- | --- | --- | --- |
| [Codeforces 1350B — Orac and Models](https://codeforces.com/problemset/problem/1350/B) | 1400 | DP chuỗi điều hòa $`\sum \lfloor n/i \rfloor = O(n\log n)`$ | Đẩy chuyển trạng thái DP từ chỉ số $i$ trực tiếp tới mọi bội số $`2i, 3i, \dots \le n`$. |
| [Luogu P2261 — \[CQOI2007\] 余数求和](https://www.luogu.com.cn/problem/P2261) | 普及+/提高- (~1500) | Chia khối thương nguyên $`2\sqrt{k}`$ | Viết lại $`k \bmod i = k - i \lfloor k / i \rfloor`$ và tính tổng từng khối có thương không đổi bằng cấp số cộng. |
| [Luogu P2014 — \[CTSC1997\] 选课](https://www.luogu.com.cn/problem/P2014) | 普及+/提高- (~1600) | Cái túi trên cây giới hạn sức chứa $O(nk)$ | Thêm gốc ảo `0`, chặn vòng lặp bên trong tại `min(sz, k)`, và cập nhật `sz[u] += sz[v]` sau khi gộp. |

### Tầng 2: Trọng tâm mục tiêu (`1800–2000` & Cầu nối trực tiếp tới các Tag yếu)

| Nền tảng & Mã bài | Rating / Độ khó | Biến thể / Kỹ thuật con được kiểm tra | Gợi ý khởi đầu 1 dòng (không tiết lộ lời giải) |
| --- | --- | --- | --- |
| [Codeforces 920F — SUM and REPLACE](https://codeforces.com/problemset/problem/920/F) | 1900 | Phương pháp thế năng trên $`x \mapsto d(x)`$ + Cây phân đoạn / DSU | Đếm số lần tối đa $`d(x)`$ có thể giảm ngặt trước khi chạm $`\le 2`$, rồi cắt tỉa các đoạn có `max <= 2`. |
| [Codeforces 1620E — Replace the Numbers](https://codeforces.com/problemset/problem/1620/E) | 1900 | Gộp nhỏ vào lớn $`O(q \log q)`$ (hoặc duyệt ngược thời gian $O(q)$) | Duy trì danh sách chỉ số theo từng giá trị và gộp nhỏ vào lớn bằng `std::swap` $O(1)$ (hoặc xử lý truy vấn ngược). |
| [Codeforces 1923E — Count Paths](https://codeforces.com/problemset/problem/1923/E) | 2000 | Gộp `std::map` nhỏ vào lớn trên cây | Lưu tần suất màu còn hoạt động theo cây con, cộng các cặp chéo khi gộp map nhỏ vào lớn, rồi đặt lại `mp[color[u]] = 1`. |
| [Luogu P1989 — 【模板】无向图三元环计数](https://www.luogu.com.cn/problem/P1989) | 提高+/省选- (~2000) | Định hướng cạnh theo bậc trên đồ thị $`O(m\sqrt{m})`$ | Định hướng mọi cạnh từ bậc nhỏ sang bậc lớn (bằng bậc xét chỉ số đỉnh) và đánh dấu mốc thời gian các đỉnh kề ra của $u$. |
| [QOJ #905 — 三元环枚举 (Triangle Enumeration)](https://qoj.ac/problem/905) | ICPC / Olympiad (~2100) | Cận độ rậm đồ thị trên DAG định hướng theo bậc | Tận dụng định hướng $`\text{deg}^+(v) \le \sqrt{2m}`$ để thăm mỗi chu trình độ dài 3 đúng một lần không trùng lặp. |

### Tầng 3: Nâng cao / Cấp độ Olympic (Trên dải mục tiêu — Bài chuẩn Đội tuyển Quốc gia & Master)

| Nền tảng & Mã bài | Rating / Độ khó | Biến thể / Kỹ thuật con được kiểm tra | Gợi ý khởi đầu 1 dòng (không tiết lộ lời giải) |
| --- | --- | --- | --- |
| [Codeforces 1207F — Remainder Problem](https://codeforces.com/problemset/problem/1207/F) | 2100 | Cân bằng ngưỡng AM-GM $`B = \sqrt{V}`$ | Duy trì tổng theo lớp đồng dư tính sẵn cho mọi mô-đun $`x \le B`$ và nhảy vét cạn bước $+x$ với $`x > B`$. |
| [Codeforces 815C — Karen and Supermarket](https://codeforces.com/problemset/problem/815/C) | 2200 | Đếm cặp LCA chính xác $`O(n^2)`$ cho cái túi trên cây | Lưu hai mảng DP mỗi nút (dùng phiếu giảm giá và không dùng) và tận dụng cận vòng lặp chặt `sz[u]` với $`n \le 5000`$. |
| [Codeforces 600E — Lomsat gelral](https://codeforces.com/problemset/problem/600/E) | 2300 | DSU on Tree (đếm cạnh nhẹ phân rã nặng-nhẹ) | Đệ quy vào các con nhẹ trước (xóa trạng thái sau đó), giữ lại mảng tần suất của con nặng, rồi thêm lại các cây con nhẹ. |
| [Luogu P1742 — 最小圆覆盖](https://www.luogu.com.cn/problem/P1742) | 省选/NOI- (~2300) | Phân tích ngược Seidel (kỳ vọng $O(n)$) | Xáo trộn ngẫu nhiên toàn bộ tập điểm trước; mỗi khi $`p_i`$ nằm ngoài đường tròn hiện tại, dựng lại với $`p_i`$ cố định trên biên. |
| [Luogu P6242 — 【模板】线段树 3](https://www.luogu.com.cn/problem/P6242) | 省选/NOI- (~2600) | Thế năng có trọng số độ sâu Segment Tree Beats (吉如一, 2016) | Tách riêng nhãn lười cho nhóm giá trị lớn nhất và nhóm không phải lớn nhất, đồng thời theo dõi nhãn cộng cực đại lịch sử cùng `mx`, `se`, `cnt`. |
| [Codeforces 1039D — You Are Given a Tree](https://codeforces.com/problemset/problem/1039/D) | 2800 | Cân bằng căn-log $`O(n\sqrt{n\log n})`$ + khối đáp án đơn điệu | Tính trực tiếp đáp án cho $`k \le B`$, còn với $`k > B`$ nhận xét đáp án tối đa là $`n/B`$ nên tìm kiếm nhị phân đoạn ứng với mỗi giá trị. |

---

## 7. Trích dẫn Nguồn Gốc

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

### 7.2 Tuyển tập Luận văn Đội tuyển Quốc gia Trung Quốc (国家集训队论文 / NOI & IOI China)

1. **吉如一 (2016)**, 《区间最值操作与历史最值问题》, *IOI 2016 中国国家集训队论文集*.
2. **李白天 (2020)**, 《浅谈函数最值的动态维护》, *IOI 2020 中国国家集训队论文集*.
3. **陈丹琦 (2008)**, 《从《Cash》谈一类分治算法的应用》, *2008 年国家集训队作业*.
4. **董炜隽 (2018)**, 《浅谈Splay与Treap的性质及其应用》, *IOI 2018 中国国家集训队论文集*.
5. **代晨昕 (2021)**, 《后缀树的构建》 (§4.3 算法时间复杂度证明), *IOI 2021 中国国家集训队论文集*.
6. **徐明宽 (2017)**, 《非常规大小分块算法初探》, *IOI 2017 中国国家集训队论文集*.
7. **刘家骅 (2007)**, 《浅谈随机化在信息学竞赛中的应用》, *2007 年国家集训队论文集*.
8. **顾研 (2008)**, 《浅谈随机化思想在几何问题中的应用》, *2008 年国家集训队论文集*.

### 7.3 Tham chiếu Bài tập Codeforces, Luogu & QOJ

- Codeforces: [1350B](https://codeforces.com/problemset/problem/1350/B), [920F](https://codeforces.com/problemset/problem/920/F), [1620E](https://codeforces.com/problemset/problem/1620/E), [1923E](https://codeforces.com/problemset/problem/1923/E), [1207F](https://codeforces.com/problemset/problem/1207/F), [815C](https://codeforces.com/problemset/problem/815/C), [600E](https://codeforces.com/problemset/problem/600/E), [1039D](https://codeforces.com/problemset/problem/1039/D)
- Luogu: [P2261](https://www.luogu.com.cn/problem/P2261), [P2014](https://www.luogu.com.cn/problem/P2014), [P1989](https://www.luogu.com.cn/problem/P1989), [P1742](https://www.luogu.com.cn/problem/P1742), [P6242](https://www.luogu.com.cn/problem/P6242)
- QOJ: [#905](https://qoj.ac/problem/905)

### 7.4 Đối chiếu Nguồn Quốc tế & Tài liệu Nghiên cứu Đi kèm

- CP-Algorithms — Sieve of Eratosthenes: <https://cp-algorithms.com/algebra/sieve-of-eratosthenes.html>
- CP-Algorithms — Disjoint Set Union: <https://cp-algorithms.com/data_structures/disjoint_set_union.html>
- USACO Guide — Merging (Small-to-Large): <https://usaco.guide/plat/merging>
- Ghi chú nghiên cứu trong kho lưu trữ: [docs/research/complexity-proof-mathematics.md](../research/complexity-proof-mathematics.md)
