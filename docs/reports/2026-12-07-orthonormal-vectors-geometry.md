# Vector Trực Chuẩn & Ý Nghĩa Hình Học: Trực Giác Hình Ảnh, Đại Số Tuyến Tính Chặt Chẽ và Hình Học Thi Đấu (`C++23`)

> **Hồ sơ mục tiêu:** `Raiden_Shougun` (Codeforces Rating `1764`, Expert; Khoảng luyện tập khuyến nghị: `1800–2000`; Ngôn ngữ ưu tiên: `C++23`)
> **Ghi chú nghiên cứu gốc:** [orthonormal-vectors-geometry.md](../research/orthonormal-vectors-geometry.md)
> **Thứ tự ưu tiên nguồn:** OI Wiki -> Luận văn Đội tuyển Quốc gia Trung Quốc (国家集训队论文) -> Codeforces / Luogu / QOJ -> Đối chiếu chéo CP-Algorithms

---

## 1. Bối Cảnh Tổng Quan & Cá Nhân Hóa

### Tại Sao Chủ Đề Này Quan Trọng Ngay Lúc Này Với `Raiden_Shougun`

Quỹ đạo thi đấu gần đây của bạn cho thấy đà tăng trưởng nhanh và bền vững: năm vòng thi dương liên tiếp (+155, +118, +100, +35, +116) đã đưa bạn lên thẳng mức **1764 (Expert)**, với các bài đã giải đạt tới ngưỡng **2200–3000** ở các thẻ `math`, `greedy`, `constructive algorithms` và `divide and conquer`. Tuy nhiên, hồ sơ của bạn bộc lộ hai khoảng trống mang lại đòn bẩy rất lớn ở ngưỡng **1800–2200** cũng như trong các kỳ thi ICPC/OI:

1. **Đòn bẩy hình học chưa khai thác trên nền tảng toán học mạnh:** Bạn đã giải **25 bài `math`** và **18 bài `constructive algorithms`**, nhưng hình học tính toán (cả hệ tọa độ 2D lẫn hình học vector 3D) hiện vẫn còn rất ít trong lịch sử bài giải, bên cạnh thẻ `implementation` (3 bài đã giải, rating tối đa 1000). Làm chủ **vector trực chuẩn** giúp bắc cầu trực tiếp thế mạnh đại số của bạn sang hình học: thay vì phải ghi nhớ những phép xét trường hợp lượng giác dễ sai sót, bạn quy bài toán hình học về các tích vô hướng gọn gàng và hệ tọa độ cứng.
2. **Đánh trúng trực diện nguyên nhân lỗi phổ biến nhất (`WRONG_ANSWER`):** Trong 126 lượt nộp bài gần nhất, **52 trên 65 kết quả không AC (80%) là `WRONG_ANSWER`** (so với chỉ 4 `TIME_LIMIT_EXCEEDED` và 4 `RUNTIME_ERROR`). Trong hình học tính toán, `WRONG_ANSWER` hầu như luôn xuất phát từ ba nguồn có thể phòng tránh:
   - Xét trường hợp góc lượng giác (nhập nhằng góc phần tư của `acos`/`asin` và lỗi miền xác định ngoài $`[-1, 1]`$),
   - Trôi sai số và hiện tượng triệt tiêu thảm khốc khi chuẩn hóa hoặc trực giao hóa các vector gần cộng tuyến bằng kiểu `double` 64-bit,
   - Các trường hợp biên suy biến (chia cho chuẩn bằng không, quên kẹp hình chiếu lên đoạn thẳng so với đường thẳng, hoặc chọn trục phụ trợ song song trong không gian 3D).

Vector trực chuẩn loại bỏ hoàn toàn việc xét trường hợp lượng giác ngay từ cách dựng. Xuyên suốt báo cáo này, mọi định lý đều đi kèm **sơ đồ hình học** lưu tại `docs/images/orthonormal-vectors-geometry/`, và mọi mẫu cài đặt đều viết theo chuẩn **`C++23`** hiện đại sử dụng `long double` cùng các ràng buộc bất biến tường minh nhằm triệt tiêu `WRONG_ANSWER`.

---

## 2. Trực Giác Từng Bước & Hướng Dẫn Hình Ảnh

Về bản chất, một **hệ vector trực chuẩn** $`\{\mathbf{q}_1, \mathbf{q}_2, \dots, \mathbf{q}_k\} \subset \mathbb{R}^n`$ là hình thức toán học hóa của một **lưới đo lường hoàn hảo, không biến dạng**. Nó áp đặt đúng hai quy tắc hình học:

1. **Độ dài đơn vị (Thước đo chuẩn hóa):** Mọi vector đều có độ dài bằng $`1`$ ($`\lVert \mathbf{q}_i \rVert = 1`$), nghĩa là ngọn của chúng nằm trên đường tròn đơn vị $`S^1`$ trong 2D hoặc mặt cầu đơn vị $`S^2`$ trong 3D.
2. **Vuông góc đôi một (Không nhiễu chéo):** Mọi cặp vector phân biệt đều hợp với nhau một góc đúng $`90^\circ`$ ($`\mathbf{q}_i \cdot \mathbf{q}_j = 0`$ với mọi $`i \neq j`$). Di chuyển dọc theo trục $`\mathbf{q}_1`$ hoàn toàn không tạo ra độ dịch chuyển nào theo trục $`\mathbf{q}_2`$.

### Hình Minh Họa 1: Hình Vuông Đơn Vị Cứng (2D) và Hình Lập Phương Đơn Vị (3D)

![Hình 1: Ý nghĩa hình học của cơ sở trực chuẩn trong 2D và 3D](../images/orthonormal-vectors-geometry/fig1-orthonormal-basis-2d-3d.svg)

Quan sát **Hình 1** ở trên:

- **Trong 2D (Khung trái):** Xoay cơ sở chính tắc $`(\mathbf{e}_1, \mathbf{e}_2)`$ một góc $`\theta`$ bất kỳ tạo ra một cặp trực chuẩn mới $`\mathbf{q}_1 = (\cos\theta, \sin\theta)^T`$ và $`\mathbf{q}_2 = (-\sin\theta, \cos\theta)^T`$. Cả hai đầu mút đều nằm trên đường tròn đơn vị nét đứt ($`r = 1`$), góc giữa chúng là góc vuông cứng $`90^\circ`$, và ô tô màu mà chúng sinh ra là một **hình vuông đơn vị** diện tích $`1`$. Ngược lại, một cơ sở không trực chuẩn (xiên) lát không gian thành các hình bình hành nghiêng, nơi các tọa độ can nhiễu lẫn nhau.
- **Trong 3D (Khung phải):** Ba vector đơn vị đôi một vuông góc $`(\mathbf{q}_1, \mathbf{q}_2, \mathbf{q}_3)`$ nằm trên mặt cầu đơn vị và tạo thành ba cạnh của một **hình lập phương đơn vị** có thể tích $`\lvert \det Q \rvert = 1`$. Trong một hệ tọa độ thuận ($`\mathbf{q}_1 \times \mathbf{q}_2 = \mathbf{q}_3`$), ta có $`\det Q = +1`$.

### Hình Minh Họa 2: Tích Vô Hướng Như Hình Chiếu Vuông Góc Có Dấu & Phép Chiếu Điểm Gần Nhất

Tại sao giới lập trình thi đấu lại ưa chuộng cơ sở trực chuẩn? Bởi vì **đo tọa độ không hề cần nghịch đảo ma trận**.

![Hình 2: Phép chiếu trực giao, phân tích tọa độ độc lập và đẳng thức Parseval](../images/orthonormal-vectors-geometry/fig2-orthogonal-projection-coordinates.svg)

Quan sát **Hình 2** ở trên:

- **Khung trái (Phân tích tọa độ 2D):** Cho một vector $`\mathbf{x}`$ bất kỳ và một cơ sở trực chuẩn $`(\mathbf{q}_1, \mathbf{q}_2)`$, hãy hạ các đường vuông góc từ ngọn của $`\mathbf{x}`$ xuống hai đường trục. Độ dài có dấu của hình chiếu dọc theo $`\mathbf{q}_1`$ chính là $`c_1 = \mathbf{q}_1^T \mathbf{x}`$, và dọc theo $`\mathbf{q}_2`$ là $`c_2 = \mathbf{q}_2^T \mathbf{x}`$. Vì hai trục vuông góc nhau, $`\mathbf{x}`$ đóng vai trò cạnh huyền của một tam giác vuông, lập tức cho ta đẳng thức năng lượng Pythagoras / Parseval: $`\lVert \mathbf{x} \rVert^2 = c_1^2 + c_2^2`$.
- **Khung phải (Phép chiếu lên không gian con & Xấp xỉ tốt nhất):** Giả sử $`\mathbf{x} \in \mathbb{R}^3`$ nằm lơ lửng phía trên một mặt phẳng 2D $`W = \mathrm{span}(\mathbf{q}_1, \mathbf{q}_2)`$. Cộng hai hình chiếu độc lập lại cho ta chân đường vuông góc $`\mathbf{p} = (\mathbf{q}_1^T \mathbf{x})\mathbf{q}_1 + (\mathbf{q}_2^T \mathbf{x})\mathbf{q}_2 = Q Q^T \mathbf{x}`$. Mũi tên thẳng đứng còn lại $`\mathbf{r} = \mathbf{x} - \mathbf{p}`$ vuông góc tuyệt đối với toàn bộ mặt phẳng $`W`$, chứng minh một cách trực quan rằng $`\mathbf{p}`$ là **điểm gần nhất duy nhất** trong $`W`$ đến $`\mathbf{x}`$ (cốt lõi hình học của phương pháp bình phương tối thiểu và khoảng cách từ điểm đến mặt phẳng).

### Hình Minh Họa 3: Biến Mọi Cơ Sở Xiên Thành Hệ Trực Chuẩn (Gram–Schmidt)

Trong thi đấu, các vector đầu vào (như hai cạnh của một tam giác 3D hoặc một tập vector cơ sở trong $`\mathbb{R}^m`$) hiếm khi vuông góc hoặc có độ dài đơn vị sẵn. **Quá trình trực giao hóa Gram–Schmidt** chỉnh sửa một cơ sở xiên lần lượt từng vector một.

![Hình 3: Minh họa hình học 3 bước của quá trình trực giao hóa Gram-Schmidt](../images/orthonormal-vectors-geometry/fig3-gram-schmidt-process.svg)

Theo dõi ba khung hình trong **Hình 3**:

1. **Bước 1 (Đầu vào xiên):** Bắt đầu với hai vector độc lập tuyến tính $`\mathbf{v}_1, \mathbf{v}_2`$ hợp với nhau một góc nhọn $`\theta \neq 90^\circ`$ và có độ dài tùy ý.
2. **Bước 2 (Chuẩn hóa & Tách thành phần song song):** Co giãn $`\mathbf{v}_1`$ lên đường tròn đơn vị để được $`\mathbf{q}_1 = \mathbf{v}_1 / \lVert \mathbf{v}_1 \rVert`$. Sau đó chiếu trực giao $`\mathbf{v}_2`$ lên $`\mathbf{q}_1`$ nhằm tách riêng phần hình chiếu song song không mong muốn $`\mathrm{proj}_{\mathbf{q}_1}(\mathbf{v}_2) = (\mathbf{q}_1^T \mathbf{v}_2)\mathbf{q}_1`$.
3. **Bước 3 (Trừ hình chiếu & Chuẩn hóa phần dư):** Lấy $`\mathbf{v}_2`$ trừ đi phần hình chiếu song song đó: vector còn lại $`\mathbf{u}_2 = \mathbf{v}_2 - (\mathbf{q}_1^T \mathbf{v}_2)\mathbf{q}_1`$ chắc chắn vuông góc với $`\mathbf{q}_1`$. Chuẩn hóa $`\mathbf{q}_2 = \mathbf{u}_2 / \lVert \mathbf{u}_2 \rVert`$ hoàn tất cặp vector trực chuẩn trên đường tròn đơn vị.

### Hình Minh Họa 4: Ma Trận Trực Giao Như Phép Biến Đổi Cứng (Phép Quay So Với Phép Phản Xạ)

Ghép $`n`$ vector cột trực chuẩn vào một ma trận vuông $`Q = [\mathbf{q}_1 \;\dots\; \mathbf{q}_n]`$. Nhân một hình với $`Q`$ tạo ra tác động hình học gì?

![Hình 4: Ma trận trực giao như một phép đẳng cự cứng — phép quay thuần túy so với phép phản xạ Householder](../images/orthonormal-vectors-geometry/fig4-orthogonal-matrix-isometry.svg)

Quan sát **Hình 4** ở trên:

- **Tam giác gốc (Khung 1):** Hai vector $`\mathbf{x}, \mathbf{y}`$ kẹp giữa một góc $`\alpha`$ với chiều dương ngược chiều kim đồng hồ.
- **Phép quay thuần túy (Khung 2, $`\det Q = +1`$):** Nhân với $`Q \in SO(n)`$ xoay toàn bộ mặt phẳng như một vật rắn. Độ dài $`\lVert Q\mathbf{x} \rVert = \lVert \mathbf{x} \rVert`$, góc $`\alpha`$, diện tích và chiều ngược kim đồng hồ đều giữ nguyên vẹn.
- **Phép phản xạ Householder (Khung 3, $`\det H = -1`$):** Nhân với $`H = I - 2\mathbf{u}\mathbf{u}^T`$ (với $`\lVert \mathbf{u} \rVert = 1`$) phản xạ mọi vector qua siêu phẳng gương $`\mathbf{u}^\perp`$. Độ dài và góc $`\alpha`$ vẫn bảo toàn tuyệt đối, nhưng hướng của tam giác bị lật từ ngược chiều sang cùng chiều kim đồng hồ.

### Gợi Ý Từng Bước Mô Hình Hóa: Quy Bài Toán Mặt Phẳng 3D Về 2D

Giả sử một bài thi (mô phỏng theo **QOJ 11602 — Flat Earth** và **高亦陶, 2008**) cho một mặt phẳng 3D bất kỳ $`\Pi: ax + by + cz + d = 0`$ cùng $`N`$ điểm 3D (hoặc mặt cầu/đa giác) cần chiếu lên $`\Pi`$ rồi tính khoảng cách 2D, bao lồi hoặc diện tích ngay trên $`\Pi`$. Trước khi lao vào góc Euler hay lượng giác cầu, hãy đi qua các gợi ý từng bước sau:

- **Gợi ý 1 (Nhận xét về vector pháp tuyến):** Các hệ số $`(a, b, c)`$ đã cho sẵn một vector vuông góc với $`\Pi`$. Nếu bạn chuẩn hóa nó thành $`\hat{\mathbf{n}} = \frac{(a, b, c)}{\sqrt{a^2 + b^2 + c^2}}`$, thì phép tích vô hướng đơn lẻ $`(P - P_0) \cdot \hat{\mathbf{n}}`$ tính ra đại lượng nào với một điểm $`P_0 \in \Pi`$ bất kỳ?
  - *Đáp án:* Nó tính **độ cao vuông góc có dấu** $`h`$ của $`P`$ so với mặt phẳng $`\Pi`$. Lấy $`P`$ trừ đi $`h\hat{\mathbf{n}}`$ lập tức hạ thẳng $`P`$ xuống hình chiếu trực giao $`P' \in \Pi`$.
- **Gợi ý 2 (Hệ tọa độ nằm trong mặt phẳng):** Lúc này mọi điểm chiếu $`P'`$ đều nằm trên $`\Pi`$, nhưng chúng vẫn mang tọa độ 3D $`(x', y', z')`$. Làm sao gán cho mỗi điểm một cặp tọa độ 2D $`(u, v)`$ mà không làm méo bất kỳ khoảng cách hay góc nào?
  - *Đáp án:* Chọn **hai vector đơn vị vuông góc nhau bất kỳ** $`\hat{\mathbf{u}}, \hat{\mathbf{v}}`$ nằm trong $`\Pi`$ (sao cho $`\hat{\mathbf{u}} \cdot \hat{\mathbf{n}} = \hat{\mathbf{v}} \cdot \hat{\mathbf{n}} = \hat{\mathbf{u}} \cdot \hat{\mathbf{v}} = 0`$). Khi ghép lại, $`(\hat{\mathbf{u}}, \hat{\mathbf{v}}, \hat{\mathbf{n}})`$ tạo thành một hệ quy chiếu trực chuẩn 3D.
- **Gợi ý 3 (Cơ chế hoàn chỉnh):** Ánh xạ mọi điểm 3D $`P`$ theo công thức $`(u, v) = ((P - P_0) \cdot \hat{\mathbf{u}},\; (P - P_0) \cdot \hat{\mathbf{v}})`$. Vì $`Q = [\hat{\mathbf{u}} \;\; \hat{\mathbf{v}} \;\; \hat{\mathbf{n}}]`$ là một ma trận trực giao, phép đổi tọa độ này là một **phép đẳng cự**. Giờ bạn có thể chạy trực tiếp mọi thuật toán 2D chuẩn (bao lồi, thước kẹp xoay, giao đường tròn) trên $`(u, v)`$, và nếu cần, nâng bất kỳ đáp án 2D $`(u^*, v^*)`$ nào ngược về 3D qua $`P_0 + u^*\hat{\mathbf{u}} + v^*\hat{\mathbf{v}}`$.

---

## 3. Lý Thuyết Chính Quy & Chứng Minh

Mọi định nghĩa và định lý dưới đây tổng hợp từ **OI Wiki** (`geometry/vector`, `geometry/2d`, `geometry/3d`, `math/linear-algebra/linear-space`, `math/linear-algebra/basis`) kết hợp với những phân tích cấu trúc từ các luận văn Đội tuyển Quốc gia Trung Quốc (**高亦陶 2008**, **杨乾澜 2018**, **王展鹏 2020**, **常瑞年 2022**).

### 3.1 Tích Vô Hướng, Tính Trực Giao và Độc Lập Tuyến Tính

Trong không gian Euclid $`\mathbb{R}^n`$ trang bị tích vô hướng chuẩn $`\langle \mathbf{a}, \mathbf{b} \rangle = \mathbf{a} \cdot \mathbf{b} = \sum_{t=1}^{n} a_t b_t`$ và chuẩn $`\lVert \mathbf{a} \rVert = \sqrt{\mathbf{a} \cdot \mathbf{a}}`$, một tập vector $`S = \{\mathbf{q}_1, \dots, \mathbf{q}_k\} \subset \mathbb{R}^n`$ là **trực chuẩn** khi và chỉ khi:

```math
\mathbf{q}_i \cdot \mathbf{q}_j = \delta_{ij} = \begin{cases} 1, & i = j, \\ 0, & i \neq j. \end{cases}
```

**Định lý 1 (Tự động độc lập tuyến tính).** Mọi hệ vector trực chuẩn $`\{\mathbf{q}_1, \dots, \mathbf{q}_k\} \subset \mathbb{R}^n`$ đều độc lập tuyến tính. Hệ quả là $`k \le n`$, và khi $`k = n`$, $`\{\mathbf{q}_1, \dots, \mathbf{q}_n\}`$ là một cơ sở của $`\mathbb{R}^n`$ (một **cơ sở trực chuẩn**).

**Chứng minh.** Giả sử tồn tại các vô hướng $`c_1, \dots, c_k \in \mathbb{R}`$ sao cho:

```math
\sum_{i=1}^{k} c_i \mathbf{q}_i = \mathbf{0}
```

Với bất kỳ chỉ số cố định $`j \in \{1, \dots, k\}`$, lấy tích vô hướng hai vế với $`\mathbf{q}_j`$. Nhờ tính song tuyến tính của tích vô hướng và tính chất Kronecker delta:

```math
0 = \mathbf{0} \cdot \mathbf{q}_j = \left(\sum_{i=1}^{k} c_i \mathbf{q}_i\right) \cdot \mathbf{q}_j = \sum_{i=1}^{k} c_i (\mathbf{q}_i \cdot \mathbf{q}_j) = \sum_{i=1}^{k} c_i \delta_{ij} = c_j
```

Do đó $`c_j = 0`$ với mọi $`j`$, suy ra tính độc lập tuyến tính. Vì $`\dim(\mathbb{R}^n) = n`$, bất kỳ $`n`$ vector độc lập tuyến tính nào cũng sinh ra $`\mathbb{R}^n`$ và tạo thành một cơ sở. $`\blacksquare`$

### 3.2 Khai Triển Tọa Độ, Đẳng Thức Parseval và Bất Đẳng Thức Bessel

**Định lý 2 (Khai triển tọa độ trực chuẩn & Đẳng thức Parseval).** Cho $`\{\mathbf{q}_1, \dots, \mathbf{q}_n\}`$ là một cơ sở trực chuẩn của $`\mathbb{R}^n`$. Khi đó với mọi $`\mathbf{v} \in \mathbb{R}^n`$:

```math
\mathbf{v} = \sum_{i=1}^{n} (\mathbf{v} \cdot \mathbf{q}_i)\,\mathbf{q}_i, \qquad \lVert \mathbf{v} \rVert^2 = \sum_{i=1}^{n} (\mathbf{v} \cdot \mathbf{q}_i)^2
```

**Chứng minh.** Vì $`\{\mathbf{q}_1, \dots, \mathbf{q}_n\}`$ là cơ sở, $`\mathbf{v} = \sum_{i=1}^{n} c_i \mathbf{q}_i`$ với bộ vô hướng $`c_i`$ duy nhất. Lấy tích vô hướng với $`\mathbf{q}_j`$ thu được $`\mathbf{v} \cdot \mathbf{q}_j = \sum_{i=1}^{n} c_i \delta_{ij} = c_j`$. Với bình phương chuẩn, khai triển $`\mathbf{v} \cdot \mathbf{v}`$:

```math
\lVert \mathbf{v} \rVert^2 = \left(\sum_{i=1}^{n} c_i \mathbf{q}_i\right) \cdot \left(\sum_{j=1}^{n} c_j \mathbf{q}_j\right) = \sum_{i=1}^{n} \sum_{j=1}^{n} c_i c_j \delta_{ij} = \sum_{i=1}^{n} c_i^2 = \sum_{i=1}^{n} (\mathbf{v} \cdot \mathbf{q}_i)^2
```

Khi chỉ có $`k < n`$ vector trực chuẩn, bổ sung chúng thành một cơ sở trực chuẩn của $`\mathbb{R}^n`$ rồi bỏ đi các số hạng đuôi không âm $`\sum_{i=k+1}^{n} c_i^2 \ge 0`$ lập tức cho ta **bất đẳng thức Bessel**:

```math
\sum_{i=1}^{k} (\mathbf{v} \cdot \mathbf{q}_i)^2 \le \lVert \mathbf{v} \rVert^2
```

với hiệu số chính xác bằng bình phương chuẩn của phần dư $`\lVert \mathbf{v} - \sum_{i=1}^{k} (\mathbf{v} \cdot \mathbf{q}_i)\mathbf{q}_i \rVert^2`$. $`\blacksquare`$

### 3.3 Định Lý Phép Chiếu Trực Giao (Xấp Xỉ Tốt Nhất)

Xét $`W = \mathrm{span}(\mathbf{q}_1, \dots, \mathbf{q}_k) \subseteq \mathbb{R}^n`$, trong đó $`Q = [\mathbf{q}_1 \;\dots\; \mathbf{q}_k] \in \mathbb{R}^{n \times k}`$ có các cột trực chuẩn ($`Q^T Q = I_k`$). Định nghĩa toán tử chiếu $`P = Q Q^T \in \mathbb{R}^{n \times n}`$, sao cho:

```math
\mathrm{proj}_W(\mathbf{v}) = P\mathbf{v} = Q(Q^T \mathbf{v}) = \sum_{i=1}^{k} (\mathbf{v} \cdot \mathbf{q}_i)\,\mathbf{q}_i
```

**Định lý 3 (Phép chiếu trực giao & Xấp xỉ tốt nhất).**
1. $`P`$ đối xứng ($`P^T = P`$) và lũy đẳng ($`P^2 = P`$).
2. Vector phần dư $`\mathbf{r} = \mathbf{v} - P\mathbf{v}`$ thỏa mãn $`\mathbf{r} \perp W`$.
3. $`P\mathbf{v}`$ là vector duy nhất thuộc $`W`$ tối tiểu hóa khoảng cách Euclid $`\lVert \mathbf{v} - \mathbf{w} \rVert`$ trên mọi $`\mathbf{w} \in W`$.

**Chứng minh.**
1. $`P^T = (Q Q^T)^T = Q Q^T = P`$, và $`P^2 = Q (Q^T Q) Q^T = Q I_k Q^T = Q Q^T = P`$.
2. Với mọi vector cơ sở $`\mathbf{q}_j`$ của $`W`$, ta có $`Q^T \mathbf{r} = Q^T(\mathbf{v} - Q Q^T \mathbf{v}) = Q^T \mathbf{v} - (Q^T Q) Q^T \mathbf{v} = \mathbf{0}`$. Vậy $`\mathbf{r} \cdot \mathbf{q}_j = 0`$ với mọi $`j`$, suy ra $`\mathbf{r} \cdot \mathbf{w} = 0`$ với mọi $`\mathbf{w} \in W`$.
3. Với mọi $`\mathbf{w} \in W`$, nhận thấy $`P\mathbf{v} - \mathbf{w} \in W`$, nên $`\mathbf{r} = \mathbf{v} - P\mathbf{v}`$ trực giao với $`P\mathbf{v} - \mathbf{w}`$. Theo định lý Pythagoras:

```math
\lVert \mathbf{v} - \mathbf{w} \rVert^2 = \lVert (\mathbf{v} - P\mathbf{v}) + (P\mathbf{v} - \mathbf{w}) \rVert^2 = \lVert \mathbf{v} - P\mathbf{v} \rVert^2 + \lVert P\mathbf{v} - \mathbf{w} \rVert^2 \ge \lVert \mathbf{v} - P\mathbf{v} \rVert^2
```

Dấu bằng xảy ra khi và chỉ khi $`\lVert P\mathbf{v} - \mathbf{w} \rVert = 0 \iff \mathbf{w} = P\mathbf{v}`$. $`\blacksquare`$

### 3.4 Ma Trận Trực Giao, Phép Đẳng Cự và Thể Tích Có Dấu

Như được tổng hợp trong **常瑞年 (2022)** và **王展鹏 (2020)**, một ma trận vuông $`Q \in \mathbb{R}^{n \times n}`$ gọi là **ma trận trực giao** ($`Q \in O(n)`$) nếu các cột của nó tạo thành một cơ sở trực chuẩn của $`\mathbb{R}^n`$, tương đương với $`Q^T Q = I_n`$ (suy ra $`Q^{-1} = Q^T`$ và $`Q Q^T = I_n`$, nên các hàng của nó cũng trực chuẩn).

**Định lý 4 (Đặc trưng phép đẳng cự & Định hướng theo định thức).** Với $`Q \in \mathbb{R}^{n \times n}`$:
1. $`Q^T Q = I_n \iff (Q\mathbf{x}) \cdot (Q\mathbf{y}) = \mathbf{x} \cdot \mathbf{y}`$ với mọi $`\mathbf{x}, \mathbf{y} \in \mathbb{R}^n \iff \lVert Q\mathbf{x} \rVert = \lVert \mathbf{x} \rVert`$ với mọi $`\mathbf{x} \in \mathbb{R}^n`$.
2. Nếu $`Q \in O(n)`$, thì $`\det Q \in \{+1, -1\}`$.

**Chứng minh.**
1. ($`\Rightarrow`$) $`(Q\mathbf{x}) \cdot (Q\mathbf{y}) = \mathbf{x}^T Q^T Q \mathbf{y} = \mathbf{x}^T I_n \mathbf{y} = \mathbf{x} \cdot \mathbf{y}`$. Cho $`\mathbf{y} = \mathbf{x}`$ thu được $`\lVert Q\mathbf{x} \rVert = \lVert \mathbf{x} \rVert`$.
   ($`\Leftarrow`$) Từ tính bảo toàn chuẩn và **đẳng thức phân cực**, với mọi $`\mathbf{x}, \mathbf{y}`$:

```math
(Q\mathbf{x}) \cdot (Q\mathbf{y}) = \frac{1}{4}\left(\lVert Q(\mathbf{x} + \mathbf{y}) \rVert^2 - \lVert Q(\mathbf{x} - \mathbf{y}) \rVert^2\right) = \frac{1}{4}\left(\lVert \mathbf{x} + \mathbf{y} \rVert^2 - \lVert \mathbf{x} - \mathbf{y} \rVert^2\right) = \mathbf{x} \cdot \mathbf{y}
```

   Thay vào các vector cơ sở chính tắc $`\mathbf{e}_i, \mathbf{e}_j`$ thu được $`(Q^T Q)_{ij} = (Q\mathbf{e}_i) \cdot (Q\mathbf{e}_j) = \mathbf{e}_i \cdot \mathbf{e}_j = \delta_{ij}`$, suy ra $`Q^T Q = I_n`$.
2. Lấy định thức hai vế của $`Q^T Q = I_n`$ ta có $`(\det Q)^2 = \det(Q^T)\det(Q) = \det(I_n) = 1`$, nên $`\det Q = \pm 1`$. Theo **王展鹏 (2020)**, $`\lvert \det Q \rvert`$ là hệ số co giãn thể tích $`n`$ chiều của ánh xạ tuyến tính $`Q`$, nên mọi ma trận trực giao đều bảo toàn tuyệt đối thể tích: $`\det Q = +1`$ ($`SO(n)`$) bảo toàn hướng (phép quay thuần túy), trong khi $`\det Q = -1`$ đảo hướng (phép phản xạ hoặc phép quay đảo hướng). $`\blacksquare`$

### 3.5 Quá Trình Trực Giao Hóa Gram–Schmidt: Chứng Minh Quy Nạp & Độ Phức Tạp

Cho các vector độc lập tuyến tính $`\mathbf{a}_1, \dots, \mathbf{a}_k \in \mathbb{R}^n`$, định nghĩa tuần tự với $`i = 1, \dots, k`$:

```math
\mathbf{v}_i = \mathbf{a}_i - \sum_{j=1}^{i-1} (\mathbf{a}_i \cdot \mathbf{q}_j)\,\mathbf{q}_j, \qquad \mathbf{q}_i = \frac{\mathbf{v}_i}{\lVert \mathbf{v}_i \rVert}
```

**Định lý 5 (Tính đúng đắn & Bảo toàn bao tuyến tính).** Với mọi $`i \in \{1, \dots, k\}`$, ta có $`\mathbf{v}_i \neq \mathbf{0}`$, tập $`\{\mathbf{q}_1, \dots, \mathbf{q}_i\}`$ trực chuẩn, và $`\mathrm{span}(\mathbf{q}_1, \dots, \mathbf{q}_i) = \mathrm{span}(\mathbf{a}_1, \dots, \mathbf{a}_i)`$.

**Chứng minh (quy nạp theo $`i`$):**
- *Bước cơ sở ($`i = 1`$):* Vì $`\{\mathbf{a}_1\}`$ độc lập tuyến tính, $`\mathbf{v}_1 = \mathbf{a}_1 \neq \mathbf{0}`$, nên $`\mathbf{q}_1 = \mathbf{v}_1 / \lVert \mathbf{v}_1 \rVert`$ có chuẩn đơn vị và $`\mathrm{span}(\mathbf{q}_1) = \mathrm{span}(\mathbf{a}_1)`$.
- *Bước quy nạp:* Giả sử mệnh đề đúng đến $`i - 1`$. Nếu $`\mathbf{v}_i = \mathbf{0}`$, thì $`\mathbf{a}_i = \sum_{j=1}^{i-1} (\mathbf{a}_i \cdot \mathbf{q}_j)\mathbf{q}_j \in \mathrm{span}(\mathbf{q}_1, \dots, \mathbf{q}_{i-1}) = \mathrm{span}(\mathbf{a}_1, \dots, \mathbf{a}_{i-1})`$, mâu thuẫn với giả thiết độc lập tuyến tính của $`\{\mathbf{a}_1, \dots, \mathbf{a}_i\}`$. Do đó $`\mathbf{v}_i \neq \mathbf{0}`$ và $`\lVert \mathbf{q}_i \rVert = 1`$. Với mọi $`t < i`$:

```math
\mathbf{v}_i \cdot \mathbf{q}_t = \mathbf{a}_i \cdot \mathbf{q}_t - \sum_{j=1}^{i-1} (\mathbf{a}_i \cdot \mathbf{q}_j)\,\delta_{jt} = \mathbf{a}_i \cdot \mathbf{q}_t - \mathbf{a}_i \cdot \mathbf{q}_t = 0
```

  Suy ra $`\mathbf{q}_i \cdot \mathbf{q}_t = 0`$. Vì $`\mathbf{q}_i`$ là tổ hợp tuyến tính của $`\mathbf{a}_i`$ và $`\mathbf{q}_1, \dots, \mathbf{q}_{i-1}`$ (và ngược lại $`\mathbf{a}_i = \lVert \mathbf{v}_i \rVert \mathbf{q}_i + \sum_{j=1}^{i-1} (\mathbf{a}_i \cdot \mathbf{q}_j)\mathbf{q}_j`$), hai bao tuyến tính luôn trùng nhau. $`\blacksquare`$

- **Dạng phân rã QR:** Đặt $`R_{ji} = \mathbf{a}_i \cdot \mathbf{q}_j`$ với $`j < i`$, $`R_{ii} = \lVert \mathbf{v}_i \rVert > 0`$, và $`R_{ji} = 0`$ với $`j > i`$, ta thu được $`A = Q R`$, trong đó $`Q \in \mathbb{R}^{n \times k}`$ có các cột trực chuẩn và $`R \in \mathbb{R}^{k \times k}`$ là ma trận tam giác trên.
- **Độ phức tạp:** Bước $`i`$ thực hiện $`i - 1`$ phép tích vô hướng và cập nhật vector độ dài $`n`$, cộng thêm một phép tính chuẩn/chia. Tổng số phép toán dấu phẩy động là $`\sum_{i=1}^{k} O(n i) = O(n k^2)`$ thời gian và $`O(nk)`$ bộ nhớ.

### 3.6 Hệ Quy Chiếu Trực Chuẩn Cục Bộ 3D & Liên Kết Matroid Tuyến Tính

- **Phép đẳng cự giảm chiều 3D (高亦陶, 2008):** Cho bất kỳ vector pháp tuyến đơn vị $`\hat{\mathbf{n}} \in \mathbb{R}^3`$ của mặt phẳng $`\Pi`$ đi qua $`P_0`$, chọn một trục phụ trợ $`\mathbf{h}`$ không song song với $`\hat{\mathbf{n}}`$, đặt $`\hat{\mathbf{u}} = \frac{\mathbf{h} \times \hat{\mathbf{n}}}{\lVert \mathbf{h} \times \hat{\mathbf{n}} \rVert}`$ và $`\hat{\mathbf{v}} = \hat{\mathbf{n}} \times \hat{\mathbf{u}}`$. Theo tính chất của tích có hướng 3D, $`\hat{\mathbf{u}} \perp \hat{\mathbf{n}}`$, $`\hat{\mathbf{v}} \perp \hat{\mathbf{n}}`$, $`\hat{\mathbf{v}} \perp \hat{\mathbf{u}}`$, và $`\lVert \hat{\mathbf{v}} \rVert = \lVert \hat{\mathbf{n}} \rVert \lVert \hat{\mathbf{u}} \rVert \sin 90^\circ = 1`$. Do đó $`Q = [\hat{\mathbf{u}} \;\; \hat{\mathbf{v}} \;\; \hat{\mathbf{n}}] \in SO(3)`$ được dựng trong thời gian $`O(1)`$, và ánh xạ $`P \mapsto Q^T (P - P_0)`$ bảo toàn mọi khoảng cách Euclid và góc theo Định lý 4.
- **Chọn cơ sở trên Matroid tuyến tính (杨乾澜, 2018):** Khi các vector trong $`\mathbb{R}^m`$ mang trọng số và ta cần tìm một cơ sở chi phí nhỏ nhất (ví dụ **Luogu P3265**), các tập con độc lập tuyến tính của $`\mathbb{R}^m`$ lập thành một **matroid tuyến tính**. Sắp xếp các vector theo chi phí tăng dần và tham lam thêm một vector bất cứ khi nào phần dư trực giao $`\mathbf{v}_i`$ của nó (tính bằng Gram–Schmidt hoặc khử Gauss) thỏa mãn $`\lVert \mathbf{v}_i \rVert > \varepsilon`$ luôn được chứng minh là tối ưu.

---

## 4. Biến Thể, Mở Rộng & Tối Ưu Hằng Số

### 4.1 Gram–Schmidt Cổ Điển So Với Cải Tiến và Tái Trực Giao Hóa Hai Lượt (MGS2)

Trong số học chính xác tuyệt đối, Gram–Schmidt cổ điển (CGS) và Gram–Schmidt cải tiến (MGS) hoàn toàn giống nhau. Trong số học dấu phẩy động, chúng hành xử rất khác khi các vector đầu vào gần cộng tuyến (chỉ số điều kiện $`\kappa(A)`$ lớn):

- **Gram–Schmidt cổ điển (CGS):** Tính toàn bộ các tích vô hướng $`r_{ji} = \mathbf{a}_i \cdot \mathbf{q}_j`$ trên vector *gốc* $`\mathbf{a}_i`$, rồi trừ đi cùng lúc. Sai số làm tròn trong phép trừ không bao giờ được sửa lại, nên độ trực giao suy giảm xuống $`O(\varepsilon_{\text{mach}} \kappa(A)^2)`$.
- **Gram–Schmidt cải tiến (MGS):** Cập nhật trực tiếp phần dư đang xét ngay sau mỗi phép chiếu:

```math
\mathbf{v} \leftarrow \mathbf{v} - (\mathbf{v} \cdot \mathbf{q}_j)\,\mathbf{q}_j \quad \text{với } j = 1, \dots, i-1
```

  Mỗi phép tích vô hướng kế tiếp lập tức khử đi thành phần dọc theo $`\mathbf{q}_j`$ vừa bị phát sinh do làm tròn trước đó, cải thiện sai số trực giao lên $`O(\varepsilon_{\text{mach}} \kappa(A))`$ với cùng chi phí $`O(n k^2)`$.
- **MGS kèm tái trực giao hóa ("Hai lượt là đủ", MGS2):** Chạy vòng lặp chiếu qua $`j = 1, \dots, i-1`$ **hai lần** trước khi chuẩn hóa sẽ khôi phục độ trực giao về trọn vẹn độ chính xác máy $`O(\varepsilon_{\text{mach}})`$ ngay cả với đầu vào điều kiện cực xấu, chỉ tốn thêm hằng số $`2\times`$.

### 4.2 Phép Phản Xạ Householder (Trực Giao Vô Điều Kiện Trong $`O(n)`$ Mỗi Lần Áp Dụng)

Như minh họa ở **Hình 4 (Khung 3)**, với mọi vector đơn vị $`\mathbf{u} \in \mathbb{R}^n`$, **toán tử phản xạ Householder** là:

```math
H = I_n - 2\mathbf{u}\mathbf{u}^T
```

Nó thỏa mãn $`H^T = H`$, $`H^2 = I_n - 4\mathbf{u}\mathbf{u}^T + 4\mathbf{u}(\mathbf{u}^T \mathbf{u})\mathbf{u}^T = I_n`$, và $`\det H = -1`$. Lưu ý tối ưu hằng số quan trọng: **không bao giờ dựng tường minh ma trận** $`n \times n`$ của $`H`$. Áp dụng $`H`$ lên một vector $`\mathbf{x}`$ bất kỳ chỉ tốn thời gian $`O(n)`$:

```math
H\mathbf{x} = \mathbf{x} - 2(\mathbf{u} \cdot \mathbf{x})\,\mathbf{u}
```

Trong phân rã QR số học, các toán tử phản xạ Householder đảm bảo độ trực giao đạt $`O(\varepsilon_{\text{mach}})`$ độc lập với $`\kappa(A)`$.

### 4.3 Dựng Hệ Quy Chiếu 3D An Toàn Nhánh Trong $`O(1)`$

Một lỗi kinh điển khi thi đấu là gán cứng vector phụ trợ $`\mathbf{h} = (1, 0, 0)`$ khi dựng hệ tọa độ 3D từ pháp tuyến đơn vị $`\hat{\mathbf{n}}`$. Nếu $`\hat{\mathbf{n}} = (\pm 1, 0, 0)`$, thì $`\mathbf{h} \times \hat{\mathbf{n}} = \mathbf{0}`$, gây ra `NaN` khi chia!

**Cách khắc phục:** Chọn $`\mathbf{h} = (1, 0, 0)`$ nếu $`\lvert n_x \rvert < 0.9`$, ngược lại chọn $`\mathbf{h} = (0, 1, 0)`$. Vì $`\lVert \hat{\mathbf{n}} \rVert = 1`$, bất cứ khi nào $`\lvert n_x \rvert \ge 0.9`$ ta tự động có $`\lvert n_y \rvert \le \sqrt{1 - 0.81} \approx 0.436`$. Do đó ở cả hai nhánh:

```math
\lVert \mathbf{h} \times \hat{\mathbf{n}} \rVert = \sqrt{1 - (\mathbf{h} \cdot \hat{\mathbf{n}})^2} \ge \sqrt{1 - 0.9^2} \approx 0.4359
```

Mẫu số luôn được chặn dưới cách xa $`0`$ đồng đều mà không cần bất kỳ trường hợp ngoại lệ nào.

### 4.4 Hệ Trực Chuẩn Nguyên Phóng Tỉ Lệ (Không Sai Số Dấu Phẩy Động)

Bất cứ khi nào bài toán 2D chỉ sử dụng hệ trực chuẩn cố định xoay $`45^\circ`$ gồm $`\mathbf{q}_1 = \frac{1}{\sqrt{2}}(1, 1)`$, $`\mathbf{q}_2 = \frac{1}{\sqrt{2}}(1, -1)`$ (như **Codeforces 993A — Two Squares** hay phép biến đổi Manhattan sang Chebyshev), hãy **bỏ qua hệ số** $`1/\sqrt{2}`$ và làm việc với hệ tọa độ trực giao nguyên đã phóng tỉ lệ $`(u, v) = (x + y,\; x - y)`$. Mọi phép so sánh, hộp bao song song trục và đoạn chiếu của Định lý Trục Phân Tách đều giữ **chính xác 100% trên số nguyên 64-bit**.

### 4.5 Bảng Tổng Hợp Đánh Đổi Các Phương Pháp

| Kỹ thuật | Độ phức tạp thời gian | Sai số trực giao | Ứng dụng thi đấu tốt nhất |
| --- | --- | --- | --- |
| Hệ cạnh 2D $`(\hat{\mathbf{u}}, \hat{\mathbf{u}}^\perp)`$ | $`O(1)`$ mỗi cạnh | $`O(\varepsilon_{\text{mach}})`$ | Thước kẹp xoay (Luogu P3187), chiếu lên đoạn thẳng (CF 613A) |
| Hệ quy chiếu cục bộ 3D qua tích có hướng | $`O(1)`$ | $`O(\varepsilon_{\text{mach}})`$ | Chiếu mặt phẳng 3D (QOJ 11602, 高亦陶 2008), pháp tuyến bao lồi 3D (Luogu P4724) |
| Gram–Schmidt cổ điển (CGS) | $`O(n k^2)`$ | $`O(\varepsilon_{\text{mach}} \kappa(A)^2)`$ | Chỉ tham khảo lý thuyết; tránh dùng khi thi đấu |
| Gram–Schmidt cải tiến (MGS / MGS2) | $`O(n k^2)`$ | $`O(\varepsilon_{\text{mach}} \kappa(A))`$ / $`O(\varepsilon_{\text{mach}})`$ | Cơ sở trực chuẩn tổng quát trong $`\mathbb{R}^n`$ & kiểm tra hạng (Luogu P3265) |
| Phép phản xạ Householder ($`H\mathbf{x}`$) | $`O(n)`$ mỗi lần áp dụng | $`O(\varepsilon_{\text{mach}})`$ | Phân rã QR độ ổn định cao & hình học phản xạ |
| Hệ nguyên phóng tỉ lệ xoay $`45^\circ`$ | $`O(1)`$ | Chính xác ($`0`$) | Hình vuông xoay (CF 993A), kỹ thuật khoảng cách Manhattan/Chebyshev |

---

## 5. Cài Đặt Tham Khảo Chuẩn (`C++23`) & Rào Chắn Tránh Lỗi

### Thư Viện Hình Học Trực Chuẩn & Gram–Schmidt Sẵn Sàng Thi Đấu (`C++23`)

Đoạn mã `C++23` độc lập dưới đây sử dụng xuyên suốt kiểu `long double`, cung cấp hệ trục trực chuẩn 2D/3D, phép chiếu lên đường thẳng/đoạn thẳng, phép chiếu mặt phẳng 3D an toàn nhánh, Gram–Schmidt cải tiến hai lượt (`MGS2`) và phép phản xạ Householder $`O(n)`$, đi kèm bộ tự kiểm tra bất biến tất định.

```cpp
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstddef>
#include <iostream>
#include <numeric>
#include <optional>
#include <span>
#include <vector>

namespace ortho {

using ld = long double;
constexpr ld EPS = 1e-12L;

struct Vec2 {
    ld x = 0, y = 0;

    constexpr Vec2 operator+(const Vec2& o) const { return {x + o.x, y + o.y}; }
    constexpr Vec2 operator-(const Vec2& o) const { return {x - o.x, y - o.y}; }
    constexpr Vec2 operator*(ld s) const { return {x * s, y * s}; }
    constexpr Vec2 operator/(ld s) const { return {x / s, y / s}; }

    constexpr ld dot(const Vec2& o) const { return x * o.x + y * o.y; }
    constexpr ld cross(const Vec2& o) const { return x * o.y - y * o.x; }
    constexpr ld norm2() const { return dot(*this); }
    ld norm() const { return std::hypot(x, y); }

    // Xoay ngược chiều kim đồng hồ 90 độ: vector trực giao chính xác
    constexpr Vec2 perp() const { return {-y, x}; }

    // Phép quay cứng 2D Q(theta) thuộc SO(2)
    Vec2 rotate(ld theta) const {
        ld c = std::cos(theta), s = std::sin(theta);
        return {x * c - y * s, x * s + y * c};
    }

    std::optional<Vec2> normalized() const {
        ld n = norm();
        if (n <= EPS) return std::nullopt;
        return *this / n;
    }
};

// Phép chiếu trực giao điểm P lên đường thẳng vô hạn AB hoặc đoạn thẳng đóng AB
inline Vec2 project_point_to_line(Vec2 P, Vec2 A, Vec2 B, bool clamp_segment = false) {
    Vec2 ab = B - A;
    ld len2 = ab.norm2();
    if (len2 <= EPS * EPS) return A;
    ld t = (P - A).dot(ab) / len2;
    if (clamp_segment) t = std::clamp(t, 0.0L, 1.0L);
    return A + ab * t;
}

struct Vec3 {
    ld x = 0, y = 0, z = 0;

    constexpr Vec3 operator+(const Vec3& o) const { return {x + o.x, y + o.y, z + o.z}; }
    constexpr Vec3 operator-(const Vec3& o) const { return {x - o.x, y - o.y, z - o.z}; }
    constexpr Vec3 operator*(ld s) const { return {x * s, y * s, z * s}; }
    constexpr Vec3 operator/(ld s) const { return {x / s, y / s, z / s}; }

    constexpr ld dot(const Vec3& o) const { return x * o.x + y * o.y + z * o.z; }
    constexpr Vec3 cross(const Vec3& o) const {
        return {y * o.z - z * o.y, z * o.x - x * o.z, x * o.y - y * o.x};
    }
    constexpr ld norm2() const { return dot(*this); }
    ld norm() const { return std::sqrt(norm2()); }

    std::optional<Vec3> normalized() const {
        ld n = norm();
        if (n <= EPS) return std::nullopt;
        return *this / n;
    }
};

// Hệ quy chiếu trực chuẩn cục bộ 3D thuận (u, v, n) đặt tại gốc p0
struct Frame3D {
    Vec3 p0, u, v, n;

    // Dựng hệ trực chuẩn O(1) an toàn nhánh từ điểm p0 trên mặt phẳng và pháp tuyến khác 0
    static std::optional<Frame3D> from_normal(Vec3 p0, Vec3 raw_normal) {
        auto unit_n = raw_normal.normalized();
        if (!unit_n) return std::nullopt;
        Vec3 n = *unit_n;
        // Chọn trục phụ trợ tách xa n (||h x n|| >= 0.4359)
        Vec3 helper = (std::fabsl(n.x) < 0.9L) ? Vec3{1, 0, 0} : Vec3{0, 1, 0};
        Vec3 u = *helper.cross(n).normalized();
        Vec3 v = n.cross(u); // Tự động có độ dài đơn vị và vuông góc với u, n
        return Frame3D{p0, u, v, n};
    }

    // Ánh xạ đẳng cự: tọa độ 3D toàn cục -> (u_coord, v_coord, signed_height)
    Vec3 to_local(Vec3 p) const {
        Vec3 d = p - p0;
        return {d.dot(u), d.dot(v), d.dot(n)};
    }

    // Hạ chân đường vuông góc xuống mặt phẳng và trả về tọa độ 2D đẳng cự
    Vec2 project_to_plane_2d(Vec3 p) const {
        Vec3 d = p - p0;
        return {d.dot(u), d.dot(v)};
    }

    // Phép đẳng cự ngược: tọa độ cục bộ (u, v, h) -> điểm 3D toàn cục
    Vec3 to_world(Vec3 local) const {
        return p0 + u * local.x + v * local.y + n * local.z;
    }
};

inline ld vec_dot(std::span<const ld> a, std::span<const ld> b) {
    ld s = 0;
    for (std::size_t i = 0; i < a.size(); ++i) s += a[i] * b[i];
    return s;
}

inline ld vec_norm(std::span<const ld> a) {
    return std::sqrt(vec_dot(a, a));
}

// Gram-Schmidt cải tiến kèm lượt tái trực giao hóa thứ hai (MGS2)
// Trả về một cơ sở trực chuẩn sinh ra các vector đầu vào (loại bỏ vector phụ thuộc tuyến tính).
inline std::vector<std::vector<ld>> modified_gram_schmidt(
    const std::vector<std::vector<ld>>& inputs,
    bool reorthogonalize = true
) {
    std::vector<std::vector<ld>> basis;
    for (const auto& a : inputs) {
        std::vector<ld> v = a;
        int passes = reorthogonalize ? 2 : 1;
        for (int pass = 0; pass < passes; ++pass) {
            for (const auto& q : basis) {
                ld proj = vec_dot(v, q);
                for (std::size_t i = 0; i < v.size(); ++i) {
                    v[i] -= proj * q[i];
                }
            }
        }
        ld len = vec_norm(v);
        if (len > EPS) {
            for (ld& x : v) x /= len;
            basis.push_back(std::move(v));
        }
    }
    return basis;
}

// Phép phản xạ Householder O(n): Hx = x - 2 (u . x) u, với ||u|| = 1
inline std::vector<ld> apply_householder(std::span<const ld> u, std::span<const ld> x) {
    ld coeff = 2.0L * vec_dot(u, x);
    std::vector<ld> res(x.size());
    for (std::size_t i = 0; i < x.size(); ++i) {
        res[i] = x[i] - coeff * u[i];
    }
    return res;
}

} // namespace ortho

int main() {
    using namespace ortho;

    // 1. Kiểm tra hệ quy chiếu trực chuẩn cục bộ 3D & phép chiếu mặt phẳng đẳng cự
    auto frame_opt = Frame3D::from_normal({1.0L, -2.0L, 3.0L}, {1.0L, 0.0L, 1e-10L});
    assert(frame_opt.has_value());
    const Frame3D& F = *frame_opt;
    assert(std::fabsl(F.u.norm() - 1.0L) < 1e-12L);
    assert(std::fabsl(F.v.norm() - 1.0L) < 1e-12L);
    assert(std::fabsl(F.n.norm() - 1.0L) < 1e-12L);
    assert(std::fabsl(F.u.dot(F.v)) < 1e-12L);
    assert(std::fabsl(F.u.dot(F.n)) < 1e-12L);
    assert(std::fabsl(F.v.dot(F.n)) < 1e-12L);
    assert(std::fabsl(F.u.cross(F.v).dot(F.n) - 1.0L) < 1e-12L); // Hệ thuận det = +1

    Vec3 P{4.5L, 1.2L, -3.7L};
    Vec3 loc = F.to_local(P);
    Vec3 roundtrip = F.to_world(loc);
    assert((P - roundtrip).norm() < 1e-12L);
    // Kiểm tra đẳng thức Parseval: ||P - p0||^2 == u^2 + v^2 + h^2
    assert(std::fabsl((P - F.p0).norm2() - loc.norm2()) < 1e-11L);

    // 2. Kiểm tra MGS2 trên các vector 4D gần cộng tuyến + phụ thuộc tuyến tính
    std::vector<std::vector<ld>> raw = {
        {1.0L, 1e-7L, 0.0L, 0.0L},
        {1.0L, 0.0L, 1e-7L, 0.0L},
        {2.0L, 1e-7L, 1e-7L, 0.0L}, // Tổng chính xác của hai vector đầu -> phụ thuộc!
        {0.0L, 0.0L, 0.0L, 5.0L}
    };
    auto Q = modified_gram_schmidt(raw, true);
    assert(Q.size() == 3);
    for (std::size_t i = 0; i < Q.size(); ++i) {
        for (std::size_t j = 0; j < Q.size(); ++j) {
            ld target = (i == j) ? 1.0L : 0.0L;
            assert(std::fabsl(vec_dot(Q[i], Q[j]) - target) < 1e-12L);
        }
    }

    // 3. Kiểm tra phép phản xạ Householder là phép đối hợp và phép đẳng cự
    std::vector<ld> u = {0.6L, 0.8L, 0.0L}; // ||u|| = 1
    std::vector<ld> x = {3.0L, -4.0L, 12.0L};
    auto hx = apply_householder(u, x);
    auto hhx = apply_householder(u, hx);
    assert(std::fabsl(vec_norm(hx) - vec_norm(x)) < 1e-12L);
    for (std::size_t i = 0; i < x.size(); ++i) {
        assert(std::fabsl(hhx[i] - x[i]) < 1e-12L);
    }

    // 4. Kiểm tra phép chiếu đoạn thẳng có kẹp so với đường thẳng không kẹp
    Vec2 foot_seg = project_point_to_line({5.0L, 2.0L}, {0.0L, 0.0L}, {2.0L, 0.0L}, true);
    assert(std::fabsl(foot_seg.x - 2.0L) < 1e-12L && std::fabsl(foot_seg.y) < 1e-12L);

    std::cout << "All orthonormal geometry & MGS2 invariants passed.\n";
    return 0;
}
```

### Danh Sách Kiểm Tra Bẫy & Bất Biến Tránh `WRONG_ANSWER` (Cá Nhân Hóa Theo Hồ Sơ)

Vì 80% lượt nộp không AC của bạn là `WRONG_ANSWER`, hãy rà soát đủ bảy rào chắn sau trước khi nộp bất kỳ lời giải hình học hay cơ sở tuyến tính nào:

1. **Chặn chia cho chuẩn bằng không:** Không bao giờ chia cho `v.norm()` mà không kiểm tra `len > EPS`. Các cạnh suy biến (`A == B`), tam giác thẳng hàng (`(B - A).cross(C - A) == 0`), hoặc vector phụ thuộc tuyến tính trong Gram–Schmidt sẽ sinh ra `NaN` và âm thầm làm hỏng mọi phép so sánh phía sau.
2. **Kẹp tham số chiếu đoạn thẳng so với đường thẳng:** Khi tính khoảng cách đến một *đoạn thẳng* $`AB`$ (ví dụ **CF 613A**), luôn kẹp tham số chiếu $`t = \frac{(P - A) \cdot (B - A)}{\lVert B - A \rVert^2}`$ về đoạn $`[0, 1]`$. Quên `std::clamp(t, 0.0L, 1.0L)` sẽ chiếu lên đường thẳng vô hạn và gây `WRONG_ANSWER` rất khó phát hiện trên các tam giác tù.
3. **Không bao giờ gán cứng một trục phụ trợ 3D duy nhất:** Khi dựng hệ tọa độ 3D, luôn rẽ nhánh theo $`\lvert n_x \rvert < 0.9`$ (như trong `Frame3D::from_normal` ở trên) để $`\mathbf{h} \times \hat{\mathbf{n}}`$ không bao giờ suy biến về không.
4. **Dùng `long double` (và tránh `acos` khi tính góc):** Trên x86 64-bit/GCC (`C++23`), `long double` cung cấp độ chính xác mở rộng 80-bit (phần định trị 64-bit, ~19 chữ số thập phân), ngăn ngừa triệt tiêu thảm khốc với tọa độ tới $`10^9`$ — nơi `double` (phần định trị 53-bit) mất tính chính xác khi tính $`x^2 + y^2 \approx 10^{18}`$. Khi so sánh góc (**CF 598C**), hãy ưu tiên `atan2l(a.cross(b), a.dot(b))` hoặc dấu chính xác của tích có hướng/tích vô hướng thay vì `acos(dot / (|a||b|))`, vốn trả về `NaN` nếu sai số làm tròn tạo ra `1.0000000000000002`.
5. **Luôn dùng MGS (hoặc MGS2), tuyệt đối tránh CGS:** Trong các bài toán cơ sở vector trên trường số thực (**Luogu P3265**), Gram–Schmidt cổ điển có thể phân loại nhầm một vector phụ thuộc thành độc lập (hoặc ngược lại) do triệt tiêu tích lũy. Hãy dùng MGS2 hoặc khử Gauss chọn phần tử trụ từng phần (chọn hàng có $`\lvert a_{ij} \rvert`$ lớn nhất).
6. **Tránh tràn số trong `sqrt` bằng `std::hypot` hoặc chuẩn hóa tỉ lệ:** Gọi `std::sqrt(x*x + y*y)` khi $`x, y \approx 10^{160}`$ sẽ làm tràn kiểu `double`; `std::hypot` tự động xử lý tỉ lệ an toàn. Ngược lại, khi tọa độ nguyên tới $`10^9`$ và bạn chỉ cần so sánh độ dài hoặc góc, hãy giữ bình phương chuẩn trong `__int128` để đạt sai số làm tròn bằng không.
7. **Tự động khẳng định bất biến khi stress-test:** Mỗi khi gỡ lỗi `WRONG_ANSWER` trong hình học, hãy đặt `assert` cho ba bất biến trực chuẩn cốt lõi trên bộ test ngẫu nhiên: $`\lvert \mathbf{q}_i \cdot \mathbf{q}_j - \delta_{ij} \rvert < 10^{-11}`$, $`\lvert \lVert Q\mathbf{x} \rVert - \lVert \mathbf{x} \rVert \rvert < 10^{-11}`$, và đẳng thức Parseval $`\lvert \lVert \mathbf{v} \rVert^2 - \sum (\mathbf{v} \cdot \mathbf{q}_i)^2 \rvert < 10^{-10}`$.

---

## 6. Bộ Bài Tập Tuyển Chọn Theo Chủ Đề (Lộ Trình Luyện Tập Cá Nhân Hóa)

Toàn bộ **10 bài tập** dưới đây đã được xác minh chưa giải đối chiếu với `solved_problem_ids` trong `data/cf_profile.json` (**không trùng lặp** với lịch sử đã giải của `Raiden_Shougun`) và trải đều trên **Codeforces**, **Luogu**, và **QOJ**.

### Tầng 1: Nền Tảng / Khởi Động (Dưới 1800 — Khóa Chặt Hệ Tọa Độ Cứng & Tính Chính Xác)

| Nền tảng & Bài tập | Rating / Độ khó | Biến thể / Kỹ thuật con được kiểm tra | Gợi ý khởi đầu 1 dòng (không lộ lời giải) |
| --- | --- | --- | --- |
| [Codeforces 851B — Arpa and an exam about geometry](https://codeforces.com/problemset/problem/851/B) | CF 1400 | Phép quay 2D cứng (phép đẳng cự $`SO(2)`$ bảo toàn khoảng cách Euclid và tính không thẳng hàng) | Tồn tại một phép quay quanh tâm nào đó biến $`a \to b`$ và $`b \to c`$ khi và chỉ khi $`a, b, c`$ không thẳng hàng và hai đoạn thẳng nào bằng nhau? |
| [Codeforces 993A — Two Squares](https://codeforces.com/problemset/problem/993/A) | CF 1600 | Hệ trục trực chuẩn phóng tỉ lệ xoay $`45^\circ`$ ($`u = x + y,\; v = x - y`$) & Định lý Trục Phân Tách | Biểu diễn hình vuông nghiêng trong hệ tọa độ xoay $`45^\circ`$ là $`(x + y, x - y)`$ để cả hai hình vuông đều song song trục trong hệ trực chuẩn riêng của chúng. |

### Tầng 2: Khoảng Mục Tiêu Trọng Tâm (1800–2000 — Trực Tiếp Trong Khoảng Luyện Tập Khuyến Nghị)

| Nền tảng & Bài tập | Rating / Độ khó | Biến thể / Kỹ thuật con được kiểm tra | Gợi ý khởi đầu 1 dòng (không lộ lời giải) |
| --- | --- | --- | --- |
| [Codeforces 613A — Peter and Snow Blower](https://codeforces.com/problemset/problem/613/A) | CF 1900 | Phép chiếu trực giao một điểm lên các đoạn thẳng cạnh đa giác có kẹp $`t \in [0, 1]`$ | Hình vành khăn quét được chỉ phụ thuộc vào đỉnh xa nhất và chân đường vuông góc gần nhất từ $`P`$ lên bất kỳ cạnh đoạn thẳng nào của đa giác. |
| [Codeforces 280A — Rectangle Puzzle](https://codeforces.com/problemset/problem/280/A) | CF 2000 | Ma trận quay trực giao 2D $`R(\theta) \in SO(2)`$ và cắt đa giác lồi | Áp dụng $`R(\theta)`$ lên bốn đỉnh của hình chữ nhật rồi cắt một đa giác lồi theo bốn nửa mặt phẳng có hướng của đa giác kia. |

### Tầng 3: Vượt Ngưỡng / Cấp Độ Olympiad (2100+ / Chọn Đội Tuyển Tỉnh Trung Quốc & NOI / Trại Huấn Luyện ICPC)

| Nền tảng & Bài tập | Rating / Độ khó | Biến thể / Kỹ thuật con được kiểm tra | Gợi ý khởi đầu 1 dòng (không lộ lời giải) |
| --- | --- | --- | --- |
| [Codeforces 1059D — Nature Reserve](https://codeforces.com/problemset/problem/1059/D) | CF 2100 | Phép chiếu trực giao lên trục $`x`$ + phân tích Pythagoras cho đường tròn tiếp xúc | Chặt nhị phân bán kính $`R`$; với $`R`$ cố định, mỗi điểm $`(x_i, y_i)`$ chiếu xuống một đoạn tâm đường tròn hợp lệ dọc theo đường thẳng $`y = R`$. |
| [Codeforces 598C — Nearest vectors](https://codeforces.com/problemset/problem/598/C) | CF 2300 | Chuẩn hóa đường tròn đơn vị, sắp xếp góc bằng tích vô hướng/tích có hướng, độ chính xác `long double` | Sắp xếp các vector theo góc cực trên đường tròn đơn vị, sau đó so sánh từng cặp kề nhau bằng tích vô hướng và tích có hướng chính xác mà không mất độ chính xác do `acos`. |
| [Luogu P3187 — [HNOI2007] 最小矩形覆盖](https://www.luogu.com.cn/problem/P3187) | 省选/NOI− (~CF 2300) | Thước kẹp xoay (rotating calipers) dùng cơ sở trực chuẩn bám cạnh $`(\hat{\mathbf{u}}, \hat{\mathbf{u}}^\perp)`$ | Với mỗi hướng cạnh bao lồi $`\hat{\mathbf{u}}`$, theo dõi các đỉnh cực trị đạt cực đại $`p \cdot \hat{\mathbf{u}}`$, cực tiểu $`p \cdot \hat{\mathbf{u}}`$ và cực đại $`p \cdot \hat{\mathbf{u}}^\perp`$. |
| [Luogu P3265 — [JLOI2015] 装备购买](https://www.luogu.com.cn/problem/P3265) | 省选/NOI− (~CF 2200) | Cơ sở tuyến tính không gian vector thực trong $`\mathbb{R}^m`$ (Gram–Schmidt / khử Gauss) + tham lam matroid tuyến tính | Sắp xếp trang bị theo chi phí tăng dần và tham lam thêm một vector khi và chỉ khi phần dư trực giao của nó so với cơ sở hiện tại có chuẩn $`> \varepsilon`$. |
| [QOJ 11602 — Flat Earth](https://qoj.ac/problem/11602) | Petrozavodsk Winter 2018 (~CF 2300–2500) | Phép chiếu trực giao 3D lên mặt phẳng $`ax + by + cz + d = 0`$ bằng pháp tuyến đơn vị $`\hat{\mathbf{n}}`$ & hệ tọa độ cục bộ | Chuẩn hóa $`\hat{\mathbf{n}}`$ và dựng `Frame3D` trên mặt phẳng; chiếu mặt cầu dọc theo $`\hat{\mathbf{n}}`$ quy toàn bộ truy vấn 3D về hình học 2D. |
| [Luogu P4724 — 【模板】三维凸包](https://www.luogu.com.cn/problem/P4724) | NOI/NOI+/CTS (~CF 2500) | Pháp tuyến đơn vị mặt 3D qua tích có hướng và phép chiếu trực giao có dấu kiểm tra mặt nhìn thấy | Định hướng mỗi mặt tam giác với pháp tuyến hướng ra ngoài $`\mathbf{n} = (B - A) \times (C - A)`$; một điểm mới $`P`$ nhìn thấy mặt này khi và chỉ khi $`(P - A) \cdot \mathbf{n} > 0`$. |

---

## 7. Tài Liệu Tham Khảo Nguồn Gốc

### OI Wiki (Tài Liệu Chuẩn Tắc Chính)

1. **OI Wiki — Vector (`geometry/vector`):** https://oi-wiki.org/geometry/vector/
2. **OI Wiki — 2D Computational Geometry (`geometry/2d`):** https://oi-wiki.org/geometry/2d/
3. **OI Wiki — 3D Computational Geometry (`geometry/3d`):** https://oi-wiki.org/geometry/3d/
4. **OI Wiki — Linear Space (`math/linear-algebra/linear-space`):** https://oi-wiki.org/math/linear-algebra/linear-space/
5. **OI Wiki — Basis (`math/linear-algebra/basis`):** https://oi-wiki.org/math/linear-algebra/basis/
6. **OI Wiki — Linear Basis (`math/linear-algebra/linear-basis`):** https://oi-wiki.org/math/linear-algebra/linear-basis/
7. **OI Wiki — Linear Algebra Index (`math/linear-algebra`):** https://oi-wiki.org/math/linear-algebra/

### Luận Văn Đội Tuyển Quốc Gia Trung Quốc (国家集训队论文 / Tuyển Tập Luận Văn Đội Tuyển Dự Bị IOI Trung Quốc)

8. **高亦陶 (2008):** 《从立体几何问题看降低编程复杂度》, 中国信息学奥林匹克国家集训队论文 (2008).
9. **常瑞年 (2022):** 《线性代数在OI中的应用》, IOI 中国国家候选队论文集 (2022).
10. **王展鹏 (2020):** 《信息学竞赛中行列式的相关问题》, IOI 中国国家候选队论文集 (2020).
11. **杨乾澜 (2018):** 《浅谈拟阵的一些拓展及其应用》, IOI 中国国家候选队论文集 (2018).
12. **李益明 (2001):** 《计算几何的相关问题》, 中国信息学奥林匹克国家集训队论文 (2001).

### Đối Chiếu Quốc Tế & Ghi Chú Nghiên Cứu

13. **CP-Algorithms — Basic Geometry:** https://cp-algorithms.com/geometry/basic-geometry.html
14. **Ghi chú nghiên cứu trong kho lưu trữ:** [docs/research/orthonormal-vectors-geometry.md](../research/orthonormal-vectors-geometry.md)

### Nền Tảng Bài Tập (Codeforces, Luogu, QOJ)

15. **Codeforces:** [851B](https://codeforces.com/problemset/problem/851/B), [993A](https://codeforces.com/problemset/problem/993/A), [613A](https://codeforces.com/problemset/problem/613/A), [280A](https://codeforces.com/problemset/problem/280/A), [1059D](https://codeforces.com/problemset/problem/1059/D), [598C](https://codeforces.com/problemset/problem/598/C)
16. **Luogu:** [P3187](https://www.luogu.com.cn/problem/P3187), [P3265](https://www.luogu.com.cn/problem/P3265), [P4724](https://www.luogu.com.cn/problem/P4724)
17. **QOJ:** [11602](https://qoj.ac/problem/11602)
