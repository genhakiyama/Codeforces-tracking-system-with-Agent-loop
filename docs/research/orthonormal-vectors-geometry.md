# Ghi Chú Nghiên Cứu Nguồn Gốc: Vector Trực Chuẩn & Ý Nghĩa Hình Học (Kèm Bản Thiết Kế Trực Quan Hóa)

> **Chủ đề:** Vector trực chuẩn, ý nghĩa hình học, phép chiếu trực giao, quá trình trực giao hóa Gram–Schmidt, phép biến đổi trực giao và đặc tả sơ đồ trực quan.
> **Ngữ cảnh hồ sơ mục tiêu:** Tài khoản Codeforces `Raiden_Shougun` (Rating 1764, Expert; Khoảng luyện tập khuyến nghị: 1800–2000; Ngôn ngữ ưu tiên: `C++23`).
> **Thứ tự ưu tiên nguồn:** OI Wiki -> Luận văn Đội tuyển Quốc gia Trung Quốc (国家集训队论文) -> Codeforces / Luogu / QOJ -> Đối chiếu chéo với CP-Algorithms.

---

## 1. Định Nghĩa Chuẩn Tắc & Lý Thuyết Hình Học (Nguồn Chính Từ OI Wiki)

### 1.1 Tích Vô Hướng, Chuẩn, Góc và Tính Trực Giao

Theo các trang [Vector (`geometry/vector`)](https://oi-wiki.org/geometry/vector/) và [2D Geometry (`geometry/2d`)](https://oi-wiki.org/geometry/2d/) của OI Wiki, với các vector $`\mathbf{a}, \mathbf{b} \in \mathbb{R}^n`$, tích vô hướng Euclid chuẩn (dot product) có hai định nghĩa tương đương:

```math
\mathbf{a} \cdot \mathbf{b} = \langle \mathbf{a}, \mathbf{b} \rangle = \sum_{i=1}^{n} a_i b_i = \lVert \mathbf{a} \rVert \lVert \mathbf{b} \rVert \cos\theta
```

trong đó chuẩn Euclid (độ dài) là $`\lVert \mathbf{a} \rVert = \sqrt{\mathbf{a} \cdot \mathbf{a}}`$ và $`\theta \in [0, \pi]`$ là góc giữa $`\mathbf{a}`$ và $`\mathbf{b}`$.

- **Vector đơn vị (vector chuẩn hóa):** $`\hat{\mathbf{u}} = \frac{\mathbf{u}}{\lVert \mathbf{u} \rVert}`$ thỏa mãn $`\lVert \hat{\mathbf{u}} \rVert = 1`$ (nằm trên đường tròn đơn vị $`S^1`$ trong $`\mathbb{R}^2`$ hoặc mặt cầu đơn vị $`S^2`$ trong $`\mathbb{R}^3`$).
- **Tính trực giao:** Hai vector $`\mathbf{a}, \mathbf{b}`$ trực giao ($`\mathbf{a} \perp \mathbf{b}`$) khi và chỉ khi $`\mathbf{a} \cdot \mathbf{b} = 0`$. Đối với các vector khác không, điều này có ý nghĩa hình học là $`\theta = \frac{\pi}{2}`$ ($`90^\circ`$).
- **Hệ vector trực chuẩn (标准正交向量组):** Một tập hợp các vector $`\{\mathbf{q}_1, \mathbf{q}_2, \dots, \mathbf{q}_k\} \subset \mathbb{R}^n`$ là **trực chuẩn** khi và chỉ khi:

```math
\mathbf{q}_i \cdot \mathbf{q}_j = \delta_{ij} = \begin{cases} 1, & i = j, \\ 0, & i \neq j. \end{cases}
```

trong đó $`\delta_{ij}`$ là ký hiệu Kronecker delta. Mọi vector đều có độ dài đơn vị bằng $`1`$ và đôi một vuông góc với mọi vector khác trong tập hợp.

- **Cơ sở trực chuẩn (标准正交基):** Khi $`k = n`$, một hệ trực chuẩn sinh ra toàn bộ $`\mathbb{R}^n`$ và tạo thành một cơ sở trực chuẩn. Bởi vì mọi hệ trực giao gồm các vector khác không đều tự động độc lập tuyến tính (lấy tích vô hướng của $`\sum c_i \mathbf{q}_i = \mathbf{0}`$ với $`\mathbf{q}_j`$ thu được $`c_j \lVert \mathbf{q}_j \rVert^2 = 0 \implies c_j = 0`$), một hệ trực chuẩn gồm $`n`$ vector trong $`\mathbb{R}^n`$ luôn là một cơ sở (OI Wiki, [Linear Space](https://oi-wiki.org/math/linear-algebra/linear-space/) và [Basis](https://oi-wiki.org/math/linear-algebra/basis/)).

### 1.2 Các Ý Nghĩa Hình Học Cốt Lõi Của Vector Trực Chuẩn

1. **Hệ tọa độ cứng (Đo lường tọa độ không biến dạng):**
   Trong một cơ sở trực chuẩn $`\{\mathbf{q}_1, \dots, \mathbf{q}_n\}`$, bất kỳ vector $`\mathbf{v} \in \mathbb{R}^n`$ nào đều phân tích trực tiếp qua các tích vô hướng mà không cần giải hệ phương trình tuyến tính:

```math
\mathbf{v} = \sum_{i=1}^{n} (\mathbf{v} \cdot \mathbf{q}_i)\,\mathbf{q}_i
```

   Về mặt hình học, $`c_i = \mathbf{v} \cdot \mathbf{q}_i`$ là độ dài có dấu của hình chiếu vuông góc của $`\mathbf{v}`$ dọc theo trục $`\mathbf{q}_i`$.

2. **Định lý Pythagoras tổng quát & Đẳng thức Parseval:**
   Vì các số hạng chéo $`\mathbf{q}_i \cdot \mathbf{q}_j = 0`$ triệt tiêu với mọi $`i \neq j`$:

```math
\lVert \mathbf{v} \rVert^2 = \sum_{i=1}^{n} (\mathbf{v} \cdot \mathbf{q}_i)^2
```

   Trong không gian 2D, đây chính xác là định lý cạnh huyền tam giác vuông; trong không gian $`n`$ chiều, điều này có nghĩa là các thành phần trực giao đóng góp độc lập vào bình phương khoảng cách.

3. **Phép chiếu trực giao & Xấp xỉ tốt nhất lên không gian con:**
   Xét $`W = \mathrm{span}(\mathbf{q}_1, \dots, \mathbf{q}_k)`$ với $`\{\mathbf{q}_1, \dots, \mathbf{q}_k\}`$ là hệ trực chuẩn. Hình chiếu trực giao của $`\mathbf{v}`$ lên $`W`$ là:

```math
\mathrm{proj}_W(\mathbf{v}) = \sum_{i=1}^{k} (\mathbf{v} \cdot \mathbf{q}_i)\,\mathbf{q}_i = Q Q^T \mathbf{v}
```

   trong đó $`Q = [\mathbf{q}_1 \;\dots\; \mathbf{q}_k] \in \mathbb{R}^{n \times k}`$. Vector phần dư $`\mathbf{v}_\perp = \mathbf{v} - \mathrm{proj}_W(\mathbf{v})`$ trực giao với mọi vector thuộc $`W`$, khiến $`\mathrm{proj}_W(\mathbf{v})`$ trở thành điểm gần nhất duy nhất trong $`W`$ đến $`\mathbf{v}`$ (tối tiểu hóa $`\lVert \mathbf{v} - \mathbf{w} \rVert_2`$ trên mọi $`\mathbf{w} \in W`$). Trong các bài viết [2D Geometry](https://oi-wiki.org/geometry/2d/) (`GetLineProjection`) và [3D Geometry](https://oi-wiki.org/geometry/3d/) của OI Wiki, việc chiếu một điểm lên đường thẳng hoặc mặt phẳng chính là trường hợp đặc biệt trực tiếp ứng với $`k=1`$ và $`k=2`$ của định lý này.

4. **Phép biến đổi cứng (Phép đẳng cự: Phép quay & Phép phản xạ):**
   Một ma trận vuông $`Q = [\mathbf{q}_1 \;\dots\; \mathbf{q}_n] \in \mathbb{R}^{n \times n}`$ có các cột trực chuẩn sẽ thỏa mãn $`Q^T Q = Q Q^T = I_n`$ (gọi là **ma trận trực giao**, $`Q^{-1} = Q^T`$). Với mọi $`\mathbf{x}, \mathbf{y} \in \mathbb{R}^n`$:

```math
(Q\mathbf{x}) \cdot (Q\mathbf{y}) = \mathbf{x}^T Q^T Q \mathbf{y} = \mathbf{x} \cdot \mathbf{y}, \qquad \lVert Q\mathbf{x} \rVert = \lVert \mathbf{x} \rVert
```

   Về mặt hình học, $`Q`$ bảo toàn mọi độ dài, góc và thể tích ($`\lvert \det Q \rvert = 1`$):
   - Nếu $`\det Q = +1`$, $`Q \in SO(n)`$ là một **phép quay thuần túy** (bảo toàn hướng). Trong 2D, $`R(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}`$ có hai cột trực chuẩn là $`(\cos\theta, \sin\theta)^T`$ và $`(-\sin\theta, \cos\theta)^T`$ (OI Wiki, [Vector Rotation](https://oi-wiki.org/geometry/vector/)).
   - Nếu $`\det Q = -1`$, $`Q`$ là một **phép quay đảo hướng / phép phản xạ** (đảo ngược hướng).

### 1.3 Quá Trình Trực Giao Hóa Gram–Schmidt (Xây Dựng Cơ Sở Trực Chuẩn)

OI Wiki ([Basis](https://oi-wiki.org/math/linear-algebra/basis/)) nêu rõ rằng bất kỳ cơ sở $`\{\mathbf{a}_1, \dots, \mathbf{a}_k\}`$ nào của một không gian tích vô hướng thực hữu hạn chiều đều có thể biến đổi thành cơ sở trực giao/trực chuẩn thông qua quá trình trực giao hóa Gram–Schmidt:

```math
\mathbf{v}_1 = \mathbf{a}_1, \quad \mathbf{q}_1 = \frac{\mathbf{v}_1}{\lVert \mathbf{v}_1 \rVert}
```

```math
\mathbf{v}_i = \mathbf{a}_i - \sum_{j=1}^{i-1} (\mathbf{a}_i \cdot \mathbf{q}_j)\,\mathbf{q}_j, \quad \mathbf{q}_i = \frac{\mathbf{v}_i}{\lVert \mathbf{v}_i \rVert} \quad (i = 2, \dots, k)
```

- **Ý nghĩa hình học:** Tại bước $`i`$, ta hạ đường vuông góc từ $`\mathbf{a}_i`$ xuống không gian con $`W_{i-1} = \mathrm{span}(\mathbf{q}_1, \dots, \mathbf{q}_{i-1})`$ bằng cách trừ đi toàn bộ các thành phần hình chiếu hiện có, chỉ giữ lại vector độ cao thuần túy vuông góc $`\mathbf{v}_i`$, sau đó chuẩn hóa $`\mathbf{v}_i`$ về độ dài đơn vị.
- **Lưu ý về độ ổn định số (Gram–Schmidt cải tiến / MGS):** Trong số học dấu phẩy động, Gram–Schmidt cổ điển (CGS) có thể mất tính trực giao do hiện tượng triệt tiêu thảm khốc khi các vector đầu vào gần cộng tuyến. Gram–Schmidt cải tiến (MGS) cập nhật tuần tự $`\mathbf{v}_i \leftarrow \mathbf{v}_i - (\mathbf{v}_i \cdot \mathbf{q}_j)\,\mathbf{q}_j`$ với từng $`j = 1, \dots, i-1`$, đạt độ ổn định số tốt hơn hẳn với cùng độ phức tạp thời gian $`O(n k^2)`$.
- **Xây dựng hệ quy chiếu cục bộ 3D nhanh bằng tích có hướng:** Trong $`\mathbb{R}^3`$, cho trước vector pháp tuyến đơn vị $`\hat{\mathbf{n}}`$, chọn một trục phụ trợ $`\mathbf{h}`$ bất kỳ không song song với $`\hat{\mathbf{n}}`$ (ví dụ $`(1,0,0)`$ nếu $`\lvert n_x \rvert < 0.9`$, ngược lại chọn $`(0,1,0)`$), đặt $`\hat{\mathbf{u}} = \frac{\mathbf{h} \times \hat{\mathbf{n}}}{\lVert \mathbf{h} \times \hat{\mathbf{n}} \rVert}`$ và $`\hat{\mathbf{v}} = \hat{\mathbf{n}} \times \hat{\mathbf{u}}`$. Khi đó $`(\hat{\mathbf{u}}, \hat{\mathbf{v}}, \hat{\mathbf{n}})`$ tạo thành một cơ sở trực chuẩn thuận chỉ trong $`O(1)`$ phép toán (OI Wiki, [3D Geometry](https://oi-wiki.org/geometry/3d/)).

---

## 2. Nhận Định Từ Luận Văn Đội Tuyển Quốc Gia Trung Quốc (国家集训队论文)

| Tác giả | Năm | Tên luận văn | Liên hệ cốt lõi với Vector Trực Chuẩn & Hình Học |
| --- | --- | --- | --- |
| 高亦陶 (Gao Yitao) | 2008 | 《从立体几何问题看降低编程复杂度》 | Minh họa cách thay thế việc xét trường hợp lượng giác phức tạp trong bài toán 3D bằng tích vô hướng/tích có hướng, vector pháp tuyến đơn vị và hệ tọa độ trực chuẩn cục bộ $`(\hat{\mathbf{u}}, \hat{\mathbf{v}}, \hat{\mathbf{n}})`$ để chiếu phẳng mặt phẳng 3D về tọa độ 2D gọn gàng. |
| 常瑞年 (Chang Ruinian) | 2022 | 《线性代数在OI中的应用》 | Tổng hợp không gian tuyến tính, tích vô hướng, định thức, trị riêng và phép đổi cơ sở ma trận thành hệ thống công cụ đại số thống nhất cho lập trình thi đấu. |
| 王展鹏 (Wang Zhanpeng) | 2020 | 《信息学竞赛中行列式的相关问题》 | Kết nối định thức với thể tích có dấu của hình hộp $`n`$ chiều và tính định hướng; giải thích tại sao $`\lvert \det Q \rvert = 1`$ đối với ma trận có các cột trực chuẩn (bảo toàn thể tích siêu lập phương đơn vị). |
| 杨乾澜 (Yang Qianlan) | 2018 | 《浅谈拟阵的一些拓展及其应用》 | Phân tích matroid tuyến tính và cơ sở vector trong $`\mathbb{R}^m`$, chứng minh tính đúng đắn của thuật toán tham lam xây dựng cơ sở chi phí nhỏ nhất (áp dụng cho bài toán cơ sở vector thực như Luogu P3265). |
| 李益明 (Li Yiming) | 2001 | 《计算几何的相关问题》 | Công trình nền tảng thời kỳ đầu của NOI về việc biểu diễn các đối tượng hình học sơ cấp (đường thẳng, phép chiếu, định hướng) thông qua đại số vector thay vì phương trình hệ số góc - tung độ gốc. |

**Đúc kết trọng tâm từ 高亦陶 (2008):** Bất cứ khi nào một bài toán hình học 3D yêu cầu xử lý các đối tượng nằm trên hoặc được chiếu lên một mặt phẳng bất kỳ $`ax + by + cz + d = 0`$, việc xây dựng một cơ sở trực chuẩn $`(\hat{\mathbf{u}}, \hat{\mathbf{v}})`$ sinh ra mặt phẳng cùng vector pháp tuyến đơn vị $`\hat{\mathbf{n}}`$ sẽ biến đổi mọi điểm 3D $`P`$ thành tọa độ cục bộ $`((P - P_0) \cdot \hat{\mathbf{u}},\; (P - P_0) \cdot \hat{\mathbf{v}},\; (P - P_0) \cdot \hat{\mathbf{n}})`$. Do phép ánh xạ này là một phép đẳng cự, mọi khoảng cách 2D, diện tích và góc trong mặt phẳng được bảo toàn nguyên vẹn, đưa hình học 3D về hình học 2D chuẩn mà không hề có sai lệch lượng giác.

---

## 3. Kho Bài Tập Đã Kiểm Chứng (Codeforces, Luogu, QOJ)

Toàn bộ mã bài Codeforces dưới đây đã được đối chiếu với `solved_problem_ids` trong `data/cf_profile.json` và **không trùng lặp bất kỳ bài nào** với lịch sử đã giải của `Raiden_Shougun`.

| Phân tầng | Nền tảng & Bài tập | Rating / Độ khó | Kỹ thuật con về Trực Chuẩn / Hình Học | Đường dẫn đã kiểm chứng |
| --- | --- | --- | --- | --- |
| Nền tảng | Codeforces 851B — Arpa and an exam about geometry | 1400 (`geometry`, `math`) | Phép quay 2D cứng (phép đẳng cự bảo toàn chuẩn Euclid và tính không thẳng hàng) | https://codeforces.com/problemset/problem/851/B |
| Nền tảng | Codeforces 993A — Two Squares | 1600 (`geometry`, `implementation`) | Hệ trục trực chuẩn xoay $`45^\circ`$ ($`u = (x+y)/\sqrt{2}`$, $`v = (x-y)/\sqrt{2}`$) & phép chiếu theo Định lý Trục Phân Tách | https://codeforces.com/problemset/problem/993/A |
| Trọng tâm | Codeforces 613A — Peter and Snow Blower | 1900 (`binary search`, `geometry`, `ternary search`) | Phép chiếu trực giao của một điểm lên các đoạn thẳng cạnh đa giác để tìm bán kính nhỏ nhất/lớn nhất | https://codeforces.com/problemset/problem/613/A |
| Trọng tâm | Codeforces 280A — Rectangle Puzzle | 2000 (`geometry`) | Ma trận quay trực giao 2D $`R(\theta) \in SO(2)`$ và giao hai đa giác lồi | https://codeforces.com/problemset/problem/280/A |
| Nâng cao | Codeforces 1059D — Nature Reserve | 2100 (`binary search`, `geometry`) | Phép chiếu trực giao lên trục $`x`$ + phân tích Pythagoras cho đường tròn tiếp xúc | https://codeforces.com/problemset/problem/1059/D |
| Nâng cao | Codeforces 598C — Nearest vectors | 2300 (`geometry`, `sortings`) | Chuẩn hóa lên đường tròn đơn vị, so sánh góc bằng tích vô hướng/tích có hướng, độ chính xác `long double` | https://codeforces.com/problemset/problem/598/C |
| Nâng cao | Luogu P3187 — [HNOI2007] 最小矩形覆盖 | 省选/NOI− | Thước kẹp xoay (rotating calipers) dùng cơ sở trực chuẩn bám cạnh $`(\hat{\mathbf{u}}, \hat{\mathbf{u}}^\perp)`$ để chiếu các đỉnh bao lồi | https://www.luogu.com.cn/problem/P3187 |
| Nâng cao | Luogu P3265 — [JLOI2015] 装备购买 | 省选/NOI− | Cơ sở tuyến tính không gian vector thực trong $`\mathbb{R}^m`$ (khử Gauss / kiểm tra độc lập Gram–Schmidt) + tham lam matroid | https://www.luogu.com.cn/problem/P3265 |
| Nâng cao | QOJ 11602 — Flat Earth | Petrozavodsk Winter 2018 (ICPC Regional / Camp) | Phép chiếu trực giao 3D của mặt cầu lên mặt phẳng $`ax + by + cz + d = 0`$ bằng pháp tuyến đơn vị $`\hat{\mathbf{n}}`$ | https://qoj.ac/problem/11602 |
| Nâng cao | Luogu P4724 — 【模板】三维凸包 | NOI/NOI+/CTS | Pháp tuyến đơn vị mặt 3D qua tích có hướng và phép chiếu trực giao có dấu để kiểm tra mặt nhìn thấy | https://www.luogu.com.cn/problem/P4724 |

---

## 4. Đối Chiếu Chéo Với Nguồn Quốc Tế

- **CP-Algorithms — Basic Geometry** (`https://cp-algorithms.com/geometry/basic-geometry.html`): Xác nhận độc lập hai định nghĩa đại số/hình học của tích vô hướng, chuẩn $`\lVert \mathbf{a} \rVert = \sqrt{\mathbf{a} \cdot \mathbf{a}}`$, hình chiếu vô hướng có dấu $`\frac{\mathbf{a} \cdot \mathbf{b}}{\lVert \mathbf{b} \rVert}`$, tiêu chuẩn trực giao $`\mathbf{a} \cdot \mathbf{b} = 0`$, và cách phân loại góc nhọn/góc tù dựa trên dấu.

---

## 5. Bản Thiết Kế Trực Quan Hóa & Hình Minh Họa (Trực Giác Hình Học)

Vì người dùng yêu cầu rõ ràng **hình ảnh trực quan để hiểu ý nghĩa hình học của vector trực chuẩn**, báo cáo cuối cùng cần tích hợp các sơ đồ rõ nét (được tạo dưới dạng tệp SVG/PNG sạch lưu trong `docs/images/orthonormal-vectors-geometry/` và nhúng qua đường dẫn tương đối trong kho lưu trữ, kèm mô tả văn bản/cấu trúc mạch lạc) bao quát bốn khái niệm hình học cốt lõi sau:

### Hình 1: Cơ Sở Trực Chuẩn So Với Cơ Sở Không Trực Chuẩn Trên Đường Tròn Đơn Vị ($`\mathbb{R}^2`$)

- **Mục tiêu:** Đối chiếu trực quan giữa (A) cơ sở trực chuẩn chính tắc $`\mathbf{e}_1 = (1, 0), \mathbf{e}_2 = (0, 1)`$, (B) cơ sở trực chuẩn xoay $`\mathbf{u}_1 = (\cos 30^\circ, \sin 30^\circ), \mathbf{u}_2 = (-\sin 30^\circ, \cos 30^\circ)`$ cùng chạm đường tròn đơn vị $`x^2 + y^2 = 1`$ với ký hiệu góc vuông $`90^\circ`$, và (C) một cơ sở xiên/không đơn vị $`\mathbf{a}_1 = (1.4, 0.2), \mathbf{a}_2 = (0.7, 1.1)`$ tạo ra các ô lưới hình bình hành bị méo thay vì hình vuông đơn vị.
- **Thông điệp trực quan cốt lõi:** Các vector trực chuẩn lát kín không gian bằng những hình vuông đơn vị cứng (diện tích $`1`$, góc $`90^\circ`$).

### Hình 2: Phân Tích Trực Giao & Hình Học Của Phép Chiếu

- **Mục tiêu:** Vẽ một vector tùy ý $`\mathbf{v} = (2.2, 1.6)`$ và hệ tọa độ trực chuẩn xoay $`(\mathbf{u}_1, \mathbf{u}_2)`$. Hạ các đường đứt nét vuông góc từ ngọn của $`\mathbf{v}`$ xuống các đường thẳng sinh bởi $`\mathbf{u}_1`$ và $`\mathbf{u}_2`$.
- **Chú thích:**
  - Hình chiếu dọc theo $`\mathbf{u}_1`$: $`(\mathbf{v} \cdot \mathbf{u}_1)\mathbf{u}_1`$
  - Hình chiếu dọc theo $`\mathbf{u}_2`$: $`(\mathbf{v} \cdot \mathbf{u}_2)\mathbf{u}_2`$
  - Ký hiệu góc vuông tại chân đường vuông góc
  - Nhãn đẳng thức Pythagoras: $`\lVert \mathbf{v} \rVert^2 = (\mathbf{v} \cdot \mathbf{u}_1)^2 + (\mathbf{v} \cdot \mathbf{u}_2)^2`$
- **Thông điệp trực quan cốt lõi:** Tích vô hướng với một vector đơn vị đo trực tiếp độ dài có dấu của hình chiếu vuông góc.

### Hình 3: Quá Trình Trực Giao Hóa Gram–Schmidt Trong 3 Khung Hình

- **Khung 1 (Đầu vào):** Hai vector xiên $`\mathbf{a}_1, \mathbf{a}_2`$ tạo với nhau một góc nhọn $`\theta \neq 90^\circ`$.
- **Khung 2 (Chuẩn hóa & Trừ hình chiếu):** Chuẩn hóa $`\mathbf{q}_1 = \mathbf{a}_1 / \lVert \mathbf{a}_1 \rVert`$; biểu diễn vector hình chiếu $`\mathbf{p} = (\mathbf{a}_2 \cdot \mathbf{q}_1)\mathbf{q}_1`$ dọc theo $`\mathbf{q}_1`$, và vector phần dư vuông góc $`\mathbf{v}_2 = \mathbf{a}_2 - \mathbf{p}`$ tạo thành tam giác vuông với $`\mathbf{a}_2`$.
- **Khung 3 (Chuẩn hóa phần dư):** Co giãn $`\mathbf{v}_2`$ về độ dài đơn vị $`\mathbf{q}_2 = \mathbf{v}_2 / \lVert \mathbf{v}_2 \rVert`$, hoàn thiện hệ trực chuẩn $`(\mathbf{q}_1, \mathbf{q}_2)`$ trên đường tròn đơn vị.

### Hình 4: Hệ Quy Chiếu Trực Chuẩn Cục Bộ 3D & Phép Chiếu Lên Mặt Phẳng ($`\mathbb{R}^3`$)

- **Mục tiêu:** Sơ đồ 3D đẳng cự của một mặt phẳng bất kỳ $`\Pi: ax + by + cz + d = 0`$ với gốc $`P_0 \in \Pi`$, hai vector tiếp tuyến đơn vị vuông góc nhau $`\hat{\mathbf{u}}, \hat{\mathbf{v}} \in \Pi`$, và vector pháp tuyến đơn vị $`\hat{\mathbf{n}} = \hat{\mathbf{u}} \times \hat{\mathbf{v}}`$ hướng thẳng ra khỏi $`\Pi`$.
- **Minh họa phép chiếu:** Một điểm 3D $`P`$ nằm phía trên mặt phẳng với đường gióng thẳng đứng đứt nét có độ dài $`h = (P - P_0) \cdot \hat{\mathbf{n}}`$ hạ xuống chân đường vuông góc $`P' = P - h\hat{\mathbf{n}} \in \Pi`$, có tọa độ 2D trên mặt phẳng đơn giản là $`((P - P_0) \cdot \hat{\mathbf{u}},\; (P - P_0) \cdot \hat{\mathbf{v}})`$.

---

## 6. Tài Liệu Tham Khảo Nguồn Gốc

1. **OI Wiki — Vector (`geometry/vector`):** https://oi-wiki.org/geometry/vector/
2. **OI Wiki — 2D Computational Geometry (`geometry/2d`):** https://oi-wiki.org/geometry/2d/
3. **OI Wiki — 3D Computational Geometry (`geometry/3d`):** https://oi-wiki.org/geometry/3d/
4. **OI Wiki — Linear Space (`math/linear-algebra/linear-space`):** https://oi-wiki.org/math/linear-algebra/linear-space/
5. **OI Wiki — Basis (`math/linear-algebra/basis`):** https://oi-wiki.org/math/linear-algebra/basis/
6. **OI Wiki — Linear Basis (`math/linear-algebra/linear-basis`):** https://oi-wiki.org/math/linear-algebra/linear-basis/
7. **OI Wiki — Linear Algebra Index (`math/linear-algebra`):** https://oi-wiki.org/math/linear-algebra/
8. **高亦陶 (2008):** 《从立体几何问题看降低编程复杂度》, 中国信息学奥林匹克国家集训队论文 (2008).
9. **常瑞年 (2022):** 《线性代数在OI中的应用》, IOI 中国国家候选队论文集 (2022).
10. **王展鹏 (2020):** 《信息学竞赛中行列式的相关问题》, IOI 中国国家候选队论文集 (2020).
11. **杨乾澜 (2018):** 《浅谈拟阵的一些拓展及其应用》, IOI 中国国家候选队论文集 (2018).
12. **李益明 (2001):** 《计算几何的相关问题》, 中国信息学奥林匹克国家集训队论文 (2001).
13. **CP-Algorithms — Basic Geometry:** https://cp-algorithms.com/geometry/basic-geometry.html
14. **Codeforces Problemset:** https://codeforces.com/problemset/problem/851/B, https://codeforces.com/problemset/problem/993/A, https://codeforces.com/problemset/problem/613/A, https://codeforces.com/problemset/problem/280/A, https://codeforces.com/problemset/problem/1059/D, https://codeforces.com/problemset/problem/598/C
15. **Luogu Problems:** https://www.luogu.com.cn/problem/P3187, https://www.luogu.com.cn/problem/P3265, https://www.luogu.com.cn/problem/P4724
16. **QOJ Problem:** https://qoj.ac/problem/11602
