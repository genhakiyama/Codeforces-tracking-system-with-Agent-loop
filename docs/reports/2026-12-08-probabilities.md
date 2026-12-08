# Báo cáo Thuật toán Chuyên sâu: Xác suất và Kỳ vọng trong Lập trình Thi đấu

> **Tài khoản Mục tiêu:** `Raiden_Shougun` (Rating 1764, Expert; Khoảng luyện tập đề xuất: 1800–2000; Ngôn ngữ ưu tiên: `C++23`)  
> **Ghi chú Nghiên cứu Gốc:** [docs/research/probabilities.md](../research/probabilities.md)  
> **Phạm vi:** Nền tảng Tiên đề, Tính tuyến tính & Công thức Tổng đuôi, DP Xuôi/Ngược, Khử Cạnh khuyên, Xích Markov Hấp thụ, Khử Tuyến tính trên Cây, Nguyên lý Bao hàm - Loại trừ Min-Max (+ FMT/SOS DP), Hàm sinh Xác suất (PGF) và Martingale Thời gian Rời rạc (Định lý Dừng Tùy chọn của Doob)

---

## 1. Bối cảnh Tổng quan & Cá nhân hóa

### 1.1 Vì sao Xác suất Quan trọng ở Mức Rating 1764 → 2100+

Hồ sơ Codeforces của bạn (`Raiden_Shougun`, rating hiện tại và cao nhất **1764 / Expert**, Khoảng luyện tập đề xuất **1800–2000**) cho thấy một bức tranh thế mạnh rất rõ nét:

- **Thế mạnh Cốt lõi:** `greedy` (29 bài AC), `math` (25), `constructive algorithms` (18), `data structures` (14), `dp` (11), `number theory` (9) và `trees` (6), với trần năng lực đã chứng minh ở mức 2400–3199 (bao gồm `1540B`, một bài toán xác suất trên cây kinh điển — đã được loại trừ tuyệt đối khỏi lộ trình luyện tập bên dưới).
- **Đòn bẩy Chiến lược:** Trong các kỳ thi Div. 2 D/E và Div. 1 B/C (1800–2300), các bài toán xác suất và kỳ vọng hiếm khi chỉ kiểm tra kiến thức xác suất rời rạc. Thay vào đó, chúng đóng vai trò như một **lớp vỏ mô hình hóa** xoay quanh các kỹ năng mạnh nhất của bạn (`math`, `dp`, `number theory`, `trees`), đồng thời tạo cầu nối trực tiếp sang các mảng cốt lõi còn ít luyện tập — nổi bật là **`bitmasks`** (2 bài AC, rating cao nhất 1500, được mở khóa qua bao hàm - loại trừ Min-Max và SOS DP) và **`graphs`** (5 bài AC, được mở khóa qua xích Markov hấp thụ và bước đi ngẫu nhiên).

### 1.2 Hàng rào Phòng lỗi theo Lịch sử Chấm bài (`WRONG_ANSWER` Chiếm ưu thế)

Trên 126 lần nộp gần nhất được phân tích, phân bố kết quả của bạn nghiêng mạnh về **`WRONG_ANSWER` (52/126)**, trong khi `TIME_LIMIT_EXCEEDED` (4) và `RUNTIME_ERROR` (4) rất ít. Trong các bài toán xác suất, `WRONG_ANSWER` hầu như không bao giờ đến từ lỗi cú pháp — mà bắt nguồn từ **các lỗi mô hình hóa toán học âm thầm**:

1. **Giả định Độc lập Sai lầm:** Viết $`E[X^2] = (E[X])^2`$, $`E[XY] = E[X] E[Y]`$ hoặc $`E[X / Y] = E[X] / E[Y]`$ khi các biến ngẫu nhiên có tương quan.
2. **DP Kỳ vọng Xuôi Không trọng số:** Tính chi phí kỳ vọng *khi đi tới* trạng thái $`u`$ mà không gắn trọng số bằng xác suất đi tới $`p[u]`$.
3. **Sai sót Hạch toán Cạnh khuyên:** Chia cho $`1 - p_{\text{self}}`$ nhưng quên giữ lại chi phí chuyển trạng thái của chính cạnh khuyên đó trên tử số.
4. **Rủi ro Số học Modulo:** Ép kiểu giá trị trung gian có dấu âm sang kiểu không dấu, hoặc chia cho $`0 \bmod M`$ khi một trạng thái không thể thoát / có kỳ vọng vô hạn có $`p_{\text{self}} = 1`$.
5. **Bất ổn Định Số thực Dấu phẩy động:** Bỏ qua chọn phần tử trụ từng phần (partial pivoting) trong khử Gauss hoặc trừ hai xác suất gần bằng nhau (`1.0 - std::pow(1.0 - p, n)`).

Toàn bộ mã tham chiếu ở Mục 5 được viết bằng ngôn ngữ chính của bạn, **`C++23` (GCC 14-64)** (115/126 lần nộp), kèm các cơ chế kiểm tra lúc biên dịch và lúc chạy cho cả năm dạng lỗi trên.

---

## 2. Trực giác Tăng tiến (Phương pháp Gợi ý Từng bước)

Trước khi ghi nhớ các định lý, hãy rèn thói quen **mô hình hóa từ nguyên lý gốc**. Dưới đây là hai nghiên cứu tình huống theo lộ trình gợi ý từng bước (một bài Trọng tâm Mục tiêu, một bài Thử thách) kèm ma trận chẩn đoán ánh xạ cấu trúc bài toán sang vũ khí thuật toán tương ứng.

### 2.1 Tình huống A (Trọng tâm Mục tiêu): Biến Phân phối Xác suất Khó thành Tổng Đơn giản

Xét một bài toán mức 2000 điển hình (minh họa bởi `Codeforces 1523E — Crypto Lights`): có $`n`$ bóng đèn ban đầu đều tắt, lần lượt bật ngẫu nhiên đều từng bóng một cho đến khi tồn tại một đoạn $`k`$ bóng đèn liên tiếp có ít nhất $`2`$ bóng đang sáng. Tìm kỳ vọng số bóng đèn đang sáng $`X`$ tại thời điểm dừng theo modulo $`10^9 + 7`$.

- **Quan sát Cấp độ 1 (Cái bẫy Tính PMF Trực tiếp):** Cố gắng tính trực tiếp $`P(X = i)`$ buộc bạn phải đồng thời đảm bảo $`i - 1`$ bóng đầu tiên hợp lệ *và* bóng thứ $`i`$ phá vỡ tính hợp lệ. Điều kiện biên này làm phép đếm trở nên rối rắm và dễ sai.
- **Tái mô hình hóa Cấp độ 2 (Phân rã Tổng đuôi):** Vì $`X \in \{1, 2, \dots, n\}`$ là biến ngẫu nhiên nguyên không âm, ta viết lại kỳ vọng của nó bằng **Công thức Tổng đuôi (Tail-Sum Formula)**:

```math
E[X] = \sum_{i=0}^{n} P(X > i) = 1 + \sum_{i=1}^{n} P(\text{first } i \text{ lights are all valid})
```

  Lúc này điều kiện biên biến mất hoàn toàn! Biến cố $`\{X > i\}`$ đơn giản chỉ có nghĩa là $`i`$ bóng đèn đầu tiên được chọn tạo thành một tập con không thứ tự kích thước $`i`$ có khoảng cách đôi một ít nhất là $`k`$.
- **Hình thức hóa & Độ phức tạp Cấp độ 3:** Bằng bài toán chia kẹo Euler (stars-and-bars), số tập con $`i`$ phần tử hợp lệ là $`\binom{n - (i - 1)(k - 1)}{i}`$, và vì mọi tập con trong $`\binom{n}{i}`$ tập đều đồng khả năng:

```math
P(X > i) = \frac{\binom{n - (i - 1)(k - 1)}{i}}{\binom{n}{i}}
```

  Cộng dồn qua $`i = 1, \dots, n`$ tốn thời gian $`O(n)`$ sau khi tiền xử lý giai thừa trong $`O(n)`$.

### 2.2 Tình huống B (Thử thách): Thoát khỏi Không gian Trạng thái Hàm mũ bằng Hàm thế

Xét một quá trình Markov nhiều tác nhân tương tác (minh họa bởi `Codeforces 1349D — Slime and Biscuits`): $`n`$ người chơi giữ $`a_1, \dots, a_n`$ chiếc bánh quy ($`S = \sum a_i`$). Mỗi bước, chọn ngẫu nhiên đều một chiếc bánh quy và trao cho một người chơi *khác* được chọn ngẫu nhiên đều. Quá trình dừng khi một người giữ toàn bộ $`S`$ chiếc bánh quy. Tìm kỳ vọng thời điểm dừng $`E[\tau]`$.

- **Quan sát Cấp độ 1 (Vì sao DP Chuẩn bị Bùng nổ):** Trạng thái chính xác là đa tập $`(a_1, \dots, a_n)`$, có số trạng thái tăng theo hàm mũ (số cách phân hoạch số nguyên $`S`$). Dù phép chuyển trạng thái mang tính cục bộ, bạn không thể viết DP theo từng trạng thái hay khử Gauss trên tập các phân hoạch.
- **Tái mô hình hóa Cấp độ 2 (Hàm thế Tách biến / Martingale Độ trôi Bằng 0):** Điều gì xảy ra nếu ta gán một hàm thế vô hướng $`\Phi(a_1, \dots, a_n) = \sum_{i=1}^{n} f(a_i)`$ phân rã **cộng tính** theo từng người chơi? Nếu ta chọn hàm 1 chiều $`f(0), \dots, f(S)`$ sao cho kỳ vọng độ biến thiên của $`\Phi`$ sau mỗi bước *luôn* bằng $`-1`$ tại mọi trạng thái chưa dừng, thì $`M_t = \Phi(X_t) + t`$ có độ trôi bằng 0 ($`E[M_{t+1} \mid \mathcal{F}_t] = M_t`$).
- **Hình thức hóa & Độ phức tạp Cấp độ 3:** Theo **Định lý Dừng Tùy chọn của Doob** (Peng Bo, 2021), $`E[\tau] = \Phi(X_0) - E[\Phi(X_\tau)]`$. Vì mọi trạng thái kết thúc đều đối xứng — một người giữ $`S`$ bánh và $`n - 1`$ người giữ $`0`$ bánh — ta biết chính xác $`\Phi(X_\tau) = f(S) + (n - 1)f(0)`$ một cách tất định! Giải hệ thức truy hồi 1 chiều thu được cho $`f`$ chỉ tốn $`O(S)`$ thay vì thời gian hàm mũ.

### 2.3 Ma trận Chẩn đoán: Ánh xạ Dấu hiệu Bài toán sang Kỹ thuật

| Dấu hiệu Bài toán | Công cụ Toán học Chính | Độ phức tạp Điển hình | Bài Chuẩn Kinh điển |
| --- | --- | --- | --- |
| Kỳ vọng số lượng biến cố / cặp / chuỗi liên tiếp (có thể phụ thuộc) | Tính tuyến tính của kỳ vọng + Biến chỉ thị | $`O(n)`$ hoặc $`O(n^2)`$ | CF `235B`, CF `280C`, Luogu `P1654` |
| Kỳ vọng thời điểm dừng $`X \in \mathbb{Z}_{\ge 0}`$ mà biến cố "còn sống sau $`k`$ bước" dễ đếm | Công thức tổng đuôi $`E[X] = \sum_{k \ge 0} P(X > k)`$ | $`O(n)`$ | CF `1523E` |
| Chuyển trạng thái không chu trình, có thể kèm cạnh khuyên | DP kỳ vọng ngược + Khử cạnh khuyên | $`O(\lvert V \rvert + \lvert E \rvert)`$ | CF `148D`, Luogu `P4550` |
| Số bước cố định $`K \le 10^9`$, không gian trạng thái nhỏ $`S \le 100`$ | Lũy thừa ma trận Xích Markov | $`O(S^3 \log K)`$ | CF `1151F` |
| Chuyển trạng thái có chu trình trên đồ thị tổng quát ($`N \le 500`$) | Xích Markov hấp thụ + Khử Gauss | $`O(N^3)`$ | Luogu `P3232` |
| Bước đi ngẫu nhiên trên cây ($`N \le 10^5`$) | Khử tuyến tính trên cây $`E[u] = A_u E[\text{fa}(u)] + B_u`$ | $`O(N)`$ | Luogu `P5643` |
| Kỳ vọng thời gian chạm **tất cả** phần tử trong tập $`S`$ ($`\lvert S \rvert \le 20`$) | Bao hàm - loại trừ Min-Max + FMT / SOS DP | $`O(n 2^n)`$ | Luogu `P3175`, Luogu `P5643` |
| Kỳ vọng thời gian tới khi xâu/mẫu mục tiêu xuất hiện như hậu tố | Hàm sinh Xác suất (PGF) + KMP | $`O(L)`$ | Luogu `P4548`, QOJ `#2034` |
| Thời điểm dừng đa biến đối xứng với không gian trạng thái khổng lồ | Hàm thế Martingale + Định lý Dừng Tùy chọn | $`O(S)`$ | CF `1349D` |

---

## 3. Lý thuyết Hình thức & Chứng minh (OI Wiki + Bài báo Đội tuyển Quốc gia Trung Quốc)

### 3.1 Nền tảng Tiên đề, Tính tuyến tính và Công thức Tổng đuôi (OI Wiki)

Từ [OI Wiki — 概率论基本概念](https://oi-wiki.org/math/probability/basic/), [条件概率与独立性](https://oi-wiki.org/math/probability/conditional-probability/), và [随机变量的数字特征](https://oi-wiki.org/math/probability/expectation/):

1. **Không gian Xác suất & Điều kiện hóa:** Cho không gian xác suất $`(\Omega, \mathcal{F}, P)`$. Với $`P(B) > 0`$, $`P(A \mid B) = \frac{P(A \cap B)}{P(B)}`$. Nếu $`\{B_1, \dots, B_n\}`$ phân hoạch $`\Omega`$ với $`P(B_i) > 0`$, thì:

```math
P(A) = \sum_{i=1}^{n} P(A \mid B_i) P(B_i), \qquad P(B_k \mid A) = \frac{P(A \mid B_k) P(B_k)}{\sum_{i=1}^{n} P(A \mid B_i) P(B_i)}
```

2. **Tính tuyến tính của Kỳ vọng (Không cần Độc lập):** Với mọi biến ngẫu nhiên $`X_1, \dots, X_n`$ có kỳ vọng hữu hạn và các hằng số $`a_i, b \in \mathbb{R}`$:

```math
E\!\left[\sum_{i=1}^{n} a_i X_i + b\right] = \sum_{i=1}^{n} a_i E[X_i] + b
```

   *Chứng minh (trường hợp rời rạc):* Xét hàm khối xác suất đồng thời $`P(\omega)`$ trên $`\Omega`$,

```math
E\!\left[\sum_{i=1}^{n} a_i X_i\right] = \sum_{\omega \in \Omega} \left(\sum_{i=1}^{n} a_i X_i(\omega)\right) P(\omega) = \sum_{i=1}^{n} a_i \sum_{\omega \in \Omega} X_i(\omega) P(\omega) = \sum_{i=1}^{n} a_i E[X_i]
```

   Không hề có bước nào sử dụng $`P(X_i = x, X_j = y) = P(X_i = x)P(X_j = y)`$. Đây là lý do phân rã biến chỉ thị $`X = \sum I_i \implies E[X] = \sum P(A_i)`$ vẫn đúng ngay cả dưới những phụ thuộc phức tạp tùy ý (ví dụ `Codeforces 280C` nơi việc xóa tổ tiên liên kết chặt chẽ với nhau).

3. **Công thức Tổng đuôi (Tail-Sum Formula):** Với mọi biến ngẫu nhiên $`X`$ nhận giá trị trong $`\mathbb{Z}_{\ge 0}`$:

```math
E[X] = \sum_{k=1}^{\infty} P(X \ge k) = \sum_{k=0}^{\infty} P(X > k)
```

   *Chứng minh:* Viết $`X = \sum_{k=1}^{\infty} \mathbb{I}[X \ge k]`$. Vì mọi số hạng đều không âm, định lý Tonelli cho phép hoán đổi kỳ vọng và tổng vô hạn:

```math
E[X] = \sum_{k=1}^{\infty} E\bigl[\mathbb{I}[X \ge k]\bigr] = \sum_{k=1}^{\infty} P(X \ge k)
```

4. **Công thức Kỳ vọng Toàn phần & Phương sai:** Với mọi phân hoạch $`\{B_i\}`$ của $`\Omega`$, $`E[X] = \sum_i E[X \mid B_i] P(B_i)`$. Phương sai thỏa mãn $`\operatorname{Var}(X) = E[X^2] - (E[X])^2`$; với $`X, Y`$ độc lập, $`\operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y)`$.

5. **Bất đẳng thức Tập trung (cho Thuật toán Ngẫu nhiên):** Từ [OI Wiki — 概率不等式](https://oi-wiki.org/math/probability/inequality/), khi chặn xác suất sai trong các thuật toán ngẫu nhiên của CP (ví dụ: lấy mẫu ngẫu nhiên, băm, kiểm tra Monte Carlo):
   - **Markov ($`X \ge 0, a > 0`$):** $`P(X \ge a) \le \frac{E[X]}{a}`$.
   - **Chebyshev ($`a > 0`$):** $`P(\lvert X - E[X] \rvert \ge a) \le \frac{\operatorname{Var}(X)}{a^2}`$.
   - **Chernoff (các biến độc lập $`X_i \in \{0, 1\}`$, $`\mu = E[\sum X_i]`$, $`\delta \in (0, 1)`$):**

```math
P(X \ge (1 + \delta)\mu) \le \exp\!\left(-\frac{\delta^2 \mu}{3}\right), \qquad P(X \le (1 - \delta)\mu) \le \exp\!\left(-\frac{\delta^2 \mu}{2}\right)
```

### 3.2 DP Xuôi so với DP Ngược & Khử Cạnh khuyên (OI Wiki, Mei Shike 2009, Tang Keyin 2009)

Từ [OI Wiki — 概率 DP](https://oi-wiki.org/dp/probability/) và **Tang Keyin (2009)**, 《浅析竞赛中一类数学期望问题的解决方法》:

- **DP Xác suất Xuôi:** Đặt $`p[u] = P(\text{process visits } u)`$ trên một DAG với $`p[s_0] = 1`$:

```math
p[v] = \sum_{u \to v} p[u] \cdot P(u \to v)
```

- **Vì sao DP Kỳ vọng Xuôi Không trọng số Sai:** Giả sử bạn thử định nghĩa $`f[u] = E[\text{cost from } s_0 \text{ to } u]`$ và viết $`f[v] = \sum_{u \to v} P(u \to v)(f[u] + w(u, v))`$. Công thức này **sai** bất cứ khi nào $`\sum_{u \to v} P(u \to v) \neq 1`$ hoặc khi các đường đi vào $`v`$ có xác suất đến $`p[u]`$ không bằng nhau. Theo định lý Bayes, kỳ vọng có điều kiện đúng khi biết $`v`$ được thăm phải gắn trọng số $`\frac{p[u] P(u \to v)}{p[v]}`$:

```math
E[\text{cost to } v \mid \text{visit } v] = \sum_{u \to v} \frac{p[u] P(u \to v)}{p[v]} \bigl(E[\text{cost to } u \mid \text{visit } u] + w(u, v)\bigr)
```

  Tương đương, nếu *bắt buộc* phải làm xuôi, hãy duy trì **kỳ vọng có trọng số xác suất** $`S[u] = p[u] \cdot E[\text{cost to } u \mid \text{visit } u]`$, đại lượng này thỏa mãn hệ thức tuyến tính:

```math
S[v] = \sum_{u \to v} P(u \to v) \bigl(S[u] + p[u] \cdot w(u, v)\bigr)
```

- **DP Kỳ vọng Ngược (Mặc định Ưu tiên):** Đặt $`E[u]`$ là kỳ vọng chi phí còn lại để đi tới tập trạng thái hấp thụ $`T`$ khi xuất phát từ $`u`$ (với $`E[t] = 0`$ cho $`t \in T`$). Vì tổng các xác suất đi ra từ $`u`$ luôn bằng $`1`$ một cách vô điều kiện, công thức kỳ vọng toàn phần cho trực tiếp:

```math
E[u] = \sum_{u \to v} P(u \to v) \bigl(w(u, v) + E[v]\bigr)
```

- **Định lý Khử Cạnh khuyên:** Nếu trạng thái $`u`$ có cạnh khuyên với xác suất $`p_{\text{self}} \in [0, 1)`$ và chi phí $`w(u, u)`$, tách số hạng $`v = u`$ ta được:

```math
E[u] = p_{\text{self}}\bigl(w(u, u) + E[u]\bigr) + \sum_{v \neq u} P(u \to v)\bigl(w(u, v) + E[v]\bigr)
```

  Chuyển $`p_{\text{self}} E[u]`$ sang vế trái rồi chia cho $`1 - p_{\text{self}} > 0`$:

```math
E[u] = \frac{p_{\text{self}} \cdot w(u, u) + \sum_{v \neq u} P(u \to v)\bigl(w(u, v) + E[v]\bigr)}{1 - p_{\text{self}}}
```

  Lưu ý rằng nếu mọi phép chuyển đều có chi phí đơn vị $`w(u, \cdot) = 1`$, thì $`p_{\text{self}} \cdot 1 + \sum_{v \neq u} P(u \to v) \cdot 1 = 1`$, rút gọn thành $`E[u] = \frac{1 + \sum_{v \neq u} P(u \to v) E[v]}{1 - p_{\text{self}}}`$.

### 3.3 Xích Markov Hấp thụ & Bước đi Ngẫu nhiên trên Cây (Tang Keyin 2009, Wang Xiuhan 2019)

Từ **Tang Keyin (2009)** và **Wang Xiuhan (2019)**, 《浅谈图模型上的随机游走问题》:

#### Định lý 1 (Tính Khả nghịch của $`I - Q`$ đối với Xích Markov Hấp thụ)

Cho $`Q`$ là ma trận chuyển $`N \times N`$ giữa các trạng thái nhất thời, trong đó mọi trạng thái nhất thời đều có đường đi có hướng với xác suất dương tới tập hấp thụ $`T`$. Khi đó $`\lim_{k \to \infty} Q^k = 0`$, bán kính phổ thỏa $`\rho(Q) < 1`$, và $`I - Q`$ khả nghịch với chuỗi Neumann:

```math
(I - Q)^{-1} = \sum_{k=0}^{\infty} Q^k
```

*Chứng minh:* Đặt $`d \le N`$ là độ dài đường đi ngắn nhất lớn nhất từ một trạng thái nhất thời bất kỳ tới $`T`$. Từ mọi trạng thái nhất thời $`u`$, xác suất bị hấp thụ trong tối đa $`d`$ bước lớn hơn hoặc bằng một hằng số $`\varepsilon > 0`$ nào đó, nên mọi tổng hàng của $`Q^d`$ đều không vượt quá $`1 - \varepsilon < 1`$. Do đó chuẩn ma trận cảm sinh $`\ell_\infty`$ thỏa $`\lVert Q^d \rVert_\infty \le 1 - \varepsilon < 1`$, suy ra $`\lVert Q^{kd} \rVert_\infty \le (1 - \varepsilon)^k \to 0`$. Vì vậy $`\rho(Q) < 1`$, mọi trị riêng của $`I - Q`$ đều khác 0, và ma trận cơ bản $`N = (I - Q)^{-1}`$ tồn tại, trong đó $`N_{ij}`$ là kỳ vọng số lần thăm trạng thái $`j`$ khi xuất phát từ $`i`$. Giải $`(I - Q)\mathbf{e} = \mathbf{c}`$ bằng khử Gauss tốn thời gian $`O(N^3)`$.

#### Định lý 2 (Khử Tuyến tính trên Cây $`O(N)`$ — Wang Xiuhan 2019)

Xét một cây có gốc mà mọi đỉnh không hấp thụ $`u`$ thỏa mãn một phương trình kỳ vọng tuyến tính chỉ liên quan đến cha $`\text{fa}(u)`$ và các con $`\text{ch}(u)`$:

```math
E[u] = c_u + p_u \cdot E[\text{fa}(u)] + \sum_{v \in \text{ch}(u)} q_v \cdot E[v]
```

**Khẳng định:** Mọi đỉnh $`u`$ đều có thể biểu diễn dưới dạng $`E[u] = A_u \cdot E[\text{fa}(u)] + B_u`$ (với $`p_{\text{root}} = 0`$, nên $`E[\text{root}] = B_{\text{root}}`$).

*Chứng minh bằng quy nạp từ dưới lên:* Với mọi lá $`u`$, $`\text{ch}(u) = \emptyset`$, do đó $`A_u = p_u`$ và $`B_u = c_u`$. Với một đỉnh trong $`u`$, thay $`E[v] = A_v E[u] + B_v`$ cho từng con $`v \in \text{ch}(u)`$:

```math
E[u] = c_u + p_u E[\text{fa}(u)] + \sum_{v \in \text{ch}(u)} q_v (A_v E[u] + B_v)
```

Gom các số hạng chứa $`E[u]`$ sang vế trái:

```math
\left(1 - \sum_{v \in \text{ch}(u)} q_v A_v\right) E[u] = p_u E[\text{fa}(u)] + \left(c_u + \sum_{v \in \text{ch}(u)} q_v B_v\right)
```

Đặt $`D_u = 1 - \sum_{v \in \text{ch}(u)} q_v A_v`$. Khi đó:

```math
A_u = \frac{p_u}{D_u}, \qquad B_u = \frac{c_u + \sum_{v \in \text{ch}(u)} q_v B_v}{D_u}
```

Một lần DFS từ dưới lên tính được $`(A_u, B_u)`$ cho mọi đỉnh trong $`O(N)`$ (hoặc $`O(N \log M)`$ nếu lấy nghịch đảo modulo tại từng đỉnh, có thể giảm xuống $`O(N)`$ bằng nghịch đảo theo lô). Một lần DFS từ trên xuống sau đó khôi phục toàn bộ $`E[u]`$ trong $`O(N)`$.

#### Hệ quả (Thời gian Chạm & Thời gian Khứ hồi trên Cây Không trọng số — Wang Xiuhan 2019)

Trên một cây không trọng số $`n`$ đỉnh với bước đi ngẫu nhiên đều, đặt $`f[u]`$ là kỳ vọng số bước từ $`u`$ lên $`\text{fa}(u)`$ và $`g[u]`$ là kỳ vọng số bước từ $`\text{fa}(u)`$ xuống $`u`$:

```math
f[u] = \frac{1}{\deg(u)} \cdot 1 + \sum_{v \in \text{ch}(u)} \frac{1}{\deg(u)} \bigl(1 + f[v] + f[u]\bigr)
```

Nhân hai vế với $`\deg(u)`$ và triệt tiêu $`(\deg(u) - 1)f[u]`$ ở cả hai vế thu được:

```math
f[u] = \deg(u) + \sum_{v \in \text{ch}(u)} f[v] = \sum_{x \in \text{sub}(u)} \deg(x) = 2 \cdot \text{sz}(u) - 1
```

Bằng tính đối xứng (đổi gốc sang $`u`$), ta có $`g[u] = 2(n - \text{sz}(u)) - 1`$. Chú ý rằng $`f[u] + g[u] = 2(n - 1) = 2m`$, đây chính là trường hợp riêng của **Đẳng thức Thời gian Khứ hồi (Commute Time Identity)** trên mọi đồ thị vô hướng liên thông $`G = (V, E)`$: $`C(u, v) = H(u, v) + H(v, u) = 2m \cdot R_{\text{eff}}(u, v)`$, với $`R_{\text{eff}}(u, v)`$ là điện trở tương đương giữa $`u`$ và $`v`$ (trên cây, mỗi cạnh có $`R_{\text{eff}} = 1`$).

### 3.4 Nguyên lý Bao hàm - Loại trừ Min-Max & Tổng quát hóa Min-Max thứ $`k`$ (OI Wiki)

Từ [OI Wiki — 容斥原理](https://oi-wiki.org/math/combinatorics/incexcp/):

#### Định lý 3 (Bao hàm - Loại trừ Min-Max)

Với mọi tập hữu hạn khác rỗng các số thực (hoặc biến ngẫu nhiên) $`S`$:

```math
\max(S) = \sum_{\emptyset \neq T \subseteq S} (-1)^{\lvert T \rvert - 1} \min(T), \qquad E[\max(S)] = \sum_{\emptyset \neq T \subseteq S} (-1)^{\lvert T \rvert - 1} E[\min(T)]
```

*Chứng minh:* Sắp xếp các phần tử của $`S`$ theo thứ tự $`x_1 \le x_2 \le \dots \le x_n`$. Với một $`x_r`$ cố định, ta có $`\min(T) = x_r`$ khi và chỉ khi $`x_r \in T`$ và tất cả các phần tử khác của $`T`$ được chọn từ $`\{x_{r+1}, \dots, x_n\}`$ (có kích thước $`n - r`$). Do đó tổng hệ số của $`x_r`$ ở vế phải là:

```math
\sum_{j=0}^{n - r} (-1)^{j} \binom{n - r}{j} = (1 - 1)^{n - r} = [r = n]
```

Mọi phần tử ngoại trừ $`x_n = \max(S)`$ đều triệt tiêu về $`0`$, còn $`x_n`$ có hệ số $`1`$. Lấy kỳ vọng hai vế và áp dụng tính tuyến tính của kỳ vọng cho ngay dạng kỳ vọng — **ngay cả khi các phần tử của $`S`$ tương quan tùy ý**.

#### Định lý 4 (Tổng quát hóa Phần tử Lớn thứ $`k`$)

Ký hiệu $`\operatorname{kthmax}(S)`$ là phần tử lớn thứ $`k`$ của $`S`$ ($`1 \le k \le \lvert S \rvert`$). Khi đó:

```math
E[\operatorname{kthmax}(S)] = \sum_{T \subseteq S, \, \lvert T \rvert \ge k} (-1)^{\lvert T \rvert - k} \binom{\lvert T \rvert - 1}{k - 1} E[\min(T)]
```

*Chứng minh:* Ta cần tìm các hệ số $`c(\lvert T \rvert)`$ sao cho với một phần tử có hạng $`r`$ từ trên xuống (có $`r - 1`$ phần tử lớn hơn hẳn), tổng trọng số của nó bằng $`[r = k]`$:

```math
\sum_{i=0}^{r - 1} \binom{r - 1}{i} c(i + 1) = [r - 1 = k - 1]
```

Bằng nghịch đảo nhị thức (binomial inversion), $`c(m) = \sum_{j=0}^{m - 1} (-1)^{m - 1 - j} \binom{m - 1}{j} [j = k - 1] = (-1)^{m - k} \binom{m - 1}{k - 1}`$ với $`m \ge k`$, và bằng $`0`$ với $`m < k`$.

### 3.5 Hàm sinh Xác suất (PGF) (Yang Maolong 2018)

Từ **Yang Maolong (2018)**, 《浅谈生成函数在掷骰子问题上的应用》 (*2018 年 IOI 中国国家候选队论文集*), và [OI Wiki — 生成函数简介](https://oi-wiki.org/math/gen-func/intro/):

Với biến ngẫu nhiên rời rạc $`X \in \mathbb{Z}_{\ge 0}`$, định nghĩa **Hàm sinh Xác suất (Probability Generating Function)**:

```math
F(z) = E[z^X] = \sum_{i=0}^{\infty} P(X = i) z^i
```

Các tính chất then chốt (đúng trên đĩa $`\lvert z \rvert \le 1`$ khi các mô-men tồn tại):

```math
F(1) = 1, \qquad F'(1) = E[X], \qquad F^{(k)}(1) = E\!\left[X(X - 1)\cdots(X - k + 1)\right]
```

```math
\operatorname{Var}(X) = F''(1) + F'(1) - \bigl(F'(1)\bigr)^2
```

#### Chứng minh Kinh điển: `[CTSC2006] 歌唱王国` (Luogu `P4548`)

Các ký tự được rút độc lập và đồng phân phối (i.i.d.) đều từ bảng chữ cái kích thước $`m`$ cho đến khi mẫu cố định $`S[1 \dots L]`$ xuất hiện như một hậu tố. Đặt $`f_i = P(X = i)`$ với PGF $`F(z)`$, và $`g_i = P(X > i)`$ (chưa dừng sau $`i`$ lần rút) với hàm sinh $`G(z) = \sum_{i=0}^{\infty} g_i z^i`$.

1. **Bảo toàn theo bước:** Mọi trạng thái chưa hoàn thành độ dài $`i`$ (xác suất $`g_i`$) sau khi thêm một ký tự sẽ chuyển sang hoặc trạng thái hoàn thành độ dài $`i + 1`$ (xác suất $`f_{i+1}`$) hoặc trạng thái chưa hoàn thành độ dài $`i + 1`$ (xác suất $`g_{i+1}`$). Kết hợp với $`g_0 = 1, f_0 = 0`$:

```math
z G(z) + 1 = F(z) + G(z) \implies F(z) = 1 - (1 - z)G(z)
```

   Đạo hàm theo $`z`$ thu được $`F'(z) = G(z) - (1 - z)G'(z)`$, và thay $`z = 1`$ cho đẳng thức cốt lõi:

```math
E[X] = F'(1) = G(1)
```

2. **Đẳng thức Cưỡng bức Hậu tố:** Lấy bất kỳ xâu chưa hoàn thành nào rồi nối chính xác $`L`$ ký tự của $`S`$ (mỗi ký tự có xác suất $`1/m`$). Xâu thu được *chắc chắn* chứa $`S`$ và do đó bắt buộc phải dừng tại một bước nào đó. Giả sử nó dừng ngay sau khi nối $`k`$ ký tự đầu tiên của $`S`$ ($`1 \le k \le L`$). Khi đó $`k`$ ký tự cuối của lần xuất hiện $`S`$ mới tạo thành đúng bằng tiền tố $`S[1 \dots k]`$, nghĩa là $`S[1 \dots k] = S[L - k + 1 \dots L]`$ — tức $`k`$ là một **biên (border)** của $`S`$! Đặt $`a_k = [k \text{ is a border of } S]`$ (với $`a_L = 1`$):

```math
G(z) \left(\frac{z}{m}\right)^L = \sum_{k=1}^{L} a_k F(z) \left(\frac{z}{m}\right)^{L - k}
```

3. **Công thức Đóng tại $`z = 1`$:** Đặt $`z = 1`$ và sử dụng $`F(1) = 1`$ cùng $`G(1) = E[X]`$:

```math
E[X] \cdot m^{-L} = \sum_{k=1}^{L} a_k m^{-(L - k)} \implies E[X] = \sum_{k=1}^{L} a_k m^k
```

Lần theo các liên kết thất bại (failure links) của KMP từ $`L`$ về $`0`$ liệt kê toàn bộ các biên của $`S`$ trong $`O(L)`$!

### 3.6 Martingale Thời gian Rời rạc & Định lý Dừng Tùy chọn của Doob (Peng Bo 2021)

Từ **Peng Bo (2021)**, 《鞅与一类关于停时的概率与期望问题》 (*2021 年 IOI 中国国家候选队论文集*):

- **Martingale:** Dãy $`\{M_t\}_{t \ge 0}`$ thích nghi với lọc thông tin $`\{\mathcal{F}_t\}`$ là một martingale nếu $`E[\lvert M_t \rvert] < \infty`$ và $`E[M_{t+1} \mid \mathcal{F}_t] = M_t`$ với mọi $`t \ge 0`$.
- **Thời điểm dừng:** $`\tau \in \mathbb{Z}_{\ge 0} \cup \{\infty\}`$ là thời điểm dừng nếu $`\{\tau = t\} \in \mathcal{F}_t`$.
- **Định lý Dừng Tùy chọn của Doob (Dạng Bước nhảy Bị chặn):** Nếu $`E[\tau] < \infty`$ và tồn tại hằng số $`C < \infty`$ sao cho $`E[\lvert M_{t+1} - M_t \rvert \mid \mathcal{F}_t] \le C`$ mỗi khi $`t < \tau`$, thì:

```math
E[M_\tau] = E[M_0]
```

#### Phương pháp Hàm thế & Dẫn xuất Chính xác cho `Codeforces 1349D`

Giả sử xích Markov $`\{X_t\}`$ dừng ngay khi chạm tập hấp thụ $`T`$. Nếu ta xây dựng được $`\Phi(X)`$ sao cho với mọi $`X_t \notin T`$:

```math
E[\Phi(X_{t+1}) - \Phi(X_t) \mid X_t] = -1
```

thì $`M_t = \Phi(X_t) + t`$ thỏa $`E[M_{t+1} \mid \mathcal{F}_t] = \Phi(X_t) - 1 + (t + 1) = M_t`$. Theo Định lý Dừng Tùy chọn:

```math
E[\Phi(X_\tau)] + E[\tau] = \Phi(X_0) \implies E[\tau] = \Phi(X_0) - E[\Phi(X_\tau)]
```

**Áp dụng cho `Codeforces 1349D — Slime and Biscuits`:** Đặt $`S = \sum_{i=1}^{n} a_i`$ và thử hàm thế cộng tính $`\Phi(a_1, \dots, a_n) = \sum_{i=1}^{n} f(a_i)`$. Trong một bước, xét một người chơi hiện đang giữ $`x = a_i`$ chiếc bánh quy:
- Với xác suất $`\frac{x}{S}`$, một chiếc bánh của họ được chọn và đem cho người khác: $`x \to x - 1`$.
- Với xác suất $`\frac{S - x}{S} \cdot \frac{1}{n - 1}`$, bánh của người khác được trao cho họ: $`x \to x + 1`$.
- Các trường hợp còn lại $`x`$ không đổi.

Để $`\sum_{i=1}^{n} E[f(a'_i) - f(a_i) \mid a] = -1`$ đúng đồng nhất với *mọi* phân hoạch có tổng bằng $`S`$, ta chỉ cần phân bổ $`-1`$ tỷ lệ với số bánh của từng người chơi là $`-\frac{a_i}{S}`$ (vì $`\sum_{i=1}^{n} \frac{a_i}{S} = 1`$):

```math
\frac{x}{S} \bigl(f(x - 1) - f(x)\bigr) + \frac{S - x}{S(n - 1)} \bigl(f(x + 1) - f(x)\bigr) = -\frac{x}{S}
```

Định nghĩa sai phân bậc nhất $`d(x) = f(x + 1) - f(x)`$ với $`0 \le x < S`$. Nhân hai vế với $`S(n - 1)`$:

```math
(S - x) d(x) - x(n - 1) d(x - 1) = -x(n - 1)
```

Với điều kiện biên $`x = 0 \implies S \cdot d(0) = 0 \implies d(0) = 0`$ (hoặc tương đương, phân bổ $`-1/n`$ cho mỗi người chơi sẽ cho $`d(0) = -(n - 1)`$; cả hai chỉ làm dịch $`f`$ thêm một hàm tuyến tính theo $`x`$ mà tổng $`\sum a_i = S`$ là bất biến!). Cách tách $`-\frac{x}{S}`$ cho ta hệ thức truy hồi $`O(S)`$ gọn gàng:

```math
d(0) = 0, \qquad d(x) = \frac{x(n - 1)\bigl(d(x - 1) - 1\bigr)}{S - x} \quad (1 \le x \le S - 1)
```

Kiểm tra nhanh tại $`x = 0`$: phương trình là $`(S - 0)d(0) = 0 \implies d(0) = 0`$. Khi đó $`d(1) = -\frac{n - 1}{S - 1}`$, và mọi $`d(x) < 0`$ với $`x \ge 1`$, nên $`f(x) = \sum_{j=0}^{x-1} d(j)`$ (với $`f(0) = 0`$) giảm nghiêm ngặt và bị chặn trên $`[0, S]`$! Vì mọi trạng thái kết thúc đều có một người giữ $`S`$ và $`n - 1`$ người giữ $`0`$, ta có $`\Phi(X_\tau) = f(S) + (n - 1)f(0) = f(S)`$. Suy ra:

```math
E[\tau] = \left(\sum_{i=1}^{n} f(a_i)\right) - f(S)
```

Kiểm chứng trên $`n = 2, a = (1, 1), S = 2`$: sau đúng 1 bước, dù chọn chiếc bánh nào nó cũng chuyển sang người kia, nên $`\tau = 1`$ tất định! Kiểm tra công thức: $`d(0) = 0`$, $`d(1) = \frac{1 \cdot 1 \cdot (0 - 1)}{2 - 1} = -1`$. Suy ra $`f(0) = 0, f(1) = 0, f(2) = -1`$. Vậy $`E[\tau] = f(1) + f(1) - f(2) = 0 + 0 - (-1) = 1`$. Khớp chính xác!

---

## 4. Biến thể, Mở rộng & Tối ưu Hằng số

### 4.1 Số học Modulo Chính xác so với Độ chính xác Số thực

- **Xác suất Modulo ($`P \cdot Q^{-1} \bmod M`$):** Tiền xử lý bảng nghịch đảo modulo tuyến tính $`\text{inv}[1 \dots N]`$ trong $`O(N)`$ qua $`\text{inv}[i] = (M - \lfloor M / i \rfloor) \cdot \text{inv}[M \bmod i] \bmod M`$ thay vì gọi lũy thừa nhị phân $`O(\log M)`$ bên trong vòng lặp DP. Cách này giảm hệ số hằng gấp $`30\times`$ trên các bài $`N = 3 \cdot 10^5`$ như `CF 1349D` và `CF 1753C`.
- **Ổn định Số thực Dấu phẩy động:** Trên x86-64 GCC, `long double` cung cấp 64 bit phần trị (~19 chữ số thập phân) so với 53 bit của `double`. Luôn sử dụng chọn phần tử trụ từng phần trong khử Gauss (`std::abs(a[r][col])`), và tránh `1 - (1 - p)^n` với $`p`$ rất nhỏ bằng cách dùng `-std::expm1(n * std::log1p(-p))`.

### 4.2 Biến đổi Möbius Nhanh (FMT / SOS DP) + Bao hàm - Loại trừ Min-Max

Trong các bài toán thời gian chạm trên bitmask như `Luogu P3175` (`[HAOI2015] 按位或`, $`n \le 20`$), ta cần tính $`P(\text{miss } T) = \sum_{X \subseteq \overline{T}} p[X]`$ cho mọi $`2^n`$ tập con $`T`$. Tính trực tiếp tốn $`O(3^n)`$ hoặc $`O(4^n)`$. Sử dụng **SOS DP (Tổng trên Tập con) / Biến đổi Möbius Nhanh (FMT)**:

```math
F[\text{mask}] = \sum_{X \subseteq \text{mask}} p[X]
```

chỉ tốn thời gian $`O(n 2^n)`$ (~$`2 \cdot 10^7`$ phép cộng với $`n = 20`$). Khi đó $`P(\text{hit } T) = 1 - F[\overline{T}]`$ và $`E[\min(T)] = \frac{1}{1 - F[\overline{T}]}`$. (Nếu $`1 - F[\overline{T}] = 0`$, tập bit $`T`$ không bao giờ chạm tới được và đáp án là `INF`.)

### 4.3 Khử Có cấu trúc Vượt ngưỡng $`O(N^3)`$

Khi xích Markov hấp thụ có $`N > 500`$, khử Gauss đặc $`O(N^3)`$ sẽ bị TLE:

1. **Khử Gauss Ma trận Dải ($`O(N w^2)`$):** Khi các phép chuyển chỉ dịch chuyển trong phạm vi khoảng cách chỉ số $`w`$ (ví dụ: các hàng lưới độ rộng $`w`$ không đi ngược lên trên hoặc độ rộng nhỏ $`w \le 50`$), giới hạn phép khử hàng trong $`w`$ cột khác 0 và $`w`$ hàng bên dưới phần tử trụ.
2. **Phương pháp Biến chính (主元法 — Wang Xiuhan 2019, $`O(N K + K^3)`$):** Trên bước đi ngẫu nhiên trên lưới $`H \times W`$ (chẳng hạn $`H = 1000, W = 50`$), chọn $`K = W`$ ô ở hàng trên cùng làm các biến chính $`x_1, \dots, x_W`$. Biểu diễn mỗi ô ở hàng $`r + 1`$ như một tổ hợp tuyến tính afin của $`(x_1, \dots, x_W, 1)`$ nhờ phương trình chuyển trạng thái của hàng $`r`$. Tại hàng biên dưới cùng, $`W`$ phương trình biên tạo thành hệ $`W \times W`$ giải được trong $`O(W^3)`$.
3. **Khử Tuyến tính trên Cây ($`O(N)`$):** Khử toàn bộ $`N`$ phương trình trên cây chỉ trong hai lượt DFS (Mục 3.3, Định lý 2).

### 4.4 Kỳ vọng Ghép đôi & Mô-men Bậc cao (Mẫu bài Luogu `P4550`)

Khi chi phí của bước thứ $`k`$ bằng $`k`$ (nên tổng chi phí cho $`X`$ bước là $`1 + 2 + \dots + X = \frac{X(X+1)}{2}`$), việc dịch mọi bước tương lai thêm $`+1`$ làm chi phí của mỗi bước còn lại tăng thêm $`1`$. Do đó, nếu $`f[u]`$ là kỳ vọng số bước còn lại và $`g[u]`$ là kỳ vọng chi phí còn lại:

```math
g[u] = \sum_{u \to v} P(u \to v) \bigl(g[v] + f[v] + 1\bigr)
```

Chú ý cách duy trì cặp ghép đôi $`(f[u], g[u])`$ giúp ta không bao giờ cần tính toàn bộ phân phối của $`X`$. Tương tự, với chuỗi điểm bậc ba (`Luogu P1654`), duy trì bộ ba $`(E[L_i], E[L_i^2], E[\text{Score}_i])`$ trong bộ nhớ $`O(1)`$ mỗi bước.

### 4.5 Kỳ vọng Có điều kiện Khi Hấp thụ tại Một Trạng thái Cụ thể (Phép biến đổi $`h`$ của Doob)

Đôi khi bài toán hỏi $`E[\tau \mid X_\tau = t^*]`$ (kỳ vọng số bước *với điều kiện* đi tới một trạng thái hấp thụ cụ thể $`t^*`$ thay vì các trạng thái hấp thụ khác). Đặt $`h(u) = P(X_\tau = t^* \mid X_0 = u)`$ (tính trước bằng DP xác suất ngược hoặc giải hệ tuyến tính). Với mọi trạng thái $`u`$ có $`h(u) > 0`$, định lý Bayes cảm sinh một xích Markov tái trọng số:

```math
\tilde{P}(u \to v) = P(u \to v) \cdot \frac{h(v)}{h(u)}
```

Nhận thấy $`\sum_v \tilde{P}(u \to v) = \frac{1}{h(u)} \sum_v P(u \to v) h(v) = \frac{h(u)}{h(u)} = 1`$, và các trạng thái có $`h(v) = 0`$ tự động nhận xác suất chuyển bằng $`0`$. Chạy DP kỳ vọng ngược chuẩn trên $`\tilde{P}`$ sẽ thu được chính xác kỳ vọng có điều kiện $`E[\tau \mid X_\tau = t^*]`$.

### 4.6 Tóm tắt Độ phức tạp & Đánh đổi

| Kỹ thuật | Độ phức tạp Thời gian | Độ phức tạp Bộ nhớ | Độ chính xác / Số học | Bẫy chính |
| --- | --- | --- | --- | --- |
| Tính tuyến tính + Biến chỉ thị / Tổng đuôi | $`O(n)`$ | $`O(n)`$ hoặc $`O(1)`$ | Chính xác mod $`M`$ hoặc `long double` | Giả định độc lập cho tích/bình phương |
| DP Kỳ vọng Ngược | $`O(\lvert V \rvert + \lvert E \rvert)`$ | $`O(\lvert V \rvert)`$ | Chính xác mod $`M`$ hoặc `long double` | Quên chi phí cạnh khuyên trên tử số |
| Khử Gauss Đặc | $`O(N^3)`$ | $`O(N^2)`$ | `long double` hoặc mod $`M`$ | Thiếu chọn phần tử trụ / ma trận suy biến |
| Khử Tuyến tính trên Cây | $`O(N)`$ | $`O(N)`$ | Chính xác mod $`M`$ hoặc `long double` | Chia cho $`D_u \equiv 0 \pmod M`$ |
| Min-Max + FMT (SOS DP) | $`O(n 2^n)`$ | $`O(2^n)`$ | `long double` hoặc mod $`M`$ | Bit không thể chạm ($`1 - F[\overline{T}] = 0`$) |
| PGF + Biên KMP | $`O(L)`$ | $`O(L)`$ | Chính xác mod $`M`$ | Nhầm độ dài biên (border) với chu kỳ (period) |
| Hàm thế Martingale | $`O(S)`$ | $`O(S)`$ | Chính xác mod $`M`$ | Không kiểm tra $`E[\tau] < \infty`$ / tính bị chặn |
| Lũy thừa Ma trận | $`O(S^3 \log K)`$ | $`O(S^2)`$ | Chính xác mod $`M`$ | Chuyển vị nhầm ma trận ngẫu nhiên theo hàng/cột |

---

## 5. Cài đặt Tham chiếu Chuẩn mực (`C++23`) & Hàng rào Phòng lỗi

### 5.1 Bộ Công cụ Xác suất & Kỳ vọng `C++23` Sẵn sàng Thi đấu

Đoạn mã `C++23` tự chứa dưới đây đóng gói bốn động cơ tái sử dụng cốt lõi cần thiết cho các bài xác suất mức 1800–2800 — `ModInt<MOD>` kèm tiền xử lý nghịch đảo tuyến tính $`O(N)`$, khử Gauss modulo & số thực có chọn phần tử trụ từng phần, bao hàm - loại trừ Min-Max kết hợp SOS DP $`O(n 2^n)`$, kỳ vọng chạm xâu PGF/KMP và khử thời gian chạm trên cây $`O(N)`$ — đi kèm bộ kiểm thử tự động tất định.

```cpp
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <optional>
#include <span>
#include <stdexcept>
#include <vector>

namespace prob {

template <uint32_t MOD>
struct ModInt {
    uint32_t v = 0;

    constexpr ModInt() = default;
    constexpr ModInt(int64_t x) {
        int64_t r = x % static_cast<int64_t>(MOD);
        if (r < 0) r += MOD;
        v = static_cast<uint32_t>(r);
    }

    constexpr ModInt& operator+=(ModInt o) {
        v += o.v;
        if (v >= MOD) v -= MOD;
        return *this;
    }
    constexpr ModInt& operator-=(ModInt o) {
        v = (v >= o.v) ? (v - o.v) : (v + MOD - o.v);
        return *this;
    }
    constexpr ModInt& operator*=(ModInt o) {
        v = static_cast<uint32_t>((static_cast<uint64_t>(v) * o.v) % MOD);
        return *this;
    }
    constexpr ModInt pow(uint64_t e) const {
        ModInt res(1), base = *this;
        while (e > 0) {
            if (e & 1ULL) res *= base;
            base *= base;
            e >>= 1ULL;
        }
        return res;
    }
    constexpr ModInt inv() const {
        assert(v != 0 && "Modular inverse of 0 is undefined");
        return pow(MOD - 2);
    }
    constexpr ModInt& operator/=(ModInt o) { return *this *= o.inv(); }

    friend constexpr ModInt operator+(ModInt a, ModInt b) { return a += b; }
    friend constexpr ModInt operator-(ModInt a, ModInt b) { return a -= b; }
    friend constexpr ModInt operator*(ModInt a, ModInt b) { return a *= b; }
    friend constexpr ModInt operator/(ModInt a, ModInt b) { return a /= b; }
    friend constexpr bool operator==(ModInt a, ModInt b) = default;
};

using Mint = ModInt<998244353>;

// Bảng nghịch đảo modulo tuyến tính O(n): inv[i] = i^{-1} mod MOD
template <uint32_t MOD>
std::vector<ModInt<MOD>> build_linear_inverses(int n) {
    std::vector<ModInt<MOD>> inv(n + 1);
    if (n >= 1) inv[1] = ModInt<MOD>(1);
    for (int i = 2; i <= n; ++i) {
        inv[i] = ModInt<MOD>(MOD - MOD / i) * inv[MOD % i];
    }
    return inv;
}

// Động cơ 1A: Khử Gauss trên số thực có chọn phần tử trụ từng phần
// Giải A * x = b trong O(n^3) bằng long double 80-bit trên x86-64.
std::optional<std::vector<long double>> solve_linear_real(
    std::vector<std::vector<long double>> a,
    std::vector<long double> b,
    long double eps = 1e-12L
) {
    const int n = static_cast<int>(a.size());
    for (int col = 0; col < n; ++col) {
        int pivot = col;
        for (int r = col + 1; r < n; ++r) {
            if (std::abs(a[r][col]) > std::abs(a[pivot][col])) {
                pivot = r;
            }
        }
        if (std::abs(a[pivot][col]) < eps) return std::nullopt;
        std::swap(a[col], a[pivot]);
        std::swap(b[col], b[pivot]);

        const long double inv_diag = 1.0L / a[col][col];
        for (int c = col; c < n; ++c) a[col][c] *= inv_diag;
        b[col] *= inv_diag;

        for (int r = 0; r < n; ++r) {
            if (r == col || std::abs(a[r][col]) < eps) continue;
            const long double factor = a[r][col];
            for (int c = col; c < n; ++c) a[r][c] -= factor * a[col][c];
            b[r] -= factor * b[col];
        }
    }
    return b;
}

// Động cơ 1B: Khử Gauss Modulo chính xác cho Xích Markov Hấp thụ
template <uint32_t MOD>
std::optional<std::vector<ModInt<MOD>>> solve_linear_mod(
    std::vector<std::vector<ModInt<MOD>>> a,
    std::vector<ModInt<MOD>> b
) {
    const int n = static_cast<int>(a.size());
    for (int col = 0; col < n; ++col) {
        int pivot = -1;
        for (int r = col; r < n; ++r) {
            if (a[r][col].v != 0) {
                pivot = r;
                break;
            }
        }
        if (pivot == -1) return std::nullopt;
        std::swap(a[col], a[pivot]);
        std::swap(b[col], b[pivot]);

        const auto inv_diag = a[col][col].inv();
        for (int c = col; c < n; ++c) a[col][c] *= inv_diag;
        b[col] *= inv_diag;

        for (int r = 0; r < n; ++r) {
            if (r == col || a[r][col].v == 0) continue;
            const auto factor = a[r][col];
            for (int c = col; c < n; ++c) a[r][c] -= factor * a[col][c];
            b[r] -= factor * b[col];
        }
    }
    return b;
}

// Động cơ 2: Bao hàm - Loại trừ Min-Max + SOS DP (FMT) trong O(n * 2^n)
// Cho p[mask] (tổng = 1), trả về E[số bước tới khi OR bitwise đạt (1<<n)-1],
// hoặc std::nullopt nếu tồn tại bit không bao giờ được bật.
std::optional<long double> expected_all_bits_or(int n, std::vector<long double> p) {
    const int full = (1 << n) - 1;
    assert(static_cast<int>(p.size()) == (1 << n));

    // SOS DP: sos[mask] = sum_{sub subset mask} p[sub]
    std::vector<long double> sos = std::move(p);
    for (int bit = 0; bit < n; ++bit) {
        for (int mask = 0; mask <= full; ++mask) {
            if (mask & (1 << bit)) {
                sos[mask] += sos[mask ^ (1 << bit)];
            }
        }
    }

    long double ans = 0.0L;
    for (int mask = 1; mask <= full; ++mask) {
        const long double p_hit = 1.0L - sos[full ^ mask];
        if (p_hit <= 1e-15L) return std::nullopt;  // Tập bit không thể chạm
        const long double e_min = 1.0L / p_hit;
        if (std::popcount(static_cast<uint32_t>(mask)) & 1) {
            ans += e_min;
        } else {
            ans -= e_min;
        }
    }
    return ans;
}

// Động cơ 3: Công thức Biên PGF + KMP ([CTSC2006] Singing Kingdom) trong O(L)
// Trả về E[số bước tới khi mẫu s xuất hiện như hậu tố] trên bảng chữ cái cỡ m.
template <uint32_t MOD>
ModInt<MOD> expected_string_hitting_time(std::span<const int> s, int alphabet_size) {
    const int L = static_cast<int>(s.size());
    if (L == 0) return ModInt<MOD>(0);

    std::vector<int> pi(L, 0);
    for (int i = 1; i < L; ++i) {
        int j = pi[i - 1];
        while (j > 0 && s[i] != s[j]) j = pi[j - 1];
        if (s[i] == s[j]) ++j;
        pi[i] = j;
    }

    std::vector<ModInt<MOD>> pw(L + 1, ModInt<MOD>(1));
    for (int i = 1; i <= L; ++i) pw[i] = pw[i - 1] * ModInt<MOD>(alphabet_size);

    ModInt<MOD> ans(0);
    for (int len = L; len > 0; len = pi[len - 1]) {
        ans += pw[len];
    }
    return ans;
}

// Động cơ 4: Khử tuyến tính trên cây O(N): E[u] = A[u] * E[fa[u]] + B[u]
// Tính kỳ vọng số bước từ mọi đỉnh tới khi chạm bất kỳ đỉnh nào trong `absorbing`.
// Trả về kỳ vọng modulo (0 cho các đỉnh hấp thụ).
template <uint32_t MOD>
std::vector<ModInt<MOD>> tree_hitting_time_to_set(
    int n,
    int root,
    const std::vector<std::vector<int>>& adj,
    const std::vector<bool>& absorbing
) {
    auto inv = build_linear_inverses<MOD>(n);
    std::vector<int> parent(n, -1);
    std::vector<int> order;
    order.reserve(n);

    // Duyệt BFS/DFS lặp để tránh tràn ngăn xếp trên cây suy biến dạng đường thẳng
    order.push_back(root);
    for (int i = 0; i < static_cast<int>(order.size()); ++i) {
        int u = order[i];
        for (int v : adj[u]) {
            if (v == parent[u]) continue;
            parent[v] = u;
            order.push_back(v);
        }
    }

    std::vector<ModInt<MOD>> A(n, ModInt<MOD>(0)), B(n, ModInt<MOD>(0));
    for (int i = n - 1; i >= 0; --i) {
        int u = order[i];
        if (absorbing[u]) {
            A[u] = ModInt<MOD>(0);
            B[u] = ModInt<MOD>(0);
            continue;
        }
        const int deg = static_cast<int>(adj[u].size());
        const auto inv_deg = inv[deg];
        ModInt<MOD> sum_A(0), sum_B(0);
        for (int v : adj[u]) {
            if (v == parent[u]) continue;
            sum_A += A[v];
            sum_B += B[v];
        }
        // E[u] = 1 + (1/deg) * (E[fa] + sum_{v in ch} (A[v]*E[u] + B[v]))
        // => (1 - sum_A/deg) * E[u] = (1/deg) * E[fa] + (1 + sum_B/deg)
        const auto denom = ModInt<MOD>(1) - sum_A * inv_deg;
        const auto inv_denom = denom.inv();
        A[u] = (parent[u] == -1 ? ModInt<MOD>(0) : inv_deg) * inv_denom;
        B[u] = (ModInt<MOD>(1) + sum_B * inv_deg) * inv_denom;
    }

    std::vector<ModInt<MOD>> E(n, ModInt<MOD>(0));
    for (int u : order) {
        if (absorbing[u]) {
            E[u] = ModInt<MOD>(0);
        } else if (parent[u] == -1) {
            E[u] = B[u];
        } else {
            E[u] = A[u] * E[parent[u]] + B[u];
        }
    }
    return E;
}

}  // namespace prob

int main() {
    using namespace prob;

    // Kiểm thử 1: Xích Markov hấp thụ 2 trạng thái (E0 = 1 + 0.5*E0 + 0.5*E1, E1 = 1 + 0.5*E0)
    // Nghiệm chính xác: E0 = 6, E1 = 4.
    {
        auto res = solve_linear_real({{0.5L, -0.5L}, {-0.5L, 1.0L}}, {1.0L, 1.0L});
        assert(res.has_value());
        assert(std::abs((*res)[0] - 6.0L) < 1e-12L);
        assert(std::abs((*res)[1] - 4.0L) < 1e-12L);

        const Mint half = Mint(2).inv();
        auto mres = solve_linear_mod<998244353>(
            {{half, Mint(0) - half}, {Mint(0) - half, Mint(1)}},
            {Mint(1), Mint(1)}
        );
        assert(mres.has_value());
        assert((*mres)[0] == Mint(6) && (*mres)[1] == Mint(4));
    }

    // Kiểm thử 2: Min-Max + SOS DP trên bài thu thập phiếu 2 bit đều:
    // p = {0, 0.5, 0.5, 0} => E[chạm cả 2 bit] = 1 + 2 = 3.
    {
        auto res = expected_all_bits_or(2, {0.0L, 0.5L, 0.5L, 0.0L});
        assert(res.has_value());
        assert(std::abs(*res - 3.0L) < 1e-12L);
    }

    // Kiểm thử 3: PGF + KMP cho mẫu nhị phân "ABA" (1, 0, 1) trên m = 2:
    // Các biên có độ dài 3 và 1 => E[X] = 2^3 + 2^1 = 10.
    {
        const std::vector<int> pat = {1, 0, 1};
        const auto ans = expected_string_hitting_time<998244353>(pat, 2);
        assert(ans == Mint(10));
    }

    // Kiểm thử 4: Thời gian chạm trên cây đường thẳng 0 - 1 - 2 với gốc hấp thụ 0:
    // Theo công thức Wang Xiuhan f[u] = 2*sz(u) - 1:
    // f[2] = 2*1 - 1 = 1 (2 -> 1), f[1] = 2*2 - 1 = 3 (1 -> 0) => E[1] = 3, E[2] = 4.
    {
        std::vector<std::vector<int>> adj = {{1}, {0, 2}, {1}};
        std::vector<bool> absorbing = {true, false, false};
        auto E = tree_hitting_time_to_set<998244353>(3, 0, adj, absorbing);
        assert(E[0] == Mint(0) && E[1] == Mint(3) && E[2] == Mint(4));
    }

    std::cout << "All C++23 probability toolkit self-tests passed!\n";
    return 0;
}
```

### 5.2 Hàng rào Phòng lỗi & Danh sách Kiểm tra Stress-Test Chống `WRONG_ANSWER`

Vì **`WRONG_ANSWER` (52/126)** là lỗi không AC chính của bạn, hãy rà soát đủ 8 bất biến sau trước khi nộp bất kỳ lời giải xác suất nào:

1. **Kiểm tra Bảo toàn Tổng hàng:** Trong mọi bảng chuyển DP hoặc ma trận Markov, khẳng định tổng xác suất chuyển đi ra từ mọi trạng thái không hấp thụ bằng $`1`$ (hoặc `std::abs(sum - 1.0L) < 1e-12L` hoặc `sum == Mint(1)`).
2. **Không Giả định Độc lập Ngầm:** Bất cứ khi nào công thức nhân hai kỳ vọng ($`E[X] E[Y]`$) hoặc bình phương một kỳ vọng ($`(E[X])^2`$), hãy dừng lại kiểm tra xem $`X`$ và $`Y`$ có độc lập chặt chẽ hay không. Nếu không, duy trì mô-men đồng thời một cách tường minh (ví dụ $`E[L_i^2]`$ trong `Luogu P1654`).
3. **Mặc định Dùng DP Ngược:** Tuyệt đối không viết DP kỳ vọng xuôi không trọng số. Hãy dùng DP kỳ vọng ngược $`E[u]`$ (tới khi hấp thụ) hoặc duy trì cặp có trọng số xác suất $`(p[u], S[u])`$ với $`S[u] = p[u] \cdot E[\text{cost} \mid \text{visit } u]`$.
4. **Kiểm tra Tử số Cạnh khuyên:** Xác minh rằng $`E[u] = \frac{p_{\text{self}} \cdot w(u, u) + \sum_{v \neq u} P(u \to v)(w(u, v) + E[v])}{1 - p_{\text{self}}}`$ giữ lại $`p_{\text{self}} \cdot w(u, u)`$ trên tử số và có kiểm tra trường hợp $`p_{\text{self}} = 1`$.
5. **Kiểm tra Biên & Trạng thái Suy biến:** Kiểm thử tường minh $`n = 1`$, $`p = 0`$, $`p = 1`$, trạng thái ban đầu đã là trạng thái dừng ($`X_0 \in T \implies E = 0`$), và tập hấp thụ không thể đi tới (`-1` hoặc `INF`).
6. **An toàn Phép chia Modulo:** Không bao giờ chia cho $`Q \bmod M`$ mà chưa kiểm tra $`Q \not\equiv 0 \pmod M`$; luôn chuẩn hóa hiệu âm qua `ModInt` trước khi nhân.
7. **Duyệt Cây bằng Vòng lặp:** Trên các bài bước đi ngẫu nhiên trên cây ($`n \le 2 \cdot 10^5`$), sử dụng thứ tự BFS/tô-pô lặp (như hàm `tree_hitting_time_to_set` ở trên) để tránh tràn ngăn xếp trên đồ thị đường thẳng.
8. **Kiểm chứng Chéo Trạng thái Nhỏ / Monte Carlo:** Trên các bài 1900+, viết 20 dòng khử Gauss vét cạn (cho $`N \le 30`$) hoặc bộ mô phỏng Monte Carlo $`10^6`$ phép thử dùng `std::mt19937_64` trên dữ liệu nhỏ ($`n \le 5`$) để đối chiếu công thức $`O(n)`$ / hệ thức martingale với thực tế trước khi nộp.

---

## 6. Bộ Bài tập Tuyển chọn Theo Chủ đề (Lộ trình Luyện tập Cá nhân hóa)

Mọi bài tập Codeforces bên dưới đã được kiểm tra đối chiếu với `solved_problem_ids` trong `data/cf_profile.json` (**không trùng lặp**; đặc biệt `1540B` đã bị loại trừ). Các bài tập được tuyển chọn trên **Codeforces**, **Luogu** và **QOJ**, hiệu chỉnh theo khoảng mục tiêu **1800–2000** của `Raiden_Shougun`.

### 6.1 Nền tảng / Khởi động (Dưới Khoảng Mục tiêu: CF 1500–1700)

| Nền tảng & Bài tập | Rating / Độ khó | Biến thể / Kỹ thuật con Kiểm tra | Gợi ý Khởi đầu 1 Dòng (Không tiết lộ lời giải) |
| --- | --- | --- | --- |
| [Codeforces 839C — Journey](https://codeforces.com/problemset/problem/839/C) | CF 1500 | DP kỳ vọng ngược trên cây | Lấy trung bình kỳ vọng độ dài đường đi còn lại của các cây con, phân biệt bậc đỉnh gốc với đỉnh không phải gốc. |
| [Codeforces 518D — Ilya and Escalator](https://codeforces.com/problemset/problem/518/D) | CF 1600 | DP xác suất xuôi có biên hấp thụ | Duy trì $`dp[i][j]`$ = xác suất có $`j`$ người trên thang cuốn sau $`i`$ giây, lưu ý $`j = n`$ là biên hấp thụ. |
| [Codeforces 1753C — Wish I Knew How to Sort](https://codeforces.com/problemset/problem/1753/C) | CF 1700 | Tổng phân phối hình học + nghịch đảo modulo | Đếm số lượng chữ số `0` nằm ngoài tiền tố độ dài `cnt0`; chỉ các phép hoán đổi giữa những số `0` này với số `1` sai vị trí mới làm giảm số đếm. |

### 6.2 Trọng tâm Mục tiêu (1800–2000 & Luogu Tương đương)

| Nền tảng & Bài tập | Rating / Độ khó | Biến thể / Kỹ thuật con Kiểm tra | Gợi ý Khởi đầu 1 Dòng (Không tiết lộ lời giải) |
| --- | --- | --- | --- |
| [Codeforces 148D — Bag of mice](https://codeforces.com/problemset/problem/148/D) | CF 1800 | DP xác suất ngược có nhớ trên trạng thái trò chơi | Đặt $`f(w, b)`$ là xác suất thắng của công chúa vào đầu lượt đi của cô và khai triển trọn một chu kỳ công chúa – rồng – chuột trốn. |
| [Codeforces 1523E — Crypto Lights](https://codeforces.com/problemset/problem/1523/E) | CF 2000 | Công thức tổng đuôi + tổ hợp chia kẹo Euler | Dùng $`E[X] = 1 + \sum_{i \ge 1} P(X > i)`$ và đếm các tập con $`i`$ phần tử hợp lệ có khoảng cách đôi một ít nhất $`k`$. |
| [Codeforces 235B — Let's Play Osu!](https://codeforces.com/problemset/problem/235/B) | CF 2000 | Tính tuyến tính của kỳ vọng cho điểm chuỗi bậc hai | Khai triển $`(L + 1)^2 - L^2 = 2L + 1`$ cho phép cộng dồn phần tăng kỳ vọng điểm chỉ bằng $`E[L_{i-1}]`$. |
| [Luogu P1654 — OSU!](https://www.luogu.com.cn/problem/P1654) | Luogu 省选/NOI− (~CF 2000) | DP chuỗi mô-men bậc cao ($`E[L]`$, $`E[L^2]`$, $`E[L^3]`$) | Duy trì đồng thời $`E[L_i]`$ và $`E[L_i^2]`$ để có thể cộng thêm $`p_i(3 E[L_{i-1}^2] + 3 E[L_{i-1}] + 1)`$ ở mỗi bước. |
| [Luogu P4550 — 收集邮票](https://www.luogu.com.cn/problem/P4550) | Luogu 省选/NOI− (~CF 2000) | DP kỳ vọng ngược ghép đôi + khử cạnh khuyên | Giải ngược kỳ vọng số lượt mua còn lại $`f[i]`$ trước, rồi ghép nó vào kỳ vọng chi phí bậc hai còn lại $`g[i]`$. |

### 6.3 Thử thách / Cấp độ Olympiad (Trên Khoảng Mục tiêu: CF 2100+, Luogu NOI/省选, QOJ)

| Nền tảng & Bài tập | Rating / Độ khó | Biến thể / Kỹ thuật con Kiểm tra | Gợi ý Khởi đầu 1 Dòng (Không tiết lộ lời giải) |
| --- | --- | --- | --- |
| [Codeforces 1265E — Beautiful Mirrors](https://codeforces.com/problemset/problem/1265/E) | CF 2100 | Truy hồi tuyến tính xích Markov khởi động lại khi thất bại | Biểu diễn $`E[i]`$ (kỳ vọng số ngày vượt qua gương $`i`$) theo $`E[i - 1]`$ và khử nhánh quay lại gương $`1`$. |
| [Codeforces 1151F — Sonya and Informatics](https://codeforces.com/problemset/problem/1151/F) | CF 2100 | Lũy thừa ma trận xích Markov cố định số bước | Chỉ cần theo dõi số chữ số `0` hiện nằm trong tiền tố độ dài `cnt0` và nâng ma trận chuyển $`(c + 1) \times (c + 1)`$ lên lũy thừa $`k`$. |
| [Codeforces 280C — Game on Tree](https://codeforces.com/problemset/problem/280/C) | CF 2200 | Phân rã biến chỉ thị trên hoán vị ngẫu nhiên | Một đỉnh $`v`$ được bấm trực tiếp khi và chỉ khi nó xuất hiện trước mọi tổ tiên của nó trong một hoán vị ngẫu nhiên đều các đỉnh. |
| [Luogu P3232 — \[HNOI2013\] 游走](https://www.luogu.com.cn/problem/P3232) | Luogu 省选/NOI− (~CF 2300) | Khử Gauss xích Markov hấp thụ + tham lam | Giải hệ tuyến tính $`(n - 1) \times (n - 1)`$ tìm kỳ vọng số lần thăm đỉnh $`f[u]`$, quy đổi sang kỳ vọng cạnh và sắp xếp tham lam. |
| [Luogu P3175 — \[HAOI2015\] 按位或](https://www.luogu.com.cn/problem/P3175) | Luogu 省选/NOI− (~CF 2400) | Bao hàm - loại trừ Min-Max + FMT / SOS DP | Chuyển bài toán về $`E[\min(T)] = \frac{1}{1 - P(\text{subset of } \overline{T})}`$ và tính tổng trên tập con trong $`O(n 2^n)`$. |
| [QOJ #2034 — Coin Flipping (ZJOI 2013)](https://qoj.ac/problem/2034) | QOJ Provincial (~CF 2500) | Hàm sinh Xác suất (PGF) + biên KMP | Mô hình hóa thời điểm dừng bằng đa thức biên PGF và liên hệ $`F'(1)`$ với hàm sinh chưa hoàn thành $`G(1)`$. |
| [Codeforces 1349D — Slime and Biscuits](https://codeforces.com/problemset/problem/1349/D) | CF 2600 | Martingale thời gian rời rạc + Định lý Dừng Tùy chọn | Xây dựng hàm thế cộng tính $`\Phi(a) = \sum f(a_i)`$ có độ trôi mỗi bước bằng $`-1`$ và giải truy hồi sai phân 1 chiều trong $`O(\sum a_i)`$. |
| [Luogu P4548 — \[CTSC2006\] 歌唱王国](https://www.luogu.com.cn/problem/P4548) | Luogu NOI/NOI+/CTS (~CF 2600) | PGF + hàm tiền tố KMP / martingale đặt cược | Viết đẳng thức cưỡng bức hậu tố của PGF và thay $`z = 1`$ để quy đáp án về tổng các lũy thừa của $`m`$ trên mọi biên của $`S`$. |
| [Luogu P5643 — \[PKUWC2018\] 随机游走](https://www.luogu.com.cn/problem/P5643) | Luogu NOI/NOI+/CTS (~CF 2700) | Bao hàm - loại trừ Min-Max + khử trên cây $`O(n)`$ + FMT | Với mỗi tập con $`T`$, tính $`E[\min(T)]`$ bằng khử từ dưới lên $`E[u] = A_u E[\text{fa}(u)] + B_u`$, rồi dùng SOS DP trả lời mọi truy vấn trong $`O(1)`$. |
| [QOJ #3274 — 随机游走 (CTT 2021)](https://qoj.ac/problem/3274) | QOJ CTT (~CF 3000+) | Kỳ vọng bước đi ngẫu nhiên trên đồ thị có hướng + DP | Biểu diễn kỳ vọng thời gian chạm trên đường đi có hướng mở rộng qua các biến sai phân bước và tối ưu cạnh thêm vào bằng DP. |

---

## 7. Trích dẫn Nguồn Gốc Chính

1. **OI Wiki (Nền tảng Chuẩn, Chứng minh & Độ phức tạp):**
   - [OI Wiki — 概率论基本概念 (Basic Probability Concepts)](https://oi-wiki.org/math/probability/basic/)
   - [OI Wiki — 条件概率与独立性 (Conditional Probability & Independence)](https://oi-wiki.org/math/probability/conditional-probability/)
   - [OI Wiki — 随机变量 (Random Variables)](https://oi-wiki.org/math/probability/random-variable/)
   - [OI Wiki — 随机变量的数字特征 (Numerical Characteristics of Random Variables)](https://oi-wiki.org/math/probability/expectation/)
   - [OI Wiki — 概率不等式 (Probability Inequalities)](https://oi-wiki.org/math/probability/inequality/)
   - [OI Wiki — 概率 DP (Probability & Expectation DP)](https://oi-wiki.org/dp/probability/)
   - [OI Wiki — 容斥原理 (Inclusion-Exclusion Principle — Min-Max Inclusion-Exclusion)](https://oi-wiki.org/math/combinatorics/incexcp/)
   - [OI Wiki — 生成函数简介 (Introduction to Generating Functions)](https://oi-wiki.org/math/gen-func/intro/)

2. **Tuyển tập Bài báo Đội tuyển Quốc gia Trung Quốc (国家集训队论文 / NOI & IOI China National Candidate Team Papers):**
   - **梅诗珂 (Mei Shike), 2009** — 《信息学竞赛中概率问题求解初探》 (*2009 年全国青少年信息学奥林匹克中国国家集训队论文集*).
   - **汤可因 (Tang Keyin), 2009** — 《浅析竞赛中一类数学期望问题的解决方法》 (*2009 年全国青少年信息学奥林匹克中国国家集训队论文集*).
   - **杨懋龙 (Yang Maolong), 2018** — 《浅谈生成函数在掷骰子问题上的应用》 (*2018 年 IOI 中国国家候选队论文集*).
   - **王修涵 (Wang Xiuhan), 2019** — 《浅谈图模型上的随机游走问题》 (*2019 年 IOI 中国国家候选队论文集*).
   - **彭博 (Peng Bo), 2021** — 《鞅与一类关于停时的概率与期望问题》 (*2021 年 IOI 中国国家候选队论文集*).

3. **Các Nền tảng Bài tập Chính thức & Nguồn Chuẩn Đã xác minh:**
   - [Codeforces Problemset & API](https://codeforces.com/apiHelp) — `839C`, `518D`, `1753C`, `148D`, `1523E`, `235B`, `1265E`, `1151F`, `280C`, `1349D`.
   - [Luogu](https://www.luogu.com.cn/) — `P1654`, `P4550`, `P3232`, `P3175`, `P4548`, `P5643`.
   - [QOJ](https://qoj.ac/) — `#2034`, `#3274`.

4. **Kiểm chứng Chéo Quốc tế & Kho Nghiên cứu Cục bộ:**
   - [CP-Algorithms](https://cp-algorithms.com/) — Kiểm chứng chéo nghịch đảo modulo và khử Gauss.
   - [USACO Guide](https://usaco.guide/) — Kiểm chứng chéo kỳ vọng và tổ hợp.
   - Ghi chú nghiên cứu gốc có trích dẫn: [docs/research/probabilities.md](../research/probabilities.md).
