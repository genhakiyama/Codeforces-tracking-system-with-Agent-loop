# Ghi Chú Nghiên Cứu: Hình Học Tính Toán Trong Lập Trình Thi Đấu

> **Chủ đề:** Hình học tính toán (Computational Geometry) — Các phép toán cơ sở 2D/3D, Sắp xếp theo góc cực, Bao lồi (Andrew / Graham), Cặp thước kẹp xoay (Rotating Calipers), Giao nửa mặt phẳng (Thuật toán S&I), Tổng Minkowski, Kiểm tra điểm nằm trong đa giác & Định lý Pick, Đường quét (Sweep Line), Cặp điểm gần nhất, Đường tròn bao nhỏ nhất (Welzl / Tăng dần ngẫu nhiên), Quy tắc Simpson thích nghi, Phép nghịch đảo đường tròn và Bao lồi động  
> **Bối cảnh hồ sơ cá nhân:** Cá nhân hóa cho tài khoản Codeforces `Raiden_Shougun` (Rating 1764, Expert; Khoảng luyện tập khuyến nghị: 1800–2000; Phán quyết không AC chủ đạo: `WRONG_ANSWER` [52/126]; Ngôn ngữ ưa dùng: `C++23` — xem [cf_profile.md](../../data/cf_profile.md)).  
> **Trạng thái kiểm chứng:** Các nguồn sơ cấp đã được xác minh tuân thủ nghiêm ngặt thứ tự ưu tiên của `SPEC.md` §2.3 (OI Wiki, Tuyển tập bài báo Đội tuyển Quốc gia Trung Quốc, Codeforces/Luogu/QOJ, CP-Algorithms/USACO Guide). Tất cả bài tập Codeforces được liệt kê đều đã được kiểm chứng không trùng lặp (zero overlap) với `solved_problem_ids` trong `data/cf_profile.json`.

---

## 1. Bản Đồ Nguồn Sơ Cấp (Theo Thứ Tự Ưu Tiên)

1. **OI Wiki (Định nghĩa chuẩn tắc, chứng minh, biến thể và độ phức tạp):**
   - [OI Wiki — 计算几何部分简介 (Tổng quan Hình học tính toán)](https://oi-wiki.org/geometry/) — Lộ trình hình học 2D/3D, quản lý sai số số thực và các họ thuật toán chính.
   - [OI Wiki — 二维计算几何基础 (Cơ sở Hình học tính toán 2D)](https://oi-wiki.org/geometry/2d/) — Vector, tích vô hướng/tích có hướng, vị từ định hướng, giao đường thẳng/đoạn thẳng, diện tích đa giác (công thức Shoelace) và kiểm tra điểm trong đa giác.
   - [OI Wiki — 凸包 (Bao lồi & Tổng Minkowski)](https://oi-wiki.org/geometry/convex-hull/) — Định nghĩa hình thức bao lồi 2D/3D, thuật toán Andrew's Monotone Chain ($`O(n \log n)`$), Graham's Scan và tổng Minkowski của hai đa giác lồi ($`O(n + m)`$).
   - [OI Wiki — 旋转卡壳 (Cặp thước kẹp xoay / Rotating Calipers)](https://oi-wiki.org/geometry/rotating-calipers/) — Cặp đỉnh đối cực trên đa giác lồi, đường kính $`O(n)`$, bề rộng, hình chữ nhật bao có diện tích nhỏ nhất và khoảng cách nhỏ nhất/lớn nhất giữa hai đa giác lồi.
   - [OI Wiki — 半平面交 (Giao nửa mặt phẳng)](https://oi-wiki.org/geometry/half-plane/) — Định nghĩa nửa mặt phẳng, hạt nhân đa giác, thuật toán S&I sắp xếp góc cực + hàng đợi hai đầu ($`O(n \log n)`$), khử trùng đường thẳng song song và xử lý miền không bị chặn.
   - [OI Wiki — 最小圆覆盖 (Đường tròn bao nhỏ nhất)](https://oi-wiki.org/geometry/smallest-enclosing-circle/) và [OI Wiki — 随机增量法 (Phương pháp tăng dần ngẫu nhiên)](https://oi-wiki.org/geometry/random-incremental/) — Thuật toán tăng dần ngẫu nhiên kỳ vọng $`O(n)`$ (phương pháp Welzl) kèm chứng minh phân tích ngược.
   - [OI Wiki — 平面最近点对 (Cặp điểm gần nhất trên mặt phẳng)](https://oi-wiki.org/geometry/nearest-points/) — Chứng minh dải chia để trị $`O(n \log n)`$ và phương pháp băm lưới ngẫu nhiên kỳ vọng $`O(n)`$.
   - [OI Wiki — 扫描线 (Đường quét / Sweep Line)](https://oi-wiki.org/geometry/sweep-line/) — Hợp diện tích và hợp chu vi các hình chữ nhật bằng cây phân đoạn trong $`O(n \log n)`$.
   - [OI Wiki — 皮克定理 (Định lý Pick)](https://oi-wiki.org/geometry/picks/) — Mối liên hệ giữa diện tích, số điểm nguyên bên trong và số điểm nguyên trên biên của đa giác lưới đơn.
   - [OI Wiki — 距离 (Các hệ khoảng cách)](https://oi-wiki.org/geometry/distance/) — Khoảng cách Euclid, Manhattan và Chebyshev, bao gồm phép biến đổi tọa độ $`45^\circ`$ chuyển từ Manhattan sang Chebyshev.
   - [OI Wiki — 极坐标系 (Hệ tọa độ cực)](https://oi-wiki.org/geometry/polar-coordinate/) — Biểu diễn cực, thứ tự góc phần tư/nửa mặt phẳng và phép quét góc.
   - [OI Wiki — 三角剖分 (Phép tam giác phân)](https://oi-wiki.org/geometry/triangulation/) — Tam giác phân đa giác và tính chất đường tròn ngoại tiếp rỗng của tam giác phân Delaunay.
   - [OI Wiki — 反演变换 (Phép nghịch đảo đường tròn)](https://oi-wiki.org/geometry/inversion/) — Ánh xạ nghịch đảo bảo giác biến đổi đường tròn/đường thẳng đi qua hoặc không đi qua tâm nghịch đảo.
   - [OI Wiki — 三维计算几何基础 (Cơ sở Hình học tính toán 3D)](https://oi-wiki.org/geometry/3d/) — Tích có hướng/vô hướng 3D, tích hỗn tạp, biểu diễn mặt phẳng và bao lồi 3D.
   - [OI Wiki — 自适应辛普森法 (Quy tắc Simpson thích nghi)](https://oi-wiki.org/math/numerical/simpson/) — Tích phân số đệ quy cho các hình cong và diện tích hợp hình tròn.

2. **Tuyển Tập Bài Báo Đội Tuyển Quốc Gia Trung Quốc (国家集训队论文 / NOI & IOI China National Candidate Team Papers):**
   - **李益明 (Li Yiming), 2001** — 《计算几何的相关问题》 (*2001 年全国青少年信息学奥林匹克中国国家集训队论文集*). Tổng hợp nền tảng sớm về mô hình hóa hình học tính toán trong OI, kỷ luật quản lý sai số số thực và quy giản ràng buộc hình học về các phép toán cơ sở chuẩn tắc.
   - **李澎煦 (Li Pengxu), 2002** — 《半平面交的算法及其应用》 (*2002 年全国青少年信息学奥林匹克中国国家集训队论文集*). Hệ thống hóa bài toán giao nửa mặt phẳng (thuật toán tăng dần $`O(n^2)`$ so với thuật toán S&I sắp xếp góc cực + hàng đợi hai đầu $`O(n \log n)`$) cùng các phép quy về hạt nhân đa giác, tính khả kiến và quy hoạch tuyến tính 2D.
   - **朱泽园 (Zhu Zeyuan), 2006** — 《半平面交的新算法及其实用价值》 (*2006 年全国青少年信息学奥林匹克中国国家集训队论文集*). Giới thiệu thuật toán Sắp xếp và Tăng dần (Sort-and-Incremental / S&I) dùng hàng đợi hai đầu (deque) trong $`O(n \log n)`$ kèm phân tích tính đúng đắn chặt chẽ, bất biến loại bỏ phần tử ở hai đầu hàng đợi và tối ưu hằng số thực tiễn được áp dụng rộng rãi trong OI và ICPC.
   - **高逸涵 (Gao Yihan), 2007** — 《与圆有关的离散化》 (*2007 年全国青少年信息学奥林匹克中国国家集训队论文集*). Xây dựng các kỹ thuật rời rạc hóa cho hợp hình tròn, khoảng cung tròn và bố trí đường tròn (quy giản hình học đường tròn liên tục về các khoảng sự kiện rời rạc kết hợp định lý Green hoặc tích phân Simpson).
   - **程芃祺 (Cheng Pengqi), 2008** — 《计算几何中的二分思想》 (*2008 年全国青少年信息学奥林匹克中国国家集训队论文集*). Hình thức hóa tìm kiếm nhị phân theo tham số trong hình học tính toán: tính đơn điệu của giao nửa mặt phẳng khả thi, phủ đường tròn, và các truy vấn kiểm tra điểm trong đa giác lồi / tiếp tuyến trong $`O(\log n)`$.
   - **顾研 (Gu Yan), 2008** — 《浅谈随机化思想在几何问题中的应用》 (*2008 年全国青少年信息学奥林匹克中国国家集训队论文集*). Trình bày phương pháp phân tích ngược (Backwards Analysis) cho các thuật toán hình học tăng dần ngẫu nhiên (đường tròn bao nhỏ nhất, quy hoạch tuyến tính nửa mặt phẳng ngẫu nhiên và cặp điểm gần nhất ngẫu nhiên).
   - **高亦陶 (Gao Yitao), 2008** — 《从立体几何问题看降低编程复杂度》 (*2008 年全国青少年信息学奥林匹克中国国家集训队论文集*). Phân tích các phép quy giản bằng vector và hệ quy chiếu trong hình học 3D nhằm giảm thiểu phân chia trường hợp, lỗi suy biến và mất ổn định số thực.
   - **林立 (Lin Li), 2021** — 《浅析一些维护二维点的算法》 (*2021 年 IOI 中国国家候选队论文集*). Khảo sát các phương pháp hiện đại dùng cấu trúc dữ liệu để duy trì tập điểm 2D, bao gồm bao lồi động, phân rã cây tìm kiếm nhị phân cân bằng / cây phân đoạn và các truy vấn hình học trực tuyến.

3. **Các Nền Tảng Bài Tập Chính Thức (Siêu dữ liệu, ràng buộc, độ khó & nhãn chuẩn đã kiểm chứng):**
   - **Codeforces** (`https://codeforces.com/problemset` và [Codeforces API](https://codeforces.com/apiHelp))
   - **Luogu** (`https://www.luogu.com.cn/`)
   - **QOJ** (`https://qoj.ac/`)

4. **Đối Chiếu Quốc Tế:**
   - [CP-Algorithms — Convex Hull Construction](https://cp-algorithms.com/geometry/convex-hull.html) — Đối chiếu thuật toán Andrew's Monotone Chain, cờ giữ điểm thẳng hàng và Graham's Scan.
   - [CP-Algorithms — Half-Plane Intersection (S&I Algorithm)](https://cp-algorithms.com/geometry/half-plane-intersection.html) — Đối chiếu thuật toán S&I dùng hàng đợi hai đầu $`O(n \log n)`$ và quy ước khung bao.
   - [CP-Algorithms — Minkowski Sum of Convex Polygons](https://cp-algorithms.com/geometry/minkowski-sum.html) — Đối chiếu kỹ thuật trộn cạnh $`O(n + m)`$ và neo đỉnh dưới-trái nhất.
   - [USACO Guide — Geometry Primitives](https://usaco.guide/plat/geo-prim), [Sweep Line](https://usaco.guide/plat/sweep-line), và [Convex Hull](https://usaco.guide/plat/convex-hull) — Đối chiếu mã mẫu C++ cấp độ Platinum và danh sách kiểm tra trường hợp biên.

---

## 2. Nền Tảng Hình Thức & Các Phép Toán Cơ Sở (OI Wiki)

### 2.1 Vector, Tích Vô Hướng, Tích Có Hướng & Vị Từ Chính Xác

Theo [OI Wiki — 二维计算几何基础](https://oi-wiki.org/geometry/2d/):

Cho hai vector $`\vec{a} = (x_1, y_1)`$ và $`\vec{b} = (x_2, y_2)`$ trong $`\mathbb{R}^2`$.

- **Tích vô hướng (Dot product / Inner product):**

```math
\vec{a} \cdot \vec{b} = x_1 x_2 + y_1 y_2 = \lvert \vec{a} \rvert \lvert \vec{b} \rvert \cos \theta
```

- **Tích có hướng 2D (Diện tích có dấu hình bình hành / Định thức):**

```math
\vec{a} \times \vec{b} = x_1 y_2 - y_1 x_2 = \lvert \vec{a} \rvert \lvert \vec{b} \rvert \sin \theta
```

- **Vị từ định hướng (`orient(A, B, C)`):** Với ba điểm $`A, B, C \in \mathbb{R}^2`$:

```math
\operatorname{orient}(A, B, C) = (B - A) \times (C - A)
```

  - $`\operatorname{orient}(A, B, C) > 0`$: $`C`$ nằm hoàn toàn về phía **trái** của đường thẳng có hướng $`\overrightarrow{AB}`$ (rẽ ngược chiều kim đồng hồ / CCW).
  - $`\operatorname{orient}(A, B, C) < 0`$: $`C`$ nằm hoàn toàn về phía **phải** của đường thẳng có hướng $`\overrightarrow{AB}`$ (rẽ cùng chiều kim đồng hồ / CW).
  - $`\operatorname{orient}(A, B, C) = 0`$: $`A, B, C`$ **thẳng hàng**.

- **Quy tắc Độ chính xác & Số học nguyên (Then chốt để phòng tránh `WRONG_ANSWER`):**
  - Bất cứ khi nào tọa độ đầu vào là số nguyên với $`\lvert x \rvert, \lvert y \rvert \le 10^9`$, tích có hướng $`(x_1 y_2 - y_1 x_2)`$ có thể đạt tới $`8 \times 10^{18}`$ (do hiệu tọa độ lên đến $`2 \times 10^9`$), rất dễ **tràn số kiểu nguyên 64-bit có dấu `long long`** ($`\approx 9.22 \times 10^{18}`$ khi tính bình phương khoảng cách hoặc tích ba thừa số, và tràn ngay lập tức khi nhân tọa độ với $`2`$ hoặc cộng dồn). Hãy dùng `__int128` cho các tích có hướng nguyên, bình phương khoảng cách và phép so sánh góc cực bất cứ khi nào tọa độ có thể đạt mức $`10^9`$.
  - Khi không thể tránh khỏi số học dấu phẩy động (`long double`, ví dụ tính giao điểm, hình học đường tròn, phép quay), hãy định nghĩa một ngưỡng sai số nhất quán `eps` (thường từ $`10^{-9}`$ đến $`10^{-12}`$) và đưa **mọi** phép so sánh đi qua hàm dấu ba trạng thái:

```math
\operatorname{sgn}(x) = \begin{cases} -1 & \text{if } x < -\varepsilon \\ 0 & \text{if } \lvert x \rvert \le \varepsilon \\ +1 & \text{if } x > \varepsilon \end{cases}
```

### 2.2 Giao Đoạn Thẳng, Diện Tích Đa Giác & Điểm Trong Đa Giác

Theo [OI Wiki — 二维计算几何基础](https://oi-wiki.org/geometry/2d/):

- **Giao hai đường thẳng:** Cho hai đường thẳng có hướng $`P + t\vec{v}`$ và $`Q + u\vec{w}`$ với $`\vec{v} \times \vec{w} \neq 0`$:

```math
t = \frac{(Q - P) \times \vec{w}}{\vec{v} \times \vec{w}}, \qquad I = P + t\vec{v}
```

- **Giao hai đoạn thẳng:** Hai đoạn thẳng $`AB`$ và $`CD`$ cắt nhau thực sự (proper intersection) khi và chỉ khi $`\operatorname{orient}(A, B, C) \cdot \operatorname{orient}(A, B, D) < 0`$ và $`\operatorname{orient}(C, D, A) \cdot \operatorname{orient}(C, D, B) < 0`$. Giao không thực sự (tại đầu mút hoặc thẳng hàng) xảy ra khi và chỉ khi một đầu mút $`X`$ nằm trên đoạn còn lại $`YZ`$, tương đương với $`\operatorname{orient}(Y, Z, X) = 0`$ và $`(X - Y) \cdot (X - Z) \le 0`$.
- **Công thức Shoelace (Diện tích có dấu của đa giác):** Với đa giác đơn có các đỉnh $`P_0, P_1, \dots, P_{n-1}`$ theo thứ tự CCW (chỉ số lấy theo modulo $`n`$):

```math
2A = \sum_{i=0}^{n-1} (P_i \times P_{(i+1) \bmod n})
```

  - Giữ nguyên $`2A`$ dưới dạng số nguyên chính xác giúp loại bỏ hoàn toàn sai số dấu phẩy động khi so sánh diện tích hoặc áp dụng định lý Pick.
- **Kiểm tra điểm nằm trong đa giác (Point-in-Polygon):**
  - **Đa giác đơn tổng quát ($`O(n)`$):** Thuật toán số vòng quay (Winding number) — ổn định trước các trường hợp suy biến tia nằm ngang nhờ theo dõi các lần cắt cạnh có dấu qua đường thẳng ngang $`y = P_y`$.
  - **Đa giác lồi ($`O(\log n)`$):** Neo tại đỉnh $`P_0`$ (thứ tự CCW). Loại ngay lập tức nếu $`(P_1 - P_0) \times (Q - P_0) < 0`$ hoặc $`(P_{n-1} - P_0) \times (Q - P_0) > 0`$ (dùng bất đẳng thức nghiêm ngặt nếu không tính biên). Ngược lại, tìm kiếm nhị phân tam giác quạt duy nhất $`\triangle P_0 P_k P_{k+1}`$ chứa tia $`\overrightarrow{P_0 Q}`$ và kiểm tra $`(P_{k+1} - P_k) \times (Q - P_k) \ge 0`$.

### 2.3 Sắp Xếp Theo Góc Cực (Hàm So Sánh Nửa Mặt Phẳng Chính Xác)

Theo [OI Wiki — 极坐标系](https://oi-wiki.org/geometry/polar-coordinate/) và [OI Wiki — 二维计算几何基础](https://oi-wiki.org/geometry/2d/):

Việc sắp xếp các vector nguyên khác không bằng `atan2l(y, x)` gặp lỗi mất độ chính xác khi hai vector có hệ số góc gần trùng nhau ở tọa độ lớn ($`\sim 10^9`$, nơi hiệu góc có thể nhỏ cỡ $`\approx 10^{-18}`$, nhỏ hơn bước lượng tử ULP của `double` 64-bit là $`2^{-53} \approx 1.1 \times 10^{-16}`$ và sát ngưỡng ULP của `long double` 80-bit).

Phép **thứ tự yếu nghiêm ngặt (strict weak ordering)** chính xác phân hoạch $`\mathbb{R}^2 \setminus \{(0, 0)\}`$ thành hai nửa mặt phẳng:

```math
\operatorname{half}(\vec{v}) = \begin{cases} 0 & \text{if } v_y > 0 \text{ or } (v_y = 0 \text{ and } v_x > 0) \\ 1 & \text{otherwise} \end{cases}
```

Khi đó $`\vec{a} \prec \vec{b}`$ khi và chỉ khi:
1. $`\operatorname{half}(\vec{a}) < \operatorname{half}(\vec{b})`$, HOẶC
2. $`\operatorname{half}(\vec{a}) = \operatorname{half}(\vec{b})`$ và $`\vec{a} \times \vec{b} > 0`$.

Hàm so sánh này đảm bảo tính bắc cầu (do đó là một thứ tự yếu nghiêm ngặt hợp lệ cho `std::sort`) và chính xác 100% khi dùng `__int128` (không lượng giác, không sai số dấu phẩy động).

### 2.4 Định Lý Pick & Các Phép Biến Đổi Khoảng Cách

Theo [OI Wiki — 皮克定理](https://oi-wiki.org/geometry/picks/) và [OI Wiki — 距离](https://oi-wiki.org/geometry/distance/):

- **Định lý Pick:** Với mọi đa giác đơn có các đỉnh nằm trên lưới nguyên $`\mathbb{Z}^2`$, có diện tích $`S`$, số điểm nguyên bên trong $`i`$ và số điểm nguyên trên biên $`b`$:

```math
S = i + \frac{b}{2} - 1 \iff 2i = 2S - b + 2
```

  trong đó $`b = \sum_{k=0}^{n-1} \gcd(\lvert x_{k+1} - x_k \rvert, \lvert y_{k+1} - y_k \rvert)`$.
- **Phép biến đổi Manhattan sang Chebyshev:** Xoay hệ trục tọa độ một góc $`45^\circ`$ và phóng đại thêm $`\sqrt{2}`$ tạo thành ánh xạ $`(x, y) \mapsto (x + y, x - y)`$:

```math
\lvert x_1 - x_2 \rvert + \lvert y_1 - y_2 \rvert = \max\big(\lvert (x_1 + y_1) - (x_2 + y_2) \rvert,\; \lvert (x_1 - y_1) - (x_2 - y_2) \rvert\big)
```

  Phép biến đổi này chuyển các hình cầu $`L_1`$ (hình thoi) thành hình vuông song song trục tọa độ (hình cầu $`L_\infty`$), mở đường cho các phép quy giản về đường quét 2D và mảng cộng dồn.

---

## 3. Bao Lồi, Cặp Thước Kẹp Xoay & Tổng Minkowski

### 3.1 Bao Lồi — Thuật Toán Andrew's Monotone Chain ($`O(n \log n)`$)

Theo [OI Wiki — 凸包](https://oi-wiki.org/geometry/convex-hull/) và [CP-Algorithms — Convex Hull](https://cp-algorithms.com/geometry/convex-hull.html):

- **Định nghĩa:** Bao lồi $`\operatorname{CH}(S)`$ của một tập điểm hữu hạn $`S \subset \mathbb{R}^2`$ là tập lồi nhỏ nhất chứa $`S`$, tương đương với giao của tất cả các tập lồi chứa $`S`$.
- **Thuật toán Andrew's Monotone Chain:**
  1. Sắp xếp các điểm theo thứ tự từ điển $`(x, y)`$ và loại bỏ điểm trùng lặp.
  2. Xây dựng **bao lồi dưới** từ trái sang phải: khi kích thước ngăn xếp $`\ge 2`$ và $`\operatorname{orient}(H_{m-2}, H_{m-1}, P_i) \le 0`$, loại bỏ $`H_{m-1}`$. (Đổi $`\le 0`$ thành $`< 0`$ nếu cần giữ lại các điểm thẳng hàng trên biên.)
  3. Xây dựng **bao lồi trên** từ phải sang trái với cùng bất biến, chỉ đẩy ra tới mốc kích thước của bao lồi dưới.
  4. Bỏ đỉnh xuất phát bị lặp ở cuối danh sách.
- **Tính đúng đắn & Độ phức tạp:** Bước sắp xếp tốn $`O(n \log n)`$. Mỗi điểm được đưa vào ngăn xếp tối đa hai lần (mỗi chuỗi một lần) và lấy ra tối đa hai lần, nên tổng thao tác ngăn xếp là $`O(n)`$ khấu hao. Khác với Graham's Scan, thuật toán Andrew chỉ dùng sắp xếp từ điển (không cần sắp xếp góc cực) và tách bạch sẵn chuỗi lồi trên – dưới, trực tiếp phục vụ cho tìm kiếm nhị phân tiếp tuyến bao lồi và tổng Minkowski.

### 3.2 Cặp Thước Kẹp Xoay — Rotating Calipers ($`O(n)`$)

Theo [OI Wiki — 旋转卡壳](https://oi-wiki.org/geometry/rotating-calipers/):

- **Cặp đỉnh đối cực (Antipodal Pairs):** Hai đỉnh $`u, v`$ của đa giác lồi $`P`$ được gọi là **đối cực** nếu tồn tại hai đường thẳng tựa song song của $`P`$ đi qua $`u`$ và $`v`$. Một đa giác lồi $`n`$ đỉnh có tối đa $`O(n)`$ cặp đỉnh đối cực.
- **Bất biến đơn đỉnh (Unimodality Invariant):** Với một cạnh có hướng cố định $`\overrightarrow{P_i P_{i+1}}`$ của đa giác lồi CCW, diện tích tam giác có dấu $`(P_{i+1} - P_i) \times (P_j - P_i)`$ là hàm đơn đỉnh khi $`j`$ chạy quanh đa giác. Khi $`i`$ tiến đơn điệu từ $`0`$ đến $`n-1`$, đỉnh đạt cực đại $`j^*(i)`$ cũng tiến đơn điệu theo!
- **Các ứng dụng trong $`O(n)`$ sau khi dựng bao lồi $`O(n \log n)`$:**
  1. **Đường kính bao lồi (Cặp điểm xa nhất):** Tăng con trỏ $`j`$ khi $`\operatorname{area}(P_i, P_{i+1}, P_{j+1}) > \operatorname{area}(P_i, P_{i+1}, P_j)`$; cập nhật kết quả bằng $`\max(\operatorname{dist}(P_i, P_j), \operatorname{dist}(P_{i+1}, P_j))`$.
  2. **Hình chữ nhật bao có diện tích nhỏ nhất (Luogu `P3187 [HNOI2007]`):** Định lý: Hình chữ nhật bao có diện tích nhỏ nhất của một đa giác lồi luôn có ít nhất một cạnh nằm cùng phương (trùng đường thẳng) với một cạnh của đa giác. Duy trì ba con trỏ đơn điệu theo cạnh $`\overrightarrow{P_i P_{i+1}}`$: đỉnh trên $`t`$ (tối đa hóa tích có hướng), đỉnh phải $`r`$ (tối đa hóa tích vô hướng) và đỉnh trái $`l`$ (tối thiểu hóa tích vô hướng). Lưu ý khởi tạo $`l`$ hợp lý sau $`t`$ để nó bắt đầu ở phía đối diện của bao lồi!
  3. **Khoảng cách nhỏ nhất giữa hai đa giác lồi:** Dịch chuyển đồng thời các con trỏ đối cực trên cả hai bao lồi trong $`O(n + m)`$.

### 3.3 Tổng Minkowski Của Hai Đa Giác Lồi ($`O(n + m)`$)

Theo [OI Wiki — 凸包](https://oi-wiki.org/geometry/convex-hull/) và [CP-Algorithms — Minkowski Sum](https://cp-algorithms.com/geometry/minkowski-sum.html):

- **Định nghĩa:** Với hai tập hợp $`A, B \subset \mathbb{R}^2`$:

```math
A \oplus B = \{a + b \mid a \in A,\; b \in B\}
```

- **Định lý then chốt:** Nếu $`A`$ và $`B`$ là hai đa giác lồi CCW có lần lượt $`n`$ và $`m`$ đỉnh, thì $`A \oplus B`$ là một đa giác lồi có tối đa $`n + m`$ đỉnh. Hơn nữa:
  1. Đỉnh dưới-trái nhất của $`A \oplus B`$ là $`A_0 + B_0`$, trong đó $`A_0`$ và $`B_0`$ là các đỉnh dưới-trái nhất của $`A`$ và $`B`$.
  2. Đa tập cạnh có hướng của $`A \oplus B`$ thu được bằng cách trộn hai dãy cạnh có hướng CCW của $`A`$ và $`B`$ theo thứ tự góc cực (gộp các cạnh cùng hướng thẳng hàng bằng phép cộng vector).
- **Quy giản phát hiện va chạm (Luogu `P4557 [JSOI2018] 战争`):** Phép tịnh tiến bao lồi $`B`$ theo vector $`\vec{v}`$ giao với bao lồi $`A`$ khi và chỉ khi:

```math
\exists a \in A,\; b \in B : a = b + \vec{v} \iff \vec{v} \in A \oplus (-B)
```

  Nhờ đó, mỗi truy vấn tịnh tiến quy về một phép kiểm tra điểm nằm trong đa giác lồi trong $`O(\log(n + m))`$ đối với $`C = A \oplus (-B)`$!
- **Số đỉnh của tổng Minkowski nhiều đa giác (CF `1195F`):** Số đỉnh của $`P_l \oplus P_{l+1} \oplus \dots \oplus P_r`$ bằng đúng số lượng **hướng cạnh đơn vị phân biệt** (các vector cạnh có hướng đã tối giản $`(\Delta x / g, \Delta y / g)`$) xuất hiện trong các đa giác từ $`l`$ đến $`r`$, quy giản bài toán đếm số đỉnh tổng Minkowski trên đoạn về truy vấn đếm phần tử phân biệt trên đoạn ngoại tuyến (cây Fenwick / thuật toán Mo).

---

## 4. Giao Nửa Mặt Phẳng — Thuật Toán S&I (Bài Báo Đội Tuyển Quốc Gia Trung Quốc)

Theo **李澎煦 (2002)**, **朱泽园 (2006)** và [OI Wiki — 半平面交](https://oi-wiki.org/geometry/half-plane/):

- **Biểu diễn:** Biểu diễn mỗi nửa mặt phẳng bằng một đường thẳng có hướng $`L_i = (P_i, \vec{v}_i)`$, xác định miền đóng nằm bên **trái** của nó:

```math
H(L_i) = \{ X \in \mathbb{R}^2 \mid \vec{v}_i \times (X - P_i) \ge 0 \}
```

- **Thuật toán Sắp xếp và Tăng dần (Sort-and-Incremental / S&I, Zhu Zeyuan 2006) trong $`O(n \log n)`$:**
  1. **Sắp xếp góc cực:** Sắp xếp tất cả đường thẳng có hướng $`L_i`$ theo góc cực của $`\vec{v}_i`$. Với các đường song song cùng hướng ($`\vec{v}_i \times \vec{v}_j = 0`$ và $`\vec{v}_i \cdot \vec{v}_j > 0`$), chỉ giữ lại nửa mặt phẳng nằm **bên trái nhất** (chặt nhất): $`L_i`$ chặt hơn $`L_j`$ khi và chỉ khi $`P_i`$ nằm hẳn bên trái $`L_j`$ ($`\vec{v}_j \times (P_i - P_j) > 0`$).
  2. **Duy trì hàng đợi hai đầu (Deque):** Duy trì hàng đợi hai đầu chứa các nửa mặt phẳng đang hoạt động $`q[l \dots r]`$ và các giao điểm kề nhau $`p[l \dots r-1]`$ với $`p[k] = L_{q[k]} \cap L_{q[k+1]}`$. Khi chèn thêm đường thẳng mới $`L`$:
     - Khi $`l < r`$ và $`p[r-1]`$ nằm bên **phải** của $`L`$ ($`\vec{v}_L \times (p[r-1] - P_L) < -\varepsilon`$), loại bỏ ở **cuối** (`r--`).
     - Khi $`l < r`$ và $`p[l]`$ nằm bên **phải** của $`L`$, loại bỏ ở **đầu** (`l++`).
     - **Quy tắc thứ tự sống còn (Zhu Zeyuan 2006):** BẮT BUỘC phải loại bỏ ở **cuối trước rồi mới đến đầu**! Nếu một nửa mặt phẳng làm cho toàn bộ phần giao hiện tại trở nên rỗng, việc loại bỏ ở cuối trước đảm bảo các đường ngược hướng không để lại giao điểm lỗi thời ở đầu hàng đợi.
     - Loại bỏ trường hợp giao rỗng do hai đường song song ngược hướng: nếu $`l \le r`$ và $`\vec{v}_{q[r]} \times \vec{v}_L \le 0`$, trả về rỗng.
     - Đưa $`L`$ vào cuối và tính $`p[r-1] = L_{q[r-1]} \cap L_{q[r]}`$.
  3. **Pha khép vòng:** Sau khi duyệt hết mọi đường thẳng, đóng biên khép kín: khi $`l < r`$ và $`p[r-1]`$ nằm bên phải $`L_{q[l]}`$, loại bỏ cuối (`r--`); tương tự loại bỏ đầu nếu $`p[l]`$ nằm bên phải $`L_{q[r]}`$.
  4. **Kiểm tra tính khả thi:** Nếu $`r - l + 1 < 3`$, phần giao có diện tích bằng không (hoặc rỗng). Ngược lại, các đỉnh của đa giác giao là $`p[l \dots r-1]`$ cộng thêm $`L_{q[r]} \cap L_{q[l]}`$.
  5. **Miền giao không bị chặn:** Thêm sẵn 4 nửa mặt phẳng tạo thành khung bao lớn ($`\pm M`$, ví dụ $`M = 10^9`$) trước khi chạy S&I nếu đề bài cho phép miền khả thi không bị chặn.

- **Ứng dụng trọng tâm (Li Pengxu 2002; Cheng Pengqi 2008):**
  - **Hạt nhân đa giác (Polygon Kernel):** Lấy giao $`n`$ nửa mặt phẳng hướng vào trong tương ứng với các cạnh của đa giác đơn.
  - **Quy hoạch tuyến tính 2D / Tìm kiếm nhị phân theo tham số:** Tối đa hóa/tối thiểu hóa tham số $`t`$ thỏa mãn các ràng buộc tuyến tính $`a_i(t) x + b_i(t) y + c_i(t) \ge 0`$ bằng cách tìm kiếm nhị phân $`t`$ và kiểm tra giao nửa mặt phẳng khác rỗng trong $`O(n \log n \log(1/\varepsilon))`$.

---

## 5. Hình Học Ngẫu Nhiên, Đường Quét, Cặp Điểm Gần Nhất & Kỹ Thuật Nâng Cao

### 5.1 Đường Tròn Bao Nhỏ Nhất — Thuật Toán Tăng Dần Ngẫu Nhiên (Kỳ Vọng $`O(n)`$)

Theo [OI Wiki — 最小圆覆盖](https://oi-wiki.org/geometry/smallest-enclosing-circle/), [OI Wiki — 随机增量法](https://oi-wiki.org/geometry/random-incremental/) và **顾研 (Gu Yan, 2008)**:

- **Bổ đề duy nhất:** Đường tròn bao nhỏ nhất $`C(S)`$ của mọi tập điểm hữu hạn $`S \subset \mathbb{R}^2`$ là duy nhất và được xác định bởi tối đa 3 điểm nằm trên biên của nó.
- **Thuật toán:** Hoán vị ngẫu nhiên $`P_1, \dots, P_n`$. Duy trì $`C`$ là đường tròn bao nhỏ nhất của $`P_1 \dots P_{i-1}`$.
  - Nếu $`P_i \in C`$, bỏ qua.
  - Ngược lại, $`P_i`$ **chắc chắn** nằm trên biên của $`C(P_1 \dots P_i)`$. Đặt $`C = (P_i, 0)`$ và duyệt $`j = 1 \dots i-1`$: nếu $`P_j \notin C`$, đặt $`C = \text{circle}(P_i, P_j)`$ và duyệt $`k = 1 \dots j-1`$: nếu $`P_k \notin C`$, đặt $`C = \text{circumcircle}(P_i, P_j, P_k)`$.
- **Chứng minh bằng Phân tích ngược (Gu Yan 2008):**
  - Tại bước $`i`$ của vòng lặp ngoài, $`P_i \notin C(P_1 \dots P_{i-1})`$ khi và chỉ khi $`P_i`$ là một trong tối đa $`3`$ điểm biên xác định $`C(P_1 \dots P_i)`$. Dưới một hoán vị ngẫu nhiên đều, biến cố này xảy ra với xác suất không vượt quá $`3 / i`$.
  - Tương tự, ở vòng lặp thứ hai (với 1 điểm biên đã cố định), xác suất để $`P_j`$ kích hoạt vòng lặp trong cùng $`O(j)`$ tối đa là $`2 / j`$.
  - Do đó, chi phí kỳ vọng của vòng lặp giữa khi được kích hoạt là $`O(i) + \sum_{j=1}^{i-1} \frac{2}{j} \cdot O(j) = O(i)`$, và tổng thời gian chạy kỳ vọng là:

```math
\mathbb{E}[T(n)] = \sum_{i=1}^{n} \left(O(1) + \frac{3}{i} \cdot O(i)\right) = O(n)
```

### 5.2 Cặp Điểm Gần Nhất Trên Mặt Phẳng ($`O(n \log n)`$ & Kỳ Vọng $`O(n)`$)

Theo [OI Wiki — 平面最近点对](https://oi-wiki.org/geometry/nearest-points/):

- **Chia để trị ($`O(n \log n)`$):** Sắp xếp các điểm theo $`x`$. Chia đôi tại hoành độ giữa $`x_{\text{mid}}`$, gọi đệ quy để lấy $`d = \min(d_L, d_R)`$, rồi gom các điểm trong dải $`\lvert x - x_{\text{mid}} \rvert < d`$ đã sắp xếp theo $`y`$ (qua trộn kiểu merge-sort trong $`O(n)`$ mỗi tầng). Lập luận đóng gói: mọi hình chữ nhật kích thước $`2d \times d`$ chứa tối đa 7 điểm khác (mỗi ô vuông con $`d/2 \times d/2`$ chứa tối đa 1 điểm thuộc cùng một nửa), nên mỗi điểm trong dải chỉ cần kiểm tra $`O(1)`$ điểm kế sau.
- **Đường quét / `std::set` ($`O(n \log n)`$):** Quét từ trái sang phải, duy trì các điểm đang hoạt động có $`x_i - x_j < d`$ trong một `std::set` sắp xếp theo khóa $`(y, x)`$, và chỉ truy vấn trong khoảng $`[y_i - d, y_i + d]`$.

### 5.3 Đường Quét (Hợp Hình Chữ Nhật) & Quy Tắc Simpson Thích Nghi

Theo [OI Wiki — 扫描线](https://oi-wiki.org/geometry/sweep-line/), [OI Wiki — 自适应辛普森法](https://oi-wiki.org/math/numerical/simpson/) và **高逸涵 (Gao Yihan, 2007)**:

- **Đường quét tính hợp diện tích hình chữ nhật ($`O(n \log n)`$):** Rời rạc hóa tung độ $`y`$ thành $`m - 1`$ đoạn cơ sở. Quét các cạnh đứng ($`+1`$ tại cạnh trái $`x_1`$, `−1` tại cạnh phải $`x_2`$) và duy trì một cây phân đoạn mà mỗi nút lưu `cnt` (số lần đoạn này bị phủ hoàn toàn — không cần đẩy nhãn lười vì mọi phép cộng và trừ đều ghép cặp tuyệt đối!) và `len` (tổng độ dài bị phủ trong khoảng quản lý của nút).
- **Quy tắc Simpson thích nghi:** Xấp xỉ $`\int_l^r f(x)\,dx`$ qua công thức:

```math
S(l, r) = \frac{r - l}{6}\left(f(l) + 4f\!\left(\frac{l+r}{2}\right) + f(r)\right)
```

  Gọi đệ quy trên $`[l, m]`$ và $`[m, r]`$ với ngưỡng sai số $`\varepsilon / 2`$ mỗi khi $`\lvert S(l, m) + S(m, r) - S(l, r) \rvert > 15\varepsilon`$, và trả về $`S(l, m) + S(m, r) + \frac{S(l, m) + S(m, r) - S(l, r)}{15}`$ khi hội tụ. Được sử dụng trong OI cho bài toán hợp hình tròn (kết hợp với rời rạc hóa cung tròn của Gao Yihan 2007) và giao diện tích các miền biên cong.

### 5.4 Phép Nghịch Đảo Đường Tròn & Bao Lồi Động

Theo [OI Wiki — 反演变换](https://oi-wiki.org/geometry/inversion/) và **林立 (Lin Li, 2021)**:

- **Phép nghịch đảo đường tròn:** Với tâm nghịch đảo $`O`$ và bán kính $`R`$, ánh xạ $`P \neq O`$ thành $`P'`$ trên tia $`\overrightarrow{OP}`$ thỏa mãn $`\lvert OP \rvert \cdot \lvert OP' \rvert = R^2`$.
  - Đường tròn đi qua $`O`$ $`\leftrightarrow`$ đường thẳng không đi qua $`O`$.
  - Đường tròn không đi qua $`O`$ $`\leftrightarrow`$ đường tròn không đi qua $`O`$.
  - Tính tiếp xúc và góc giao được bảo toàn (ánh xạ bảo giác), biến bài toán tìm đường tròn tiếp xúc hai đường tròn cho trước thành bài toán tìm tiếp tuyến chung của hai đường tròn!
- **Bao lồi động (CF `70D`; Lin Li 2021):** Duy trì riêng bao lồi trên và bao lồi dưới trong hai cấu trúc `std::map<long long, long long>` (hoặc `std::set<Point>`) theo khóa tọa độ $`x`$. Mỗi điểm được chèn một lần và xóa tối đa một lần, cho độ phức tạp khấu hao $`O(\log n)`$ mỗi thao tác chèn và $`O(\log n)`$ trường hợp xấu nhất cho mỗi truy vấn kiểm tra điểm nằm trong bao lồi.

---

## 6. Rào Chắn Phòng Tránh Bẫy Cá Nhân Hóa Cho `Raiden_Shougun`

Dựa trên hồ sơ của `Raiden_Shougun` (`WRONG_ANSWER`: 52/126 bài nộp, rating 1764, `C++23`):

1. **Tràn số nguyên 64-bit trong tích có hướng & bình phương khoảng cách:** Với $`\lvert x \rvert, \lvert y \rvert \le 10^9`$, $`(B - A) \times (C - A)`$ có thể chạm mức $`\pm 8 \times 10^{18}`$, còn các biểu thức như $`(a \cdot b)^2`$ hay định thức tâm đường tròn ngoại tiếp dễ dàng đạt $`10^{27}`$. Luôn ép kiểu sang `__int128` cho mọi vị từ hình học nguyên.
2. **Bẫy sai số của `atan2` khi sắp xếp góc cực:** Không bao giờ sắp xếp vector nguyên bằng `atan2(y, x)` khi tọa độ đạt $`10^9`$. Hãy dùng hàm so sánh nửa mặt phẳng + tích có hướng chính xác.
3. **Điểm thẳng hàng & trùng lặp trong Bao lồi / Cặp thước kẹp xoay:** Luôn khử trùng các điểm trước khi chạy Andrew's Monotone Chain. Xử lý tường minh các bao lồi suy biến ($`n = 1`$, $`n = 2`$, hoặc toàn bộ điểm thẳng hàng) trước khi chạy cặp thước kẹp xoay hoặc tìm kiếm nhị phân kiểm tra điểm trong đa giác.
4. **Thứ tự loại phần tử trong Deque & Đường song song của S&I:** Luôn khử trùng các đường thẳng song song cùng hướng bằng cách giữ lại đường bên trái nhất, luôn loại bỏ **cuối trước rồi mới đến đầu** khi chèn đường thẳng mới, và nhớ chạy pha khép vòng cuối cùng.
5. **Chưa chuẩn hóa `-0.0` và lỗi miền xác định của `acos` / `sqrt`:** Luôn kẹp đối số của `std::acos` vào `[-1.0L, 1.0L]` và đối số của `std::sqrt` bằng `std::max(0.0L, val)` để tránh phán quyết `NaN` trong các bài toán giao đường tròn và tính góc (ví dụ CF `600D`).
6. **Xáo trộn ngẫu nhiên bằng `rand()` chưa đặt hạt giống:** Với thuật toán Welzl / Đường tròn bao nhỏ nhất, luôn dùng `std::mt19937_64` với hạt giống đồng hồ độ bất định cao hoặc hằng số hạt giống mạnh (`std::shuffle`), tuyệt đối không chạy trực tiếp trên thứ tự đầu vào (các bộ test phản ví dụ trên Luogu `P1742` và CF sẽ đẩy độ phức tạp lên $`O(n^3)`$ nếu không xáo trộn).

---

## 7. Danh Sách Bài Tập Tuyển Chọn (Đã Xác Minh Chưa Giải Cho `Raiden_Shougun`)

Tất cả mã bài Codeforces dưới đây đều đã được kiểm tra chéo với `solved_problem_ids` trong `data/cf_profile.json` (không trùng lặp).

| Cấp độ | Nền tảng & Mã bài | Rating / Độ khó | Biến thể / Kỹ thuật con kiểm tra | Nguồn sơ cấp & Kiểm chứng |
| --- | --- | --- | --- | --- |
| Nền tảng | [CF 257C — View Angle](https://codeforces.com/problemset/problem/257/C) | CF 1600 | Sắp xếp góc cực, tìm khe góc lớn nhất theo vòng tròn | Codeforces Problemset (`geometry`, `sortings`) |
| Nền tảng | [Luogu P2742 — 【模板】二维凸包 (Fencing the Cows)](https://www.luogu.com.cn/problem/P2742) | Luogu 普及+/提高 (~CF 1600) | Bao lồi Andrew's Monotone Chain & chu vi | OI Wiki Convex Hull & Luogu Template |
| Nền tảng | [CF 613A — Peter and Snow Blower](https://codeforces.com/problemset/problem/613/A) | CF 1800 | Khoảng cách từ điểm đến đoạn thẳng, cực trị đa giác quanh tâm quay | Codeforces Problemset (`geometry`, `binary search`) |
| Mục tiêu chính | [CF 552D — Vanya and Triangles](https://codeforces.com/problemset/problem/552/D) | CF 1900 | Đếm bộ điểm thẳng hàng, chuẩn hóa vector hướng chính xác qua GCD | Codeforces Problemset (`geometry`, `combinatorics`) |
| Mục tiêu chính | [CF 600D — Area of Two Circles' Intersection](https://codeforces.com/problemset/problem/600/D) | CF 2000 | Giao hai đường tròn, độ chính xác `long double` & kẹp miền `acos` | Codeforces Problemset (`geometry`) |
| Mục tiêu chính | [Luogu P1452 — 【模板】旋转卡壳 (Beauty Contest G)](https://www.luogu.com.cn/problem/P1452) | Luogu 提高+/省选− (~CF 1900) | Cặp thước kẹp xoay tìm đường kính bao lồi (bình phương khoảng cách nguyên chính xác) | OI Wiki Rotating Calipers & Luogu Template |
| Mục tiêu chính | [Luogu P1742 — 最小圆覆盖](https://www.luogu.com.cn/problem/P1742) | Luogu 提高+/省选− (~CF 1900) | Đường tròn bao nhỏ nhất tăng dần ngẫu nhiên (thuật toán Welzl) | OI Wiki MEC & Gu Yan (2008) |
| Mục tiêu chính | [Luogu P4196 — 【模板】半平面交 ([CQOI2006] 凸多边形)](https://www.luogu.com.cn/problem/P4196) | Luogu 提高+/省选− (~CF 2000) | Giao nửa mặt phẳng S&I $`O(n \log n)`$ & diện tích đa giác | Zhu Zeyuan (2006) & OI Wiki Half-Plane |
| Nâng cao / Olympiad | [CF 166B — Polygons](https://codeforces.com/problemset/problem/166/B) | CF 2100 | Kiểm tra điểm nằm hẳn trong đa giác lồi (tìm kiếm nhị phân quạt $`O(\log n)`$ hoặc gộp bao lồi) | Codeforces Problemset (`geometry`, `sortings`) |
| Nâng cao / Olympiad | [CF 1059D — Nature Reserve](https://codeforces.com/problemset/problem/1059/D) | CF 2200 | Tìm kiếm nhị phân theo tham số bán kính đường tròn tiếp xúc + giao các đoạn 1D | Cheng Pengqi (2008) & Codeforces Problemset |
| Nâng cao / Olympiad | [CF 598C — Nearest vectors](https://codeforces.com/problemset/problem/598/C) | CF 2300 | Sắp xếp góc cực chính xác `__int128` & so sánh góc không dùng số thực | Codeforces Problemset (`geometry`, `sortings`) |
| Nâng cao / Olympiad | [Luogu P3187 — [HNOI2007] 最小矩形覆盖](https://www.luogu.com.cn/problem/P3187) | Luogu 省选/NOI− (~CF 2300) | Cặp thước kẹp xoay với 3 con trỏ đơn điệu (trên/trái/phải) + tái tạo tọa độ đỉnh | OI Wiki Rotating Calipers & Luogu |
| Nâng cao / Olympiad | [Luogu P4557 — [JSOI2018] 战争](https://www.luogu.com.cn/problem/P4557) | Luogu 省选/NOI− (~CF 2400) | Hiệu Minkowski $`A \oplus (-B)`$ + truy vấn kiểm tra điểm trong bao lồi $`O(\log n)`$ | OI Wiki Minkowski Sum & Luogu |
| Nâng cao / Olympiad | [CF 1284E — New Year and Castle Construction](https://codeforces.com/problemset/problem/1284/E) | CF 2500 | Quét góc + hai con trỏ quanh từng điểm gốc để đếm tứ giác bao điểm | Codeforces Problemset (`geometry`, `combinatorics`, `two pointers`) |
| Nâng cao / Olympiad | [CF 1195F — Geometers Anonymous Club](https://codeforces.com/problemset/problem/1195/F) | CF 2500 | Đếm hướng cạnh phân biệt của tổng Minkowski + cây Fenwick ngoại tuyến đếm giá trị phân biệt trên đoạn | Codeforces Problemset (`geometry`, `data structures`) |
| Nâng cao / Olympiad | [CF 87E — Mogohu-Rea Idol](https://codeforces.com/problemset/problem/87/E) | CF 2600 | Tổng Minkowski 3 đa giác $`A \oplus B \oplus C`$ phóng đại hệ số $`3`$ + kiểm tra thuộc miền $`O(\log n)`$ | CP-Algorithms Minkowski Sum & Codeforces |
| Nâng cao / Olympiad | [CF 70D — Professor's task](https://codeforces.com/problemset/problem/70/D) | CF 2700 | Bao lồi động trực tuyến bằng hai cấu trúc `std::map` cho bao trên/dưới | Lin Li (2021) & Codeforces Problemset |
| Nâng cao / Olympiad | [QOJ #6517 — Computational Geometry](https://qoj.ac/problem/6517) | QOJ / Universal Cup Stage 18 (~CF 2300–2500) | Đa giác lồi và tối ưu hình học cấp độ ICPC khu vực | QOJ (1st Universal Cup, Stage 18: Shenzhen) |
| Nâng cao / Olympiad | [QOJ #4817 — Half Plane](https://qoj.ac/problem/4817) | QOJ / Petrozavodsk Summer 2022 (~CF 2500–2700) | Giao nửa mặt phẳng nâng cao & tính đối ngẫu hình học | QOJ (Petrozavodsk Summer 2022 Day 3) |
