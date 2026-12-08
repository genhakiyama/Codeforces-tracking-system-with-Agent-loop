# Ghi chú Nghiên cứu: Xác suất và Kỳ vọng trong Lập trình Thi đấu

> **Chủ đề:** Xác suất, Kỳ vọng, Quy hoạch động Xác suất/Kỳ vọng (Probability/Expectation DP), Xích Markov, Nguyên lý Bao hàm - Loại trừ Min-Max, Hàm sinh Xác suất (PGF) và Martingale  
> **Ngữ cảnh Hồ sơ:** Cá nhân hóa cho tài khoản Codeforces `Raiden_Shougun` (Rating 1764, Expert; Khoảng luyện tập đề xuất: 1800–2000; Lỗi không AC chủ đạo: `WRONG_ANSWER` [52/126]; Ngôn ngữ ưu tiên: `C++23` — xem [cf_profile.md](../../data/cf_profile.md)).  
> **Trạng thái Xác minh:** Các nguồn gốc chính đã được kiểm chứng nghiêm ngặt theo thứ tự ưu tiên của `SPEC.md` §2.3 (OI Wiki, Tuyển tập bài báo Đội tuyển Quốc gia Trung Quốc, Codeforces/Luogu/QOJ, CP-Algorithms/USACO Guide). Tất cả các bài tập Codeforces đều đã được xác minh không trùng lặp với `solved_problem_ids` trong `data/cf_profile.json` (đặc biệt loại trừ `1540B`).

---

## 1. Bản đồ Nguồn Gốc Chính (Theo Thứ tự Ưu tiên)

1. **OI Wiki (Định nghĩa chuẩn, Chứng minh, Biến thể & Độ phức tạp):**
   - [OI Wiki — 概率论基本概念 (Basic Probability Concepts)](https://oi-wiki.org/math/probability/basic/) — Không gian xác suất $`(\Omega, \mathcal{F}, P)`$, hệ tiên đề Kolmogorov, tính đơn điệu và nguyên lý bao hàm - loại trừ cho biến cố.
   - [OI Wiki — 条件概率与独立性 (Conditional Probability & Independence)](https://oi-wiki.org/math/probability/conditional-probability/) — Xác suất có điều kiện, quy tắc nhân, công thức xác suất toàn phần, định lý Bayes và độc lập toàn phần so với độc lập từng đôi.
   - [OI Wiki — 随机变量 (Random Variables)](https://oi-wiki.org/math/probability/random-variable/) — Biến ngẫu nhiên rời rạc/liên tục, PMF/PDF/CDF, phân phối hình học, nhị thức và phân phối đều.
   - [OI Wiki — 随机变量的数字特征 (Numerical Characteristics of Random Variables)](https://oi-wiki.org/math/probability/expectation/) — Kỳ vọng, tính tuyến tính của kỳ vọng, phương sai, hiệp phương sai, kỳ vọng có điều kiện và công thức kỳ vọng toàn phần.
   - [OI Wiki — 概率不等式 (Probability Inequalities)](https://oi-wiki.org/math/probability/inequality/) — Các chặn Markov, Chebyshev, Chernoff và Hoeffding (thiết yếu khi phân tích thuật toán ngẫu nhiên).
   - [OI Wiki — 概率 DP (Probability & Expectation DP)](https://oi-wiki.org/dp/probability/) — DP xác suất xuôi, DP kỳ vọng ngược, chuyển trạng thái trên DAG so với đồ thị có chu trình và khử Gauss.
   - [OI Wiki — 容斥原理 (Inclusion-Exclusion Principle — Min-Max Inclusion-Exclusion)](https://oi-wiki.org/math/combinatorics/incexcp/) — Nguyên lý bao hàm - loại trừ Min-Max, dạng kỳ vọng và tổng quát hóa Min-Max thứ $`k`$.
   - [OI Wiki — 生成函数简介 (Introduction to Generating Functions)](https://oi-wiki.org/math/gen-func/intro/) — Nền tảng chuỗi lũy thừa hình thức làm cơ sở cho Hàm sinh Xác suất (PGF).

2. **Tuyển tập Bài báo Đội tuyển Quốc gia Trung Quốc (国家集训队论文 / NOI & IOI China National Candidate Team Papers):**
   - **梅诗珂 (Mei Shike), 2009** — 《信息学竞赛中概率问题求解初探》 (*2009 年全国青少年信息学奥林匹克中国国家集训队论文集*). Hệ thống hóa mô hình hóa xác suất nền tảng trong OI, xây dựng không gian trạng thái, chuyển trạng thái xác suất trên đồ thị và các bài toán xác suất lý thuyết trò chơi.
   - **汤可因 (Tang Keyin), 2009** — 《浅析竞赛中一类数学期望问题的解决方法》 (*2009 年全国青少年信息学奥林匹克中国国家集训队论文集*). Tài liệu tham khảo kinh điển của OI về kỳ vọng toán học: tính tuyến tính của kỳ vọng, DP kỳ vọng ngược, khử Gauss cho đồ thị trạng thái có chu trình, DP kỳ vọng trên cây và lũy thừa ma trận (kèm các ví dụ kinh điển như `[NOI2005] 聪聪与可可`).
   - **杨懋龙 (Yang Maolong), 2018** — 《浅谈生成函数在掷骰子问题上的应用》 (*2018 年 IOI 中国国家候选队论文集*). Giới thiệu có hệ thống Hàm sinh Xác suất (PGF) cho các bài toán thời điểm dừng rời rạc và khớp xâu (ví dụ `[CTSC2006] 歌唱王国`), liên kết đạo hàm PGF $`F'(1) = E[X]`$ với đa thức biên (border) KMP.
   - **王修涵 (Wang Xiuhan), 2019** — 《浅谈图模型上的随机游走问题》 (*2019 年 IOI 中国国家候选队论文集*). Phân tích chuyên sâu về bước đi ngẫu nhiên (random walk) trên đồ thị có hướng/vô hướng và trên cây: thời gian chạm (hitting time), xác suất hấp thụ, khử Gauss, khử quan hệ tuyến tính trên cây, phương pháp biến chính (主元法) và mối liên hệ với định lý ma trận-cây.
   - **彭博 (Peng Bo), 2021** — 《鞅与一类关于停时的概率与期望问题》 (*2021 年 IOI 中国国家候选队论文集*). Hình thức hóa martingale thời gian rời rạc, thời điểm dừng và Định lý Dừng Tùy chọn của Doob trong lập trình thi đấu, chỉ ra cách xây dựng hàm thế có độ trôi bằng 0 (zero-drift potential function) để giải kỳ vọng thời điểm dừng phức tạp ở dạng đóng hoặc thời gian tuyến tính mà không cần giải toàn bộ hệ phương trình chuyển trạng thái.

3. **Các Nền tảng Bài tập Chính thức (Siêu dữ liệu, Ràng buộc, Độ khó & Nhãn chuẩn đã xác minh):**
   - **Codeforces** (`https://codeforces.com/problemset` và [Codeforces API](https://codeforces.com/apiHelp))
   - **Luogu** (`https://www.luogu.com.cn/`)
   - **QOJ** (`https://qoj.ac/`)

4. **Kiểm chứng chéo Quốc tế:**
   - [CP-Algorithms](https://cp-algorithms.com/) — Kiểm chứng chéo về nghịch đảo modulo, khử Gauss theo modulo số nguyên tố hoặc trên số thực dấu phẩy động và các đẳng thức tổ hợp.
   - [USACO Guide — Expected Value / Combinatorics](https://usaco.guide/) — Kiểm chứng chéo về sư phạm tính tuyến tính của kỳ vọng và phân loại bài tập chuẩn trên Codeforces.

---

## 2. Nền tảng Hình thức & Định nghĩa Tiên đề (OI Wiki)

### 2.1 Không gian Xác suất & Xác suất có Điều kiện

Từ [OI Wiki — 概率论基本概念](https://oi-wiki.org/math/probability/basic/) và [OI Wiki — 条件概率与独立性](https://oi-wiki.org/math/probability/conditional-probability/):

- Một **không gian xác suất** là bộ ba $`(\Omega, \mathcal{F}, P)`$, trong đó $`\Omega`$ là không gian mẫu, $`\mathcal{F}`$ là một $`\sigma`$-đại số các biến cố, và $`P : \mathcal{F} \to [0, 1]`$ thỏa mãn $`P(\Omega) = 1`$ cùng tính cộng đếm được với các biến cố đôi một xung khắc.
- **Xác suất có điều kiện:** Với các biến cố $`A, B`$ có $`P(B) > 0`$:

```math
P(A \mid B) = \frac{P(A \cap B)}{P(B)}
```

- **Công thức xác suất toàn phần:** Nếu $`\{B_1, B_2, \dots, B_n\}`$ là một phân hoạch của $`\Omega`$ với $`P(B_i) > 0`$, thì với mọi biến cố $`A`$:

```math
P(A) = \sum_{i=1}^{n} P(A \mid B_i) P(B_i)
```

- **Định lý Bayes:**

```math
P(B_k \mid A) = \frac{P(A \mid B_k) P(B_k)}{\sum_{i=1}^{n} P(A \mid B_i) P(B_i)}
```

- **Tính độc lập:** Hai biến cố $`A`$ và $`B`$ độc lập khi và chỉ khi $`P(A \cap B) = P(A) P(B)`$. Lưu ý: tính độc lập từng đôi giữa ba biến cố trở lên **không** suy ra tính độc lập toàn phần.

### 2.2 Kỳ vọng, Tính tuyến tính, Công thức Tổng đuôi và Phương sai

Từ [OI Wiki — 随机变量的数字特征](https://oi-wiki.org/math/probability/expectation/):

- Với biến ngẫu nhiên rời rạc $`X`$ nhận giá trị trên tập đếm được $`\mathcal{X}`$:

```math
E[X] = \sum_{x \in \mathcal{X}} x \cdot P(X = x)
```

- **Tính tuyến tính của kỳ vọng:** Với **mọi** biến ngẫu nhiên $`X_1, \dots, X_n`$ có kỳ vọng hữu hạn (dù độc lập hay phụ thuộc tùy ý) và các hằng số $`a_i, b \in \mathbb{R}`$:

```math
E\!\left[\sum_{i=1}^{n} a_i X_i + b\right] = \sum_{i=1}^{n} a_i E[X_i] + b
```

- **Phân rã bằng biến chỉ thị (Indicator Variable Decomposition):** Nếu $`X = \sum_{i=1}^{n} I_i`$ trong đó $`I_i \in \{0, 1\}`$ là biến chỉ thị của biến cố $`A_i`$, thì $`E[I_i] = P(A_i)`$ và $`E[X] = \sum_{i=1}^{n} P(A_i)`$.
- **Công thức tổng đuôi (Tail-Sum Formula cho biến ngẫu nhiên nguyên không âm):** Với $`X \in \mathbb{Z}_{\ge 0}`$:

```math
E[X] = \sum_{k=1}^{\infty} P(X \ge k) = \sum_{k=0}^{\infty} P(X > k)
```

  *Chứng minh:* Viết $`X = \sum_{k=1}^{\infty} \mathbb{I}[X \ge k]`$ và áp dụng tính tuyến tính của kỳ vọng (định lý hội tụ đơn điệu / định lý Tonelli cho các số hạng không âm). Đẳng thức này được dùng rất rộng rãi trong lập trình thi đấu (ví dụ Codeforces `1523E` và `QOJ #9523`) khi việc tính $`P(X \ge k)`$ bằng tổ hợp đơn giản hơn nhiều so với tính trực tiếp $`P(X = k)`$.

- **Công thức kỳ vọng toàn phần (Tính chất tháp):** Với một phân hoạch $`\{B_i\}`$ của $`\Omega`$:

```math
E[X] = \sum_{i} E[X \mid B_i] P(B_i)
```

- **Phương sai và các mô-men bậc cao:**

```math
\operatorname{Var}(X) = E[(X - E[X])^2] = E[X^2] - (E[X])^2
```

  Lưu ý rằng $`E[XY] = E[X] E[Y]`$ **chỉ** đúng khi $`X`$ và $`Y`$ không tương quan (ví dụ độc lập); nói chung $`E[X^2] \neq (E[X])^2`$.

### 2.3 Các Phân phối Rời rạc Phổ biến trong OI

Từ [OI Wiki — 随机变量](https://oi-wiki.org/math/probability/random-variable/):

| Phân phối | Tham số | PMF $`P(X = k)`$ | Kỳ vọng $`E[X]`$ | Phương sai $`\operatorname{Var}(X)`$ | Mẫu bài OI điển hình |
| --- | --- | --- | --- | --- | --- |
| Bernoulli | $`p \in [0, 1]`$ | $`p^k (1 - p)^{1-k}`$ với $`k \in \{0, 1\}`$ | $`p`$ | $`p(1 - p)`$ | Biến chỉ thị |
| Nhị thức (Binomial) | $`n \in \mathbb{Z}_{\ge 1}, p`$ | $`\binom{n}{k} p^k (1 - p)^{n-k}`$ | $`np`$ | $`np(1 - p)`$ | Phép thử độc lập / đếm tập con |
| Hình học (số phép thử tới lần thành công đầu) | $`p \in (0, 1]`$ | $`(1 - p)^{k-1} p`$ với $`k \ge 1`$ | $`\frac{1}{p}`$ | $`\frac{1 - p}{p^2}`$ | Bài toán thu thập phiếu, CF `1753C`, khử cạnh khuyên |
| Đều rời rạc (Uniform) | $`\{1, \dots, n\}`$ | $`\frac{1}{n}`$ | $`\frac{n + 1}{2}`$ | $`\frac{n^2 - 1}{12}`$ | Hoán vị ngẫu nhiên, lựa chọn đều |

### 2.4 Bất đẳng thức Xác suất (Chặn Tập trung)

Từ [OI Wiki — 概率不等式](https://oi-wiki.org/math/probability/inequality/):

- **Bất đẳng thức Markov:** Với $`X \ge 0`$ và $`a > 0`$:

```math
P(X \ge a) \le \frac{E[X]}{a}
```

- **Bất đẳng thức Chebyshev:** Với phương sai hữu hạn $`\sigma^2 = \operatorname{Var}(X)`$ và $`a > 0`$:

```math
P(\lvert X - E[X] \rvert \ge a) \le \frac{\operatorname{Var}(X)}{a^2}
```

- **Chặn Chernoff (Dạng nhân):** Với các biến độc lập $`X_i \in \{0, 1\}`$, $`X = \sum X_i`$, $`\mu = E[X]`$, và $`\delta \in (0, 1)`$:

```math
P(X \ge (1 + \delta)\mu) \le \exp\!\left(-\frac{\delta^2 \mu}{3}\right), \qquad P(X \le (1 - \delta)\mu) \le \exp\!\left(-\frac{\delta^2 \mu}{2}\right)
```

- **Bất đẳng thức Hoeffding:** Với các biến độc lập $`X_i \in [a_i, b_i]`$ và $`t > 0`$:

```math
P\!\left(\sum_{i=1}^{n} X_i - E\!\left[\sum_{i=1}^{n} X_i\right] \ge t\right) \le \exp\!\left(-\frac{2t^2}{\sum_{i=1}^{n} (b_i - a_i)^2}\right)
```

---

## 3. Các Khung Thuật toán Cốt lõi & Chứng minh (OI Wiki, Mei Shike 2009, Tang Keyin 2009)

### 3.1 DP Xác suất Xuôi so với DP Kỳ vọng Ngược

Từ [OI Wiki — 概率 DP](https://oi-wiki.org/dp/probability/) và **Tang Keyin (2009)**:

- **DP xuôi (Lan truyền xác suất):** Đặt $`p[s]`$ là xác suất đi tới trạng thái $`s`$ từ trạng thái ban đầu $`s_0`$ (với $`p[s_0] = 1`$). Phép chuyển trạng thái đẩy xác suất tiến về phía trước dọc theo DAG:

```math
p[v] = \sum_{u \to v} p[u] \cdot P(u \to v)
```

- **DP ngược (Kỳ vọng tới khi hấp thụ):** Đặt $`E[u]`$ là kỳ vọng chi phí/số bước còn lại để đạt tới tập trạng thái hấp thụ $`T`$ khi xuất phát từ $`u`$ (với $`E[t] = 0`$ cho $`t \in T`$). Theo công thức kỳ vọng toàn phần:

```math
E[u] = \sum_{u \to v} P(u \to v) \cdot \bigl(w(u, v) + E[v]\bigr)
```

- **Khử cạnh khuyên (Đẳng thức đại số then chốt):** Nếu trạng thái $`u`$ có cạnh khuyên tự quay lại chính nó với xác suất $`p_{\text{self}} < 1`$ và chi phí $`w(u, u)`$:

```math
E[u] = p_{\text{self}}\bigl(w(u, u) + E[u]\bigr) + \sum_{v \neq u} P(u \to v)\bigl(w(u, v) + E[v]\bigr)
```

  Giải tìm $`E[u]`$ ta được:

```math
E[u] = \frac{p_{\text{self}} \cdot w(u, u) + \sum_{v \neq u} P(u \to v)\bigl(w(u, v) + E[v]\bigr)}{1 - p_{\text{self}}}
```

  Đặc biệt, nếu mỗi bước có chi phí $`1`$, thì $`E[u] = \frac{1 + \sum_{v \neq u} P(u \to v) E[v]}{1 - p_{\text{self}}}`$.

- **Vì sao DP ngược vượt trội hơn DP xuôi cho kỳ vọng (Tang Keyin 2009):** DP kỳ vọng xuôi cố gắng duy trì $`f[u]`$ = kỳ vọng chi phí tích lũy *khi đi tới* $`u`$, điều này **không hợp lệ** trừ khi được gắn trọng số bởi $`p[u]`$ (tức duy trì $`S[u] = \sum_{\text{path } s_0 \leadsto u} P(\text{path}) \cdot \text{cost}(\text{path}) = p[u] \cdot E[\text{cost} \mid \text{visit } u]`$). Việc trộn lẫn kỳ vọng có điều kiện không trọng số trong phép chuyển xuôi gây ra các lỗi `WRONG_ANSWER` tinh vi mỗi khi một trạng thái có xác suất đến $`< 1`$. DP ngược tính $`E[u]`$ vô điều kiện khi xuất phát tại $`u`$, nên tổng xác suất đi ra luôn tự động bằng $`1`$.

### 3.2 Kỳ vọng Mô-men Bậc cao qua Tính tuyến tính (DP Chuỗi liên tiếp / Chi phí Đa thức)

Mẫu bài kinh điển trong Codeforces `235B` (*Let's Play Osu!*) và Luogu `P1654` (*OSU!*):

Giả sử mỗi vị trí $`i \in \{1, \dots, n\}`$ thành công độc lập với xác suất $`p_i`$. Đặt $`L_i`$ là độ dài chuỗi thành công liên tiếp kết thúc tại $`i`$ (nên $`L_0 = 0`$, và $`L_i = L_{i-1} + 1`$ với xác suất $`p_i`$, ngược lại bằng $`0`$).

- **Điểm bậc hai** $`L^2`$ (CF `235B`): Kéo dài một chuỗi độ dài $`L`$ lên $`L + 1`$ làm tăng thêm $`(L + 1)^2 - L^2 = 2L + 1`$. Theo tính tuyến tính của kỳ vọng:

```math
E[L_i] = p_i (E[L_{i-1}] + 1), \qquad \Delta_i = p_i (2 E[L_{i-1}] + 1)
```

  Tổng điểm kỳ vọng là $`\sum_{i=1}^{n} \Delta_i`$ trong thời gian $`O(n)`$ và bộ nhớ $`O(1)`$.

- **Điểm bậc ba** $`L^3`$ (Luogu `P1654`): Kéo dài $`L`$ lên $`L + 1`$ làm tăng thêm $`(L + 1)^3 - L^3 = 3L^2 + 3L + 1`$. Ta duy trì đồng thời $`E[L_i]`$ và $`E[L_i^2]`$ (tuyệt đối không xấp xỉ $`E[L^2]`$ bằng $`(E[L])^2`$!):

```math
E[L_i] = p_i(E[L_{i-1}] + 1)
```

```math
E[L_i^2] = p_i(E[L_{i-1}^2] + 2 E[L_{i-1}] + 1)
```

```math
E[\text{Score}_i] = E[\text{Score}_{i-1}] + p_i(3 E[L_{i-1}^2] + 3 E[L_{i-1}] + 1)
```

  Độ phức tạp thời gian: $`O(n)`$, bộ nhớ $`O(1)`$.

### 3.3 Đồ thị Trạng thái Có chu trình & Xích Markov Hấp thụ

Từ [OI Wiki — 概率 DP](https://oi-wiki.org/dp/probability/), **Tang Keyin (2009)**, và **Wang Xiuhan (2019)**:

Khi đồ thị chuyển trạng thái chứa chu trình có hướng (ví dụ: bước đi ngẫu nhiên trên đồ thị vô hướng hoặc xích Markov thuận nghịch):

1. **Khử Gauss tổng quát:** Lập hệ phương trình tuyến tính $`N \times N`$ dạng $`(I - Q)\mathbf{e} = \mathbf{c}`$, với $`Q`$ là ma trận chuyển giữa các trạng thái nhất thời và $`\mathbf{c}`$ là vector chi phí kỳ vọng một bước. Vì mọi trạng thái đều là trạng thái nhất thời (mọi trạng thái đều đi tới tập hấp thụ $`T`$ với xác suất dương), bán kính phổ thỏa $`\rho(Q) < 1`$, do đó $`I - Q`$ chắc chắn khả nghịch.
   - Độ phức tạp: thời gian $`O(N^3)`$, bộ nhớ $`O(N^2)`$.
   - Ví dụ: Luogu `P3232` (`[HNOI2013] 游走`) giải tìm kỳ vọng số lần thăm đỉnh $`f[u]`$ qua $`(I - P^\top)\mathbf{f} = \mathbf{e}_1`$ trong $`O(n^3)`$, sau đó tính kỳ vọng số lần đi qua cạnh $`g(u, v) = \frac{f[u]}{\deg(u)} + \frac{f[v]}{\deg(v)}`$ (loại trừ đỉnh $`n`$, vì nó hấp thụ ngay lập tức) rồi gán tham lam trọng số nhỏ hơn cho các cạnh có kỳ vọng lớn hơn.

2. **Lũy thừa ma trận cho Xích Markov cố định số bước:** Khi hỏi xác suất trạng thái sau $`K`$ bước ($`K \le 10^9`$) với $`S`$ trạng thái ($`S \le 100`$):

```math
\mathbf{p}^{(K)} = \mathbf{p}^{(0)} M^K
```

   - Độ phức tạp: $`O(S^3 \log K)`$. Ví dụ: Codeforces `1151F` (*Sonya and Informatics*).

3. **Khử tuyến tính theo cấu trúc cây** ($`O(N)`$ thay vì $`O(N^3)`$): Với bước đi ngẫu nhiên trên cây có gốc mà $`E[u]`$ chỉ phụ thuộc vào $`E[\text{fa}(u)]`$ và $`\{E[v] \mid v \in \text{ch}(u)\}`$, mọi đỉnh không phải gốc đều thỏa mãn một quan hệ tuyến tính theo đỉnh cha:

```math
E[u] = A_u \cdot E[\text{fa}(u)] + B_u
```

   Thay $`E[v] = A_v E[u] + B_v`$ cho mọi đỉnh con $`v \in \text{ch}(u)`$ vào phương trình chuyển trạng thái của $`u`$ thu được công thức đóng cho $`A_u, B_u`$ chỉ trong một lần DFS từ dưới lên ($`O(N)`$ tổng cộng), theo sau bởi một lượt duyệt từ trên xuống dùng $`E[\text{root}] = B_{\text{root}}`$. Dùng trong Luogu `P5643` (`[PKUWC2018] 随机游走`).

4. **Phương pháp biến chính (主元法 — Wang Xiuhan 2019):** Trên lưới hoặc đồ thị có độ rộng cây (treewidth) / tập đỉnh phá chu trình nhỏ $`K \ll N`$, biểu diễn toàn bộ $`N`$ biến trạng thái dưới dạng tổ hợp tuyến tính của $`K`$ biến chính được chọn, rồi chỉ chạy khử Gauss trên hệ biên $`K \times K`$ trong $`O(N K + K^3)`$.

---

## 4. Lý thuyết Olympiad Nâng cao & Đội tuyển Quốc gia Trung Quốc

### 4.1 Nguyên lý Bao hàm - Loại trừ Min-Max & Mở rộng Min-Max thứ $`k`$ (OI Wiki)

Từ [OI Wiki — 容斥原理](https://oi-wiki.org/math/combinatorics/incexcp/):

Với mọi tập hữu hạn khác rỗng các số thực (hoặc biến ngẫu nhiên) $`S`$:

```math
\max(S) = \sum_{\emptyset \neq T \subseteq S} (-1)^{\lvert T \rvert - 1} \min(T)
```

```math
\min(S) = \sum_{\emptyset \neq T \subseteq S} (-1)^{\lvert T \rvert - 1} \max(T)
```

**Chứng minh:** Sắp xếp $`S = \{x_1 \le x_2 \le \dots \le x_n\}`$. Một phần tử $`x_r`$ bằng $`\min(T)`$ khi và chỉ khi $`x_r \in T`$ và $`T \subseteq \{x_r, x_{r+1}, \dots, x_n\}`$. Tổng hệ số của $`x_r`$ ở vế phải là:

```math
\sum_{j=0}^{n - r} (-1)^j \binom{n - r}{j} = (1 - 1)^{n - r} = [r = n]
```

Do đó chỉ còn lại $`x_n = \max(S)`$ với hệ số $`1`$.

**Dạng kỳ vọng (theo tính tuyến tính của kỳ vọng):**

```math
E[\max(S)] = \sum_{\emptyset \neq T \subseteq S} (-1)^{\lvert T \rvert - 1} E[\min(T)]
```

#### Tổng quát hóa Phần tử Lớn thứ $`k`$ ($`\operatorname{kthmax}(S)`$)

```math
E[\operatorname{kthmax}(S)] = \sum_{T \subseteq S, \, \lvert T \rvert \ge k} (-1)^{\lvert T \rvert - k} \binom{\lvert T \rvert - 1}{k - 1} E[\min(T)]
```

*Phác thảo chứng minh:* Một phần tử có hạng $`r`$ (đánh số từ 1 tính từ lớn nhất, nên có $`r - 1`$ phần tử lớn hơn hẳn) đóng góp hệ số $`\sum_{i=0}^{r-1} (-1)^{i + 1 - k} \binom{i}{k - 1} \binom{r - 1}{i} = [r = k]`$.

**Cộng hưởng thuật toán:** Trong các bài toán thu thập phiếu / thời gian chạm trên bước đi ngẫu nhiên (Luogu `P3175` `[HAOI2015] 按位或`, Luogu `P5643` `[PKUWC2018] 随机游走`), tính trực tiếp $`E[\max(S)]`$ (thời gian cho đến khi chạm **mọi** phần tử trong $`S`$) rất khó, trong khi $`E[\min(T)]`$ (thời gian cho đến khi chạm **bất kỳ** phần tử nào trong $`T`$) chỉ là một phân phối hình học đơn giản $`1 / P(\text{hit } T)`$ hoặc một bước đi hấp thụ trên cây. Kết hợp với Biến đổi Möbius Nhanh (FMT / SOS DP) cho phép tính $`P(\text{miss } T)`$ cho toàn bộ $`2^n`$ tập con trong $`O(n 2^n)`$.

### 4.2 Hàm sinh Xác suất (PGF) (Yang Maolong 2018)

Từ **Yang Maolong (2018)**, 《浅谈生成函数在掷骰子问题上的应用》, và [OI Wiki — 生成函数简介](https://oi-wiki.org/math/gen-func/intro/):

Với một biến ngẫu nhiên rời rạc nguyên không âm $`X`$, định nghĩa **Hàm sinh Xác suất (PGF)** của nó:

```math
F(z) = E[z^X] = \sum_{i=0}^{\infty} P(X = i) z^i
```

**Các đẳng thức cốt lõi:**

```math
F(1) = \sum_{i=0}^{\infty} P(X = i) = 1
```

```math
F'(1) = \sum_{i=1}^{\infty} i \cdot P(X = i) = E[X]
```

```math
F^{(k)}(1) = E\!\left[X^{\underline{k}}\right] = E[X(X - 1)\cdots(X - k + 1)]
```

```math
\operatorname{Var}(X) = F''(1) + F'(1) - \bigl(F'(1)\bigr)^2
```

**Dẫn xuất kinh điển (`[CTSC2006] 歌唱王国` / Luogu `P4548`):**
Ta liên tục thêm các ký tự ngẫu nhiên đều từ bảng chữ cái kích thước $`m`$ cho đến khi xâu mục tiêu $`S`$ độ dài $`L`$ xuất hiện như một hậu tố. Đặt $`f_i = P(X = i)`$ (dừng đúng ở bước $`i`$) với PGF $`F(z)`$, và $`g_i = P(X > i)`$ (chưa dừng sau bước $`i`$) với hàm sinh $`G(z) = \sum_{i=0}^{\infty} g_i z^i`$.

1. **Quan hệ từng bước:** Ở mỗi bước, một xâu chưa hoàn thành sẽ hoặc kết thúc hoặc tiếp tục chưa hoàn thành:

```math
z G(z) + 1 = F(z) + G(z) \implies F'(1) = G(1)
```

   (Lấy đạo hàm $`F(z) = 1 - (1 - z)G(z)`$ cho $`F'(z) = G(z) - (1 - z)G'(z)`$, suy ra $`E[X] = F'(1) = G(1)`$.)

2. **Quan hệ cưỡng bức hậu tố:** Nối chính xác xâu $`S`$ (xác suất $`m^{-L}`$) vào sau bất kỳ xâu chưa hoàn thành nào chắc chắn làm quá trình kết thúc, có thể sớm hơn tại một độ dài biên (border) $`k`$ nào đó ($`1 \le k \le L`$) thỏa $`S[1 \dots k] = S[L - k + 1 \dots L]`$:

```math
G(z) \left(\frac{z}{m}\right)^L = \sum_{k=1}^{L} a_k F(z) \left(\frac{z}{m}\right)^{L - k}
```

   trong đó $`a_k = 1`$ nếu $`k`$ là một biên của $`S`$ (bao gồm $`k = L`$), và $`0`$ trong trường hợp ngược lại.

3. **Tính tại** $`z = 1`$: Vì $`F(1) = 1`$ và $`E[X] = G(1)`$:

```math
E[X] = G(1) = \sum_{k=1}^{L} a_k m^k
```

   Tìm toàn bộ các biên của $`S`$ bằng hàm tiền tố KMP cho lời giải dạng đóng trong $`O(L)`$!

### 4.3 Bước đi Ngẫu nhiên trên Đồ thị (Wang Xiuhan 2019)

Từ **Wang Xiuhan (2019)**, 《浅谈图模型上的随机游走问题》:

- **Thời gian chạm trên cây vô hướng:** Trên cây không trọng số $`T`$ gồm $`n`$ đỉnh, đặt $`f[u]`$ là kỳ vọng số bước để đi từ $`u`$ lên cha $`\text{fa}(u)`$, và $`g[u]`$ là kỳ vọng số bước để đi từ $`\text{fa}(u)`$ xuống $`u`$:

```math
f[u] = \deg(u) + \sum_{v \in \text{ch}(u)} f[v] = 2 \cdot \text{sz}(u) - 1
```

```math
g[u] = 2n - 2 - f[u] = 2(n - \text{sz}(u)) - 1
```

  (Vì $`\sum_{v \in \text{sub}(u)} \deg(v) = 2(\text{sz}(u) - 1) + 1 = 2 \cdot \text{sz}(u) - 1`$!)
  Do đó, kỳ vọng thời gian chạm từ đỉnh $`u`$ bất kỳ đến đỉnh $`v`$ bất kỳ trên cây không trọng số bằng tổng $`f`$ dọc theo đường đi lên $`u \to \text{LCA}(u, v)`$ cộng với tổng $`g`$ dọc theo đường đi xuống $`\text{LCA}(u, v) \to v`$, có thể trả lời trong $`O(\log n)`$ mỗi truy vấn sau $`O(n)`$ tiền xử lý!

- **Đồ thị vô hướng tổng quát & Thời gian khứ hồi:** Với đồ thị vô hướng liên thông $`G = (V, E)`$ có $`m = \lvert E \rvert`$, phân phối dừng là $`\pi(v) = \frac{\deg(v)}{2m}`$, kỳ vọng thời gian quay lại $`v`$ là $`\frac{2m}{\deg(v)}`$, và thời gian khứ hồi (commute time) giữa $`u`$ và $`v`$ thỏa mãn $`C(u, v) = H(u, v) + H(v, u) = 2m \cdot R_{\text{eff}}(u, v)`$, trong đó $`R_{\text{eff}}(u, v)`$ là điện trở tương đương khi mỗi cạnh là một điện trở $`1\ \Omega`$.

### 4.4 Martingale & Định lý Dừng Tùy chọn của Doob (Peng Bo 2021)

Từ **Peng Bo (2021)**, 《鞅与一类关于停时的概率与期望问题》:

- **Martingale thời gian rời rạc:** Một quá trình ngẫu nhiên $`\{M_t\}_{t \ge 0}`$ thích nghi với lọc thông tin $`\{\mathcal{F}_t\}`$ là một **martingale** nếu $`E[\lvert M_t \rvert] < \infty`$ và với mọi $`t \ge 0`$:

```math
E[M_{t+1} \mid \mathcal{F}_t] = M_t
```

- **Thời điểm dừng (Stopping Time):** Biến ngẫu nhiên $`\tau \in \mathbb{Z}_{\ge 0} \cup \{\infty\}`$ là một thời điểm dừng nếu biến cố $`\{\tau = t\}`$ chỉ phụ thuộc vào $`\mathcal{F}_t`$ (lịch sử tới thời điểm $`t`$, không nhìn trước tương lai).
- **Định lý Dừng Tùy chọn của Doob (Doob's Optional Stopping Theorem):** Nếu $`\{M_t\}`$ là một martingale, $`\tau`$ là thời điểm dừng với $`E[\tau] < \infty`$, và các bước nhảy bị chặn đều ($`\lvert M_{t+1} - M_t \rvert \le C`$ hầu chắc chắn với một hằng số $`C`$), thì:

```math
E[M_\tau] = E[M_0]
```

- **Phương pháp xây dựng hàm thế cho thời gian chạm:** Giả sử quá trình Markov $`\{X_t\}`$ dừng khi chạm trạng thái hấp thụ $`X_\tau \in T`$. Nếu ta xây dựng được hàm thế $`\Phi(X)`$ sao cho tại mọi trạng thái chưa dừng $`X_t \notin T`$:

```math
E[\Phi(X_{t+1}) - \Phi(X_t) \mid X_t] = -1
```

  thì $`M_t = \Phi(X_t) + t`$ là một martingale! Theo Định lý Dừng Tùy chọn của Doob:

```math
E[\Phi(X_\tau)] + E[\tau] = E[M_\tau] = E[M_0] = \Phi(X_0) \implies E[\tau] = \Phi(X_0) - E[\Phi(X_\tau)]
```

  **Ứng dụng kinh điển (Codeforces `1349D` — *Slime and Biscuits*):** Với $`n`$ người chơi giữ $`a_1, \dots, a_n`$ bánh quy ($`S = \sum a_i`$), định nghĩa hàm thế cộng tính $`\Phi(a_1, \dots, a_n) = \sum_{i=1}^{n} f(a_i)`$ và yêu cầu $`E[\Phi(X_{t+1}) - \Phi(X_t) \mid X_t] = -1`$. Tách biến theo từng người chơi đưa bài toán về một hệ thức truy hồi tuyến tính bậc hai 1 chiều cho $`f(0), \dots, f(S)`$ giải được trong $`O(S)`$!

---

## 5. Độ chính xác Số học, Số học Modulo & Các Bẫy Cài đặt (`C++23`)

Được tinh chỉnh cho lỗi không AC chủ đạo của `Raiden_Shougun` (`WRONG_ANSWER`: 52/126):

1. **Độ chính xác Số thực Dấu phẩy động & Triệt tiêu Thảm họa:**
   - Sử dụng `long double` (độ chính xác mở rộng 80-bit trên x86-64 GCC) khi yêu cầu sai số tuyệt đối/tương đối $`\le 10^{-9}`$, và in ra bằng `std::fixed << std::setprecision(12)`.
   - Trong khử Gauss trên số thực, **luôn dùng chọn phần tử trụ từng phần (partial pivoting)** (chọn hàng có $`\lvert A[r][c] \rvert`$ lớn nhất) để tránh chia cho phần tử trụ gần bằng 0.
   - Tránh trừ hai xác suất gần bằng nhau $`1 - (1 - p)^n`$ khi $`p`$ rất nhỏ; sử dụng `std::expm1` / `std::log1p` khi cần thiết.

2. **Xác suất Modulo Chính xác** ($`P \cdot Q^{-1} \bmod M`$):
   - Đa số bài Codeforces/Luogu/QOJ hiện đại yêu cầu kết quả theo modulo số nguyên tố $`M = 998244353`$ hoặc $`10^9 + 7`$.
   - Tính $`Q^{-1} \equiv Q^{M - 2} \pmod M`$ bằng lũy thừa nhị phân (Định lý nhỏ Fermat).
   - **Bẫy nghiêm trọng:** Tiền xử lý bảng nghịch đảo modulo $`\text{inv}[1 \dots N]`$ trong $`O(N)`$ theo công thức $`\text{inv}[i] = (M - \lfloor M / i \rfloor) \cdot \text{inv}[M \bmod i] \bmod M`$, và luôn kiểm tra chia cho 0 khi $`Q \equiv 0 \pmod M`$ (chẳng hạn trong khử cạnh khuyên $`1 - p_{\text{self}}`$ khi $`p_{\text{self}} = 1`$, báo hiệu trạng thái không thể thoát / kỳ vọng vô hạn).
   - Tuyệt đối không ép kiểu trực tiếp số nguyên có dấu âm sang `uint64_t` mà không chuẩn hóa `((x % M) + M) % M`.

3. **Giả định Độc lập Sai lầm:**
   - Không bao giờ viết $`E[X^2] = (E[X])^2`$, $`E[X / Y] = E[X] / E[Y]`$ hay $`E[XY] = E[X] E[Y]`$ trừ khi tính độc lập được chứng minh chặt chẽ.
   - Luôn kiểm tra xem phép chuyển trạng thái có **điều kiện theo sự sống sót/khả năng đi tới** hay **vô điều kiện**; ưu tiên DP kỳ vọng ngược hơn DP kỳ vọng xuôi.

4. **Tràn Không gian Trạng thái & Đếm thiếu/trùng Cạnh khuyên:**
   - Khi khử cạnh khuyên, hãy nhớ mẫu số là $`1 - p_{\text{self}}`$, và tử số phải bao gồm cả chi phí của chính cạnh khuyên đó (không chỉ các cạnh đi ra ngoài).

---

## 6. Danh mục Bài tập Tuyển chọn Đã xác minh (Codeforces, Luogu, QOJ)

Tất cả các mã bài Codeforces dưới đây đã được kiểm tra đối chiếu với `solved_problem_ids` trong `data/cf_profile.json` (**không trùng lặp**; đặc biệt `1540B` đã được chủ động loại trừ).

### 6.1 Nền tảng / Khởi động (Dưới Khoảng Mục tiêu 1800–2000)

| Nền tảng & Bài tập | Độ khó / Rating | Nhãn chuẩn & Kỹ thuật con | Ràng buộc chính & Gợi ý khởi đầu |
| --- | --- | --- | --- |
| [Codeforces 839C — Journey](https://codeforces.com/problemset/problem/839/C) | CF 1500 | `dfs and similar`, `dp`, `graphs`, `probabilities`, `trees` | $`n \le 10^5`$. DFS kỳ vọng trên cây: lấy trung bình kỳ vọng độ dài đường đi của các cây con (chú ý bậc của đỉnh gốc khác với bậc $`\deg(u) - 1`$ của đỉnh không phải gốc). |
| [Codeforces 518D — Ilya and Escalator](https://codeforces.com/problemset/problem/518/D) | CF 1600 | `combinatorics`, `dp`, `math`, `probabilities` | $`n, t \le 2000`$. DP xác suất xuôi $`dp[i][j]`$ với biên hấp thụ tại $`j = n`$. |
| [Codeforces 1753C — Wish I Knew How to Sort](https://codeforces.com/problemset/problem/1753/C) | CF 1700 | `dp`, `math`, `probabilities` | $`n \le 2 \cdot 10^5`$, mod $`998244353`$. Tổng phân phối hình học thuần túy theo số lượng số `0` nằm sai vị trí $`k`$: mỗi lần giảm $`k`$ xảy ra với xác suất $`\frac{k^2}{\binom{n}{2}}`$. |

### 6.2 Trọng tâm Mục tiêu (Khoảng Luyện tập Đề xuất 1800–2000 & Luogu/QOJ Tương đương)

| Nền tảng & Bài tập | Độ khó / Rating | Nhãn chuẩn & Kỹ thuật con | Ràng buộc chính & Gợi ý khởi đầu |
| --- | --- | --- | --- |
| [Codeforces 148D — Bag of mice](https://codeforces.com/problemset/problem/148/D) | CF 1800–1900 | `dp`, `games`, `math`, `probabilities` | $`w, b \le 1000`$. DP xác suất ngược / đệ quy có nhớ trên trạng thái $`(w, b)`$ theo dõi xác suất thắng của công chúa qua các chu kỳ lượt và chuột chạy thoát ngẫu nhiên của rồng. |
| [Codeforces 1523E — Crypto Lights](https://codeforces.com/problemset/problem/1523/E) | CF 2000 | `combinatorics`, `dp`, `math`, `probabilities` | $`n \le 10^5`$, mod $`10^9 + 7`$. Công thức tổng đuôi $`E[X] = 1 + \sum_{i \ge 1} P(X > i)`$, đếm các tập con $`i`$ bóng đèn hợp lệ bằng bài toán chia kẹo Euler với khoảng cách $`\ge k`$. |
| [Codeforces 235B — Let's Play Osu!](https://codeforces.com/problemset/problem/235/B) | CF 2000 (Div. 1) | `dp`, `math`, `probabilities` | $`n \le 10^5`$. Tính tuyến tính của kỳ vọng cho điểm chuỗi bậc hai qua $`(L + 1)^2 - L^2 = 2L + 1`$. |
| [Luogu P1654 — OSU!](https://www.luogu.com.cn/problem/P1654) | Luogu 省选/NOI− (~CF 2000) | `期望 DP`, `线性性` | $`n \le 10^5`$. Mở rộng bậc ba của CF 235B: duy trì đồng thời $`E[L]`$ và $`E[L^2]`$ để cộng dồn $`E[3L^2 + 3L + 1]`$. |
| [Luogu P4550 — 收集邮票](https://www.luogu.com.cn/problem/P4550) | Luogu 省选/NOI− (~CF 2000) | `期望 DP`, `倒推` | $`n \le 10^4`$. DP kỳ vọng ngược ghép đôi: duy trì cả kỳ vọng số lượt mua còn lại $`f[i]`$ lẫn kỳ vọng chi phí bậc hai còn lại $`g[i]`$. |

### 6.3 Thử thách / Cấp độ Olympiad (Trên Khoảng Mục tiêu: CF 2100+, Luogu NOI/省选, QOJ CTT/ICPC)

| Nền tảng & Bài tập | Độ khó / Rating | Nhãn chuẩn & Kỹ thuật con | Ràng buộc chính & Gợi ý khởi đầu |
| --- | --- | --- | --- |
| [Codeforces 1265E — Beautiful Mirrors](https://codeforces.com/problemset/problem/1265/E) | CF 2100 | `data structures`, `dp`, `math`, `probabilities` | $`n \le 2 \cdot 10^5`$, mod $`998244353`$. Hệ thức truy hồi tuyến tính cho xích Markov khởi động lại khi thất bại: $`E[i] = \frac{E[i-1] + 1}{p_i}`$. |
| [Codeforces 1151F — Sonya and Informatics](https://codeforces.com/problemset/problem/1151/F) | CF 2100 | `combinatorics`, `dp`, `matrices`, `probabilities` | $`n \le 100, k \le 10^9`$, mod $`10^9 + 7`$. Lũy thừa ma trận xích Markov trong $`O(n^3 \log k)`$ theo dõi số lượng chữ số `0` nằm trong tiền tố. |
| [Codeforces 280C — Game on Tree](https://codeforces.com/problemset/problem/280/C) | CF 2200 | `implementation`, `math`, `probabilities`, `trees` | $`n \le 10^5`$. Tính tuyến tính của kỳ vọng thuần túy: đỉnh $`v`$ được chọn trực tiếp khi và chỉ khi nó đứng trước mọi tổ tiên của nó trong một hoán vị ngẫu nhiên, cho ra $`\sum_{v} \frac{1}{\text{depth}(v)}`$. |
| [Luogu P3232 — \[HNOI2013\] 游走](https://www.luogu.com.cn/problem/P3232) | Luogu 省选/NOI− (~CF 2300) | `随机游走`, `高斯消元`, `贪心` | $`n \le 500`$. Giải xích Markov hấp thụ tìm kỳ vọng số lần thăm đỉnh bằng khử Gauss $`O(n^3)`$, rồi suy ra kỳ vọng qua cạnh và sắp xếp tham lam. |
| [Luogu P3175 — \[HAOI2015\] 按位或](https://www.luogu.com.cn/problem/P3175) | Luogu 省选/NOI− (~CF 2400) | `Min-Max 容斥`, `FMT/FWT` | $`n \le 20`$. Áp dụng bao hàm - loại trừ Min-Max $`E[\max(S)] = \sum (-1)^{\lvert T \rvert - 1} E[\min(T)]`$ kết hợp SOS DP $`O(n 2^n)`$ cho $`P(\text{subset of } \overline{T})`$. |
| [Codeforces 1349D — Slime and Biscuits](https://codeforces.com/problemset/problem/1349/D) | CF 2600 | `math`, `probabilities`, `martingale` | $`n \le 10^5, \sum a_i \le 3 \cdot 10^5`$, mod $`998244353`$. Bài chuẩn của Peng Bo (2021): xây dựng hàm thế martingale cộng tính $`\Phi(a) = \sum f(a_i)`$ với độ trôi đơn vị $`-1`$ và áp dụng Định lý Dừng Tùy chọn trong $`O(\sum a_i)`$. |
| [Luogu P4548 — \[CTSC2006\] 歌唱王国](https://www.luogu.com.cn/problem/P4548) | Luogu NOI/NOI+/CTS (~CF 2600) | `概率生成函数 (PGF)`, `KMP`, `鞅` | $`L \le 10^5`$. Bài chuẩn kinh điển của Yang Maolong (2018) & Peng Bo (2021): $`E[X] = \sum_{k \in \text{Borders}(S)} m^k`$ qua PGF hoặc martingale đặt cược. |
| [Luogu P5643 — \[PKUWC2018\] 随机游走](https://www.luogu.com.cn/problem/P5643) | Luogu NOI/NOI+/CTS (~CF 2700) | `Min-Max 容斥`, `树上期望 DP`, `FMT` | $`n \le 18, Q \le 5000`$, mod $`998244353`$. Kết hợp bao hàm - loại trừ Min-Max, khử tuyến tính trên cây $`O(n)`$ $`E[u] = A_u E[\text{fa}(u)] + B_u`$ và SOS DP để trả lời truy vấn tập con trong $`O(1)`$. |
| [QOJ #2034 — Coin Flipping (ZJOI 2013)](https://qoj.ac/problem/2034) | QOJ Provincial Selection (~CF 2500) | `PGF`, `KMP`, `Expectation` | Bài toán kinh điển về kỳ vọng chạm xâu khi tung đồng xu ngẫu nhiên dùng lý thuyết biên / PGF. |
| [QOJ #3274 — 随机游走 (CTT 2021)](https://qoj.ac/problem/3274) | QOJ CTT / National Team (~CF 3000+) | `随机游走`, `期望`, `DP` | Đường đi có hướng $`1 \to 2 \to \dots \to n`$ cộng thêm $`m`$ cạnh có hướng nhằm cực đại hóa kỳ vọng thời gian chạm từ $`1`$ đến $`n`$. |
