# Báo cáo Chuyên sâu Thuật toán: Chia căn (Sqrt Decomposition / 分块 / 根号分治 / 莫队)

> **Biên soạn cho:** `Raiden_Shougun` (Expert, Rating `1764`, Khung mục tiêu `1800–2000`, Ngôn ngữ ưu tiên `C++23`)  
> **Ngày:** 2026-12-03  
> **Ghi chú nghiên cứu nguồn sơ cấp:** [sqrt-decomposition.md](../research/sqrt-decomposition.md)

---

## 1. Bối cảnh tổng quan & Cá nhân hóa

### Tại sao Chia căn (Sqrt Decomposition) lại đặc biệt quan trọng với `Raiden_Shougun` lúc này

Đà tăng rating gần đây của bạn rất ấn tượng — leo từ **1240 → 1764** qua năm vòng thi tính rating liên tiếp (Codeforces Rounds 1131–1137) — được hậu thuẫn bởi trực giác tốt ở các mảng **greedy** (29 bài), **math** (25), **constructive algorithms** (18), **data structures** (14), **brute force** (13) và **two pointers** (7). Đáng chú ý, bạn đã giải được các bài cấu trúc dữ liệu rating cao kinh điển bao gồm **455D** (*Sereja and Fun*, chia căn dùng deque cho từng khối) và các bài chia để trị / cấu trúc dữ liệu mức 3000 (**526F**, **997E**), nhưng hồ sơ vẫn còn khoảng trống ở **segment trees** bài bản (0 bài), **DSU** (2) và **implementation** (3, rating cao nhất 1000).

Ở giai đoạn chuyển giao **1800–2200** (Div. 2 D/E và Div. 1 B/C), **Chia căn (Sqrt Decomposition / 分块思想)** và **Phân loại nặng-nhẹ (Heavy-Light Trick / Ngưỡng căn / 根号分治)** đóng vai trò là đòn bẩy có hiệu suất đặc biệt cao:

1. **Cầu nối trực tiếp từ thế mạnh của bạn:** Các kỹ thuật chia căn kết hợp trực tiếp những thẻ mạnh nhất của bạn (`brute force`, `math`, `two pointers`, `data structures`) thành một khung $`O(n\sqrt{n})`$ giải quyết được cả những bài toán mà cây $`O(\log n)`$ hoàn toàn bất lực (các truy vấn không thể gộp như yếu vị đoạn trực tuyến, thống kê thứ tự trên khối đã sắp xếp, tổng theo mô-đun động) hoặc đòi hỏi cơ chế truyền nhãn lười (lazy tag) phức tạp quá mức.
2. **Bảo hiểm thi đấu ít mã nguồn thừa:** Do bạn chưa có bài `segment trees` nào được giải, việc làm chủ mảng phân khối, phân loại theo ngưỡng bước nhảy, gom lô thao tác và Thuật toán Mo mang lại ngay một bộ công cụ ít lỗi cho truy vấn đoạn và cập nhật đồ thị/cây động trong khi bạn củng cố thêm Segment Tree.
3. **Hàng rào bảo vệ theo lịch sử verdict:** Trong 126 bài nộp gần nhất, các verdict không phải `AC` tập trung mạnh ở **`WRONG_ANSWER` (52/126, 41.3%)**, tiếp theo là **`RUNTIME_ERROR` (4)**, **`TIME_LIMIT_EXCEEDED` (4)** và **`MEMORY_LIMIT_EXCEEDED` (1)**. Chia căn có một tập nhỏ các lỗi kinh điển tương ứng trực tiếp với các verdict này:
   - *`WRONG_ANSWER`*: Đếm lặp khi cùng khối (`bel[l] == bel[r]`), thu hẹp trước khi mở rộng trong Thuật toán Mo, tràn số nguyên 64-bit ở tổng bình phương tần suất / tổng có trọng số, và lỗi lệch chỉ số 1 đơn vị `[l-1, r]` ở XOR tiền tố.
   - *`RUNTIME_ERROR`*: Chia cho 0 khi $`B = \lfloor n / \sqrt{m} \rfloor = 0`$, hoặc tràn biên khối `R[b] >= n`.
   - *`TIME_LIMIT_EXCEEDED` / `MEMORY_LIMIT_EXCEEDED`*: Dùng $`B = \sqrt{n}`$ thay vì $`n / \sqrt{m}`$ trong Thuật toán Mo, dùng `/` và `%` trong vòng lặp nóng, và cấp phát bảng QHĐ 2 chiều $`O(n\sqrt{n})`$ (ví dụ CF 103D) thay vì gom truy vấn ngoại tuyến.
4. **Hiệu chỉnh ngôn ngữ (`C++23`):** Toàn bộ mã mẫu và kỹ thuật tối ưu trong báo cáo này được viết bằng **C++23 (GCC 14-64)** chuẩn mực — ngôn ngữ chính của bạn (115/126 bài nộp) — tận dụng `std::bit_width`, `std::ranges`, kích thước khối `constexpr` và lưu trữ liên tiếp thân thiện với bộ nhớ đệm.

---

## 2. Trực giác từng bước (Phương pháp gợi ý trước)

Thay vì coi "chia căn" là một cấu trúc dữ liệu đơn lẻ, hãy xem đó là **nghệ thuật cân bằng hai chế độ vét cạn (brute-force) bù trừ cho nhau tại một ngưỡng** $B$. Dưới đây là ba kịch bản mô hình hóa tăng dần. Hãy dừng lại ở từng **Nhận xét / Gợi ý** trước khi đọc **Cơ chế**.

### Kịch bản A: Cập nhật đoạn cộng thêm & Truy vấn đoạn đếm số phần tử nhỏ hơn $x$ (Lý do tồn tại Mảng phân khối)

*Bài toán:* Duy trì mảng $`a[0 \dots n-1]`$ với hai thao tác ($`n, q \le 10^5`$):
1. Cộng $v$ vào mọi $a[i]$ với $`i \in [l, r]`$.
2. Đếm số chỉ số $`i \in [l, r]`$ thỏa mãn $a[i] < x$.

- **Gợi ý 1 (Trở ngại):** Tại sao một Segment Tree tiêu chuẩn lại gặp khó? Lưu một vector đã sắp xếp tại mỗi nút (Merge Sort Tree) xử lý được truy vấn tĩnh trong $`O(\log^2 n)`$, *nhưng* một phép cộng trên đoạn buộc bạn phải xây dựng lại các nút lẻ hoặc duy trì cây thống kê thứ tự động — đẩy thời gian và hằng số lên quá cao.
- **Gợi ý 2 (Nhận xét mấu chốt):** Bạn chỉ cần các phần tử được sắp xếp *bên trong* từng khối nhỏ độc lập! Cộng $v$ vào *toàn bộ* một khối giữ nguyên hoàn toàn thứ tự sắp xếp nội bộ của nó — bạn chỉ cần dịch một nhãn lười (lazy tag) `lazy[b]` duy nhất và truy vấn điều kiện `< x - lazy[b]`.
- **Gợi ý 3 (Cân bằng):** Chia $a$ thành các khối có kích thước khối $B$.
  - **Khối nguyên (整块):** Có tối đa $n/B$ khối. Cập nhật trong $O(1)$ (`lazy[b] += v`); truy vấn trong $`O(\log B)`$ bằng tìm kiếm nhị phân trên bản sao đã sắp xếp.
  - **Khối lẻ (散块):** Có tối đa $2$ khối biên (trái và phải). Cập nhật vét cạn và sắp xếp lại trong $O(B)$ (dùng phép trộn 2 chiều giữa các phần tử bị sửa và không bị sửa!); truy vấn vét cạn trong $O(B)$.
- **Cơ chế:** Cân bằng $O(B)$ với $`O(\frac{n}{B}\log B)`$ cho $`B^* = \Theta(\sqrt{n \log n})`$ và độ phức tạp $`O(\sqrt{n \log n})`$ mỗi thao tác — không cần cây nhị phân cân bằng, chỉ ~50 dòng mã.

### Kịch bản B: Tổng theo mô-đun động (Phân loại nặng-nhẹ / Ngưỡng căn / 根号分治)

*Bài toán (CF 1207F):* Duy trì mảng $`a[1 \dots 5 \cdot 10^5]`$ khởi tạo bằng $0$ với hai thao tác:
1. `1 x y`: cộng $y$ vào $a[x]$.
2. `2 x y`: xuất $`\sum_{i \equiv y \pmod x} a[i]`$.

- **Gợi ý 1 (Hai thái cực):**
  - Nếu $x$ **lớn** (ví dụ $`x = 10^5`$), có bao nhiêu chỉ số thỏa mãn $`i \equiv y \pmod x`$? Tối đa $`\lceil n / x \rceil \le 5`$! Duyệt trực tiếp gần như là $O(1)$.
  - Nếu $x$ **nhỏ** (ví dụ $x = 3$), duyệt trực tiếp chạm vào $n/3$ phần tử (`TIME_LIMIT_EXCEEDED`!). *Tuy nhiên*, có bao nhiêu mô-đun nhỏ phân biệt $`x \le B`$? Chỉ có đúng $B$ giá trị!
- **Gợi ý 2 (Chia ngưỡng):** Cố định một ngưỡng $B$.
  - Duy trì bảng 2 chiều nhỏ `ans[m][r]` cho mọi $`1 \le m \le B`$ và $`0 \le r < m`$. Khi cập nhật điểm `a[x] += y`, duyệt $`m = 1 \dots B`$ và cập nhật `ans[m][x % m] += y` trong $O(B)$.
  - Khi truy vấn `(x, y)`: nếu $`x \le B`$, trả về `ans[x][y]` trong $O(1)$; nếu $x > B$, tính tổng $a[i]$ với $`i = y, y+x, y+2x, \dots \le n`$ trong $O(n / B)$.
- **Cơ chế:** Đặt $`B = \sqrt{n} \approx 707`$ cân bằng cập nhật $O(B)$ và truy vấn $O(n/B)$ thành $`O(\sqrt{n})`$ **cho mỗi thao tác** với bộ nhớ $`O(B^2) = O(n)`$.

### Kịch bản C: Truy vấn đoạn ngoại tuyến bằng hai con trỏ (Thuật toán Mo / 莫队)

*Bài toán:* Cho mảng tĩnh $`a[1 \dots n]`$ và $m$ truy vấn đoạn ngoại tuyến $`[l_i, r_i]`$, giả sử bạn có thể cập nhật đáp án hiện tại khi mở rộng hoặc thu hẹp cửa sổ $[L, R]$ đi 1 chỉ số trong thời gian $O(1)$ (ví dụ duy trì $`\sum c_v^2 \cdot v`$ trong CF 86D).

- **Gợi ý 1 (Trở ngại):** Sắp xếp truy vấn theo $`(l_i, r_i)`$ giữ cho $L$ chỉ đi sang phải tổng cộng $O(n)$ bước, *nhưng* $R$ có thể bật qua lại giữa $1$ và $n$ ở mỗi truy vấn, tốn $O(nm)$.
- **Gợi ý 2 (Nhận xét mấu chốt):** Ta không cần $L$ di chuyển đơn điệu tuyệt đối — ta chỉ cần giữ $L$ *trong một dây xích ngắn* có độ rộng $B$ trong khi $R$ quét đơn điệu!
- **Gợi ý 3 (Cân bằng):** Chia $`l_i`$ vào các khối độ rộng $B$ và sắp xếp truy vấn theo $`(\lfloor l_i / B \rfloor,\ r_i)`$.
  - Trong mỗi khối của $L$, $R$ chỉ đi sang phải: $`\le n`$ bước mỗi khối $`\implies \le \frac{n^2}{B}`$ tổng bước dịch $R$ trên toàn bộ $`\lceil n/B \rceil`$ khối.
  - Giữa hai truy vấn liên tiếp, $L$ di chuyển tối đa $B$ trong cùng khối (và $`\le 2B`$ khi vượt ranh giới khối) $`\implies O(mB)`$ tổng bước dịch $L$.
- **Cơ chế:** Cân bằng $`\frac{n^2}{B}`$ và $mB$ cho $`B^* = \frac{n}{\sqrt{m}}`$ và tổng cộng $`O(n\sqrt{m})`$ bước dịch con trỏ!

---

## 3. Lý thuyết chính quy & Chứng minh

### 3.1 Phân khối chuẩn & Kích thước khối phi chuẩn (OI Wiki + 徐明宽 2017)

Giả sử $`a[0 \dots n-1]`$ được phân hoạch thành $`K = \lceil n / B \rceil`$ khối đánh số $`0 \dots K-1`$, trong đó:

```math
\text{bel}[i] = \lfloor i / B \rfloor, \qquad L_b = b \cdot B, \qquad R_b = \min(n - 1,\ (b + 1) B - 1).
```

Bất kỳ đoạn truy vấn/cập nhật $[l, r]$ nào cũng rơi vào đúng một trong hai trường hợp loại trừ lẫn nhau:
1. **Trường hợp cùng khối ($`\text{bel}[l] = \text{bel}[r]`$):** Chứa $`r - l + 1 \le B`$ phần tử, xử lý trong một vòng lặp liên tiếp duy nhất.
2. **Trường hợp khác khối ($`\text{bel}[l] < \text{bel}[r]`$):** Phân rã rành mạch thành:
   - Khối lẻ trái: $`[l,\ R_{\text{bel}[l]}]`$ (độ dài $`\le B`$),
   - Các khối nguyên ở giữa: $`b \in [\text{bel}[l] + 1,\ \text{bel}[r] - 1]`$ (tối đa $`\lfloor n / B \rfloor`$ khối),
   - Khối lẻ phải: $`[L_{\text{bel}[r]},\ r]`$ (độ dài $`\le B`$).

#### Định lý 3.1 (AM-GM & Chọn kích thước khối phi chuẩn tổng quát — 徐明宽, CTSC 2017)

Trong bài báo 《非常规大小分块算法初探》, Xu Mingkuan (2017) chứng minh rằng việc cố định $`B = \sqrt{n}`$ thường xuyên không tối ưu khi chi phí khối lẻ và khối nguyên có độ phức tạp hoặc số mũ bất đối xứng. Với hàm chi phí tổng quát:

```math
T(B) = A \cdot B^\alpha + C \cdot \left(\frac{n}{B}\right)^\beta \qquad (A, C, \alpha, \beta > 0),
```

giải phương trình đạo hàm $`\frac{dT}{dB} = \alpha A B^{\alpha - 1} - \beta C n^\beta B^{-\beta - 1} = 0`$ cho điểm cực tiểu toàn cục duy nhất:

```math
B^* = \left(\frac{\beta C}{\alpha A} \cdot n^\beta\right)^{\frac{1}{\alpha + \beta}} = \Theta\!\left(\left(\frac{C n^\beta}{A}\right)^{\frac{1}{\alpha + \beta}}\right).
```

**Các trường hợp áp dụng kinh điển:**

| Bài toán / Kỹ thuật | Chi phí cục bộ / Khối lẻ | Chi phí toàn cục / Khối nguyên | $`B^*`$ tối ưu | Độ phức tạp thu được |
| :--- | :---: | :---: | :---: | :---: |
| Mảng phân khối chuẩn (Cộng đoạn + Tổng đoạn) | $O(B)$ | $O(n/B)$ | $`\sqrt{n}`$ | $`O(\sqrt{n})`$ mỗi thao tác |
| Mảng phân khối sắp xếp (Cộng đoạn + Đếm $< x$) | $O(B)$ (xây lại bằng trộn) | $`O(\frac{n}{B}\log B)`$ | $`\sqrt{n \log n}`$ | $`O(\sqrt{n \log n})`$ mỗi thao tác |
| Thuật toán Mo cơ bản ($n$ phần tử, $m$ truy vấn) | $O(mB)$ (bước dịch $L$) | $`O(n^2/B)`$ (bước dịch $R$) | $`n / \sqrt{m}`$ | $`O(n\sqrt{m})`$ tổng |
| Thuật toán Mo 3D có cập nhật điểm ($n, q, c$) | $O(qB)$ (bước dịch $L,R$) | $`O(n^2 c / B^2)`$ (bước dịch $t$) | $`(n^2 c / q)^{1/3}`$ | $`O(n^{5/3})`$ khi $`n \approx q \approx c`$ |
| Chia khối theo thời gian ($`T_{\text{build}}`$, $`T_{\text{check}}`$) | $`O(q B \cdot T_{\text{check}})`$ | $`O(\frac{q}{B} T_{\text{build}})`$ | $`\sqrt{T_{\text{build}} / T_{\text{check}}}`$ | $`O(q\sqrt{T_{\text{build}} T_{\text{check}}})`$ |
| Vi khối Four Russians / $`\pm 1`$ RMQ | $`O(2^B)`$ dựng bảng | $O(n/B)$ RMQ vĩ mô | $`\frac{1}{2}\log_2 n`$ | Dựng $O(n)$ / Truy vấn $O(1)$ |

---

### 3.2 Phân loại nặng-nhẹ (Heavy-Light Trick / Ngưỡng căn / 根号分治 — 王悦同 2014)

Trong bài báo kinh điển của Đội tuyển Quốc gia NOI 《根号算法——不只是分块》 (2014), Wang Yuetong thống nhất các thuật toán chia ngưỡng dưới một **Nguyên lý Bảo toàn Đếm** duy nhất:

> **Bổ đề 3.2 (Cận số lượng đối tượng nặng):** Cho $k$ đối tượng có trọng số không âm $`w_1, \dots, w_k`$ với tổng $`W = \sum_{i=1}^k w_i`$. Với mọi ngưỡng $B > 0$, số lượng đối tượng **nặng** ($`w_i > B`$) nghiêm ngặt nhỏ hơn $W / B$.

#### Chứng minh & Ứng dụng cho Định hướng đồ thị (Đếm tam giác / 三元环计数)

Cho đồ thị vô hướng đơn $G = (V, E)$ với $`|V| = n, |E| = m`$:
1. Định nghĩa một thứ tự toàn phần $`\prec`$ trên tập đỉnh: $`u \prec v \iff (\deg(u) < \deg(v)) \lor (\deg(u) = \deg(v) \land u < v)`$.
2. Định hướng mỗi cạnh $`\{u, v\} \in E`$ thành cung có hướng $`u \to v`$ sao cho $`u \prec v`$. Đồ thị có hướng $D$ thu được là một **DAG**.

**Khẳng định:** Mọi đỉnh $`u \in V`$ đều có bán bậc ra $`\text{outdeg}_D(u) \le \sqrt{2m}`$.

**Chứng minh:**
- *Trường hợp 1:* $`\deg_G(u) \le \sqrt{2m}`$. Khi đó hiển nhiên $`\text{outdeg}_D(u) \le \deg_G(u) \le \sqrt{2m}`$.
- *Trường hợp 2:* $`\deg_G(u) > \sqrt{2m}`$. Mọi láng giềng ra $v$ của $u$ đều thỏa mãn $`\deg_G(v) \ge \deg_G(u) > \sqrt{2m}`$. Theo Bổ đề Bắt tay (Handshaking Lemma), $`\sum_{v \in V} \deg_G(v) = 2m`$, nên số đỉnh có bậc $`> \sqrt{2m}`$ nghiêm ngặt nhỏ hơn $`\frac{2m}{\sqrt{2m}} = \sqrt{2m}`$. Do đó $`\text{outdeg}_D(u) < \sqrt{2m}`$. $`\blacksquare`$

**Hệ quả (Liệt kê tam giác trong $`O(m\sqrt{m})`$):** Mọi tam giác $`\{u, v, w\}`$ với $`u \prec v \prec w`$ xuất hiện duy nhất dưới dạng $`u \to v`$, $`u \to w`$, $`v \to w`$. Với mỗi $`u \in V`$, đánh dấu toàn bộ láng giềng ra $v$ của $u$, rồi duyệt các láng giềng ra $w$ của $v$ và kiểm tra xem $w$ có được đánh dấu hay không. Tổng chi phí:

```math
\sum_{u \in V} \sum_{u \to v} \text{outdeg}_D(v) \le \sum_{(u,v) \in E(D)} \sqrt{2m} = O(m\sqrt{m}).
```

Cùng nguyên lý nặng-nhẹ này chi phối các lớp bài sau:
- **Truy vấn đồ thị động (CF 398D):** Cập nhật trên đỉnh nhẹ ($`\deg \le \sqrt{m}`$) đẩy thẳng sang các láng giềng trong $`O(\sqrt{m})`$; cập nhật trên đỉnh nặng ($`\deg > \sqrt{m}`$) chỉ tự đánh dấu bản thân, và truy vấn duyệt tối đa $`2\sqrt{m}`$ láng giềng nặng.
- **Tổng kích thước / Độ dài xâu ($`\sum |S_i| = N`$):** Tồn tại tối đa $`\sqrt{2N}`$ độ dài xâu phân biệt; có tối đa $N/B$ tập hợp/tần suất vượt quá $B$ (dùng trong CF 1446D2).
- **Ngưỡng trục thời gian / Tái cấu trúc định kỳ (定期重构 — 许昊然 2013):** Lưu đệm tối đa $B$ cập nhật; truy vấn trên cấu trúc toàn cục tĩnh kết hợp $`\le B`$ cập nhật trong bộ đệm; xây dựng lại toàn cục sau mỗi $B$ cập nhật. Như Xu Haoran (2013, 《浅谈数据结构题的几个非经典解法》) nhấn mạnh, tái cấu trúc định kỳ hoạt động **trực tuyến hoàn toàn** và xử lý được các truy vấn **không thể tách gộp** mà chia để trị CDQ (ngoại tuyến) và phân nhóm nhị phân (đòi hỏi gộp đáp án giữa các nhóm) không áp dụng được.

---

### 3.3 Phân khối trên miền giá trị (值域分块) & Cân bằng bất đối xứng $`O(1)/O(\sqrt{n})`$

Khi một thuật toán thực hiện $U$ lần cập nhật và $Q$ lần truy vấn với $`U \gg Q`$ (hoặc $`Q \gg U`$), Fenwick/Segment Tree phải trả $`O(\log n)`$ ở *cả hai* phía ($`O((U+Q)\log n)`$). **Cân bằng căn (根号平衡)** đẩy chi phí $`\sqrt{n}`$ về phía thao tác ít gặp hơn:

| Cấu trúc | Cập nhật điểm | Truy vấn tiền tố / đoạn / nhỏ thứ $k$ | Phối hợp tốt nhất với |
| :--- | :---: | :---: | :--- |
| **Phân khối miền giá trị** (`cnt[v]`, `bcnt[v/B]`) | $O(1)$ | $`O(\sqrt{V})`$ | Thuật toán Mo ($`U = O(n\sqrt{m}),\ Q = O(m)`$) |
| **Phân khối tổng tiền tố** (`in_pref`, `blk_pref`) | $`O(\sqrt{n})`$ | $O(1)$ | Thuật toán Mo ngoại tuyến cấp hai ($`U = O(n),\ Q = O(n\sqrt{m})`$) |

**Khử nhân tử $`\log n`$ bên trong Thuật toán Mo:**
Giả sử mỗi truy vấn Mo hỏi phần tử nhỏ thứ $k$ (hoặc đếm giá trị trong đoạn) trên $[l, r]$. Dùng Fenwick Tree tốn $`O(n\sqrt{m}\log n)`$. Thay bằng **Phân khối trên miền giá trị** cho $O(1)$ mỗi bước dịch con trỏ và $`O(\sqrt{V})`$ mỗi truy vấn:

```math
T = O(n\sqrt{m} \cdot 1 + m \cdot \sqrt{V}) = O(n\sqrt{m} + m\sqrt{n}) \quad (\text{sau nén tọa độ } V \le n).
```

---

### 3.4 Định lý Yếu vị đoạn trực tuyến (区间众数 — 罗剑桥 2013 & 王子昱 2013)

Trong các bài báo Đội tuyển Quốc gia NOI năm 2013 (罗剑桥 《浅谈分块思想在一类数据处理问题中的应用》; 王子昱 《分块方法的应用》), bài toán yếu vị đoạn trực tuyến (`[Violet] 蒲公英`, Luogu P4168) là minh chứng tiêu biểu nhất cho thấy phân khối giải được các truy vấn **không thể gộp** (biết $`\text{mode}(A)`$ và $`\text{mode}(B)`$ không cung cấp bất kỳ thông tin nào về $`\text{mode}(A \cup B)`$).

#### Định lý 3.3 (Bổ đề Tập ứng viên Yếu vị)

Giả sử truy vấn $[l, r]$ phủ các khối nguyên bên trong $`b_l, \dots, b_r`$ và tập phần tử khối lẻ biên $`S_{\text{part}} = [l, R_{\text{bel}[l]}] \cup [L_{\text{bel}[r]}, r]`$. Khi đó yếu vị của $[l, r]$ (phá hòa theo giá trị nhỏ nhất) thỏa mãn:

```math
\text{mode}([l, r]) \in \bigl\{\text{mode}(b_l, b_r)\bigr\} \cup \{a_i : i \in S_{\text{part}}\}.
```

**Chứng minh:** Xét một giá trị $v$ bất kỳ *không* xuất hiện trong $`S_{\text{part}}`$, và đặt $`m^* = \text{mode}(b_l, b_r)`$. Vì $v$ xuất hiện $0$ lần trong $`S_{\text{part}}`$, ta có:

```math
\text{freq}_{[l,r]}(v) = \text{freq}_{[b_l, b_r]}(v) \le \text{freq}_{[b_l, b_r]}(m^*) \le \text{freq}_{[l,r]}(m^*),
```

dấu bằng chỉ có thể xảy ra nếu $v$ vốn đã hòa với $`m^*`$ trên $`[b_l, b_r]`$ — khi đó $`m^* < v`$ theo quy tắc phá hòa. Do đó $v$ không bao giờ có thể vượt qua $`m^*`$. $`\blacksquare`$

#### Đạt thời gian $`O(n\sqrt{n})`$ và bộ nhớ $O(n)$ (Quét tăng dần trên danh sách vị trí)

Một cách cài đặt ngây thơ sẽ tiền xử lý mảng tần suất tiền tố theo khối `pref[b][v]` tốn bộ nhớ $`O(n\sqrt{n})`$. Để cắt bộ nhớ xuống $O(n)$ (kỹ thuật chuẩn trong OI Trung Quốc):
1. Nén tọa độ các giá trị về $[0, n-1]$. Với mỗi giá trị $v$, lưu vector đã sắp xếp `pos[v]` gồm toàn bộ chỉ số có $a[i] = v$, và lưu hạng `rk[i]` của mỗi chỉ số trong `pos[a[i]]`.
2. Chỉ tiền xử lý `mode_cnt[b1][b2]` (tần suất lớn nhất trong các khối $`b_1 \dots b_2`$) trong thời gian $`O(n \cdot (n/B)) = O(n\sqrt{n})`$ và bộ nhớ $`O((n/B)^2) = O(n)`$.
3. Để trả lời $[l, r]$: khởi tạo `ans = mode_cnt[bl+1][br-1]`.
   - Với mỗi $i$ thuộc **khối lẻ trái**: khi `rk[i] + ans < pos[a[i]].size()` và `pos[a[i]][rk[i] + ans] <= r`, tăng `ans`.
   - Với mỗi $i$ thuộc **khối lẻ phải**: khi `rk[i] - ans >= 0` và `pos[a[i]][rk[i] - ans] >= l`, tăng `ans`.
4. **Chứng minh khấu hao:** `ans` chỉ có thể tăng tối đa $`|S_{\text{part}}| \le 2B`$ lần trong suốt truy vấn! Mỗi vòng lặp `while` hoặc làm tăng `ans` (tối đa $2B$ lần tổng cộng) hoặc dừng ngay lập tức (tối đa $2B$ lần tổng cộng). Do đó mỗi truy vấn chạy trong **thời gian trường hợp xấu nhất** $`O(B) = O(\sqrt{n})`$ và **tổng bộ nhớ** $O(n)$. $`\blacksquare`$

---

### 3.5 Độ phức tạp Thuật toán Mo & Tương đương Cây khung nhỏ nhất Manhattan (莫涛 2010)

#### Định lý 3.4 (Kích thước khối tối ưu của Thuật toán Mo cơ bản)

Cho mảng độ dài $n$ và $m$ truy vấn ngoại tuyến $`[l_i, r_i]`$, sắp xếp truy vấn theo $`(\lfloor l_i / B \rfloor,\ r_i)`$. Tổng số bước dịch chuyển con trỏ là:

```math
M(B) = \underbrace{\sum_{b=0}^{\lceil n/B \rceil - 1} n}_{\text{quét } r \text{ đơn điệu mỗi khối}} + \underbrace{m \cdot B}_{\text{dịch } l \text{ trong khối}} + \underbrace{\lceil n/B \rceil \cdot 2B}_{\text{chuyển khối}} \le \frac{n^2}{B} + mB + 2n.
```

Theo AM-GM, $`\frac{n^2}{B} + mB \ge 2n\sqrt{m}`$, đạt dấu bằng tại:

```math
B^* = \max\!\left(1,\ \left\lfloor \frac{n}{\sqrt{m}} \right\rfloor\right) \implies M(B^*) = O(n\sqrt{m}). \qquad \blacksquare
```

*(Góc nhìn hình học — 莫涛, 2010年国家集训队作业《小Z的袜子》):* Ánh xạ mỗi truy vấn $`[l_i, r_i]`$ thành một điểm $`p_i = (l_i, r_i) \in [1, n]^2`$. Chuyển từ truy vấn $i$ sang truy vấn $j$ tốn đúng $`|l_i - l_j| + |r_i - r_j| = \|p_i - p_j\|_1`$ bước dịch con trỏ. Vì vậy, thứ tự truy vấn tối ưu bị chặn dưới bởi **Cây khung nhỏ nhất khoảng cách Manhattan (曼哈顿距离最小生成树)** của $`\{p_1, \dots, p_m\}`$. Bằng lập luận đóng gói (packing argument) kinh điển trên lưới $`[1, n]^2`$, $m$ điểm trên lưới $`n \times n`$ có thể có khoảng cách $`L_1`$ nhỏ nhất giữa hai điểm bất kỳ là $`\Omega(n / \sqrt{m})`$, chứng minh cận $`\Theta(n\sqrt{m})`$ là **chặt tiệm cận** đối với mọi thuật toán dịch con trỏ.

#### Định lý 3.5 (Thuật toán Mo 3D có cập nhật điểm / 带修改莫队)

Gắn thêm mốc thời gian $`t_i`$ (số cập nhật điểm trước truy vấn $i$) cho mỗi truy vấn, và sắp xếp theo $`(\lfloor l_i / B \rfloor,\ \lfloor r_i / B \rfloor,\ t_i)`$. Với $n$ phần tử, $q$ truy vấn và $c$ cập nhật:
- Bước dịch $L$: $`\le qB`$; bước dịch $R$: $`\le qB + \frac{n^2}{B}`$;
- Bước dịch $T$: với mỗi cặp trong tối đa $`\frac{n}{B} \cdot \frac{n}{B} = \frac{n^2}{B^2}`$ cặp `(khối L, khối R)`, $t$ quét đơn điệu trên $[0, c]$, tốn $`\le \frac{n^2 c}{B^2}`$.

Cân bằng $`qB = \frac{n^2 c}{B^2}`$ cho:

```math
B^* = \left(\frac{n^2 c}{q}\right)^{1/3} \implies T(B^*) = O\!\left(q^{2/3} n^{2/3} c^{1/3}\right).
```

Khi $`n \approx q \approx c`$, $`B^* = n^{2/3}`$ và tổng số bước dịch con trỏ là $`O(n^{5/3})`$. $`\blacksquare`$

---

### 3.6 Danh sách liên kết khối (块状链表 — 苏煜 2008/2009) & Sqrt Tree (OI Wiki)

- **Danh sách liên kết khối (苏煜, 2008/2009 《对块状链表的一点研究》):** Lưu dãy động dưới dạng danh sách liên kết các mảng dung lượng cố định với kích thước mục tiêu $`B = \Theta(\sqrt{n})`$. Duy trì hai bất biến (invariant) — **Tách khối (Split)** mỗi khi $`\text{sz}(u) > 2B`$ thành hai khối kích thước $`\approx B`$, và **Gộp khối (Merge)** hai khối kề nhau mỗi khi $`\text{sz}(u) + \text{sz}(v) \le B`$ — đảm bảo tại mọi thời điểm tồn tại tối đa $`2n/B = O(\sqrt{n})`$ khối (vì hai khối kề nhau bất kỳ luôn có tổng kích thước $> B$). Do đó định vị theo chỉ số, chèn đoạn, xóa đoạn và trích xuất xâu con đều chạy trong **thời gian trường hợp xấu nhất** $`O(\sqrt{n})`$, là giải pháp thân thiện bộ nhớ đệm, không cần phép xoay cây để thay thế Splay/Treap (NOI 2003 *Editor*).
- **Sqrt Tree (OI Wiki `ds/sqrt-tree`):** Hỗ trợ mọi **nửa nhóm kết hợp (associative semigroup)** $`\oplus`$ (không cần tính lũy đẳng hay nghịch đảo — dùng được cho nhân ma trận và tích modulo).
  - Chia $n$ thành $`\sqrt{n}`$ khối kích thước $`\sqrt{n}`$; tiền xử lý `prefix[i]` và `suffix[i]` trong từng khối trong $O(n)$, cộng với bảng `between[b1][b2]` trên các khối nguyên trong $`O((\sqrt{n})^2) = O(n)`$; đệ quy vào từng khối để xử lý truy vấn nội khối.
  - Hệ thức truy hồi $`T(n) = \sqrt{n} \cdot T(\sqrt{n}) + O(n)`$ có độ sâu $`O(\log \log n)`$, cho **thời gian xây dựng và bộ nhớ** $`O(n \log \log n)`$.
  - Đệm $n$ lên lũy thừa của $2$ cho phép tìm tầng cao nhất nơi $l$ và $r$ thuộc hai khối khác nhau trong $O(1)$ qua `std::bit_width(static_cast<unsigned>(l ^ r))`, trả lời truy vấn đoạn tĩnh trong $O(1)$ (tối đa 2 phép gộp: `suffix[l] ⊕ between[bl+1][br-1] ⊕ prefix[r]`). Cập nhật điểm tốn $`O(\sqrt{n})`$ nhờ một Sqrt Tree chỉ số trên $`\sqrt{n}`$ giá trị tổng hợp khối.

---

## 4. Biến thể, Mở rộng & Tối ưu hằng số

### 4.1 Hệ sinh thái Thuật toán Mo (Mo's Algorithm)

1. **Sắp xếp chẵn-lẻ (Odd-Even Parity Sort / 奇偶性排序):** Sắp xếp các truy vấn có $`\text{bel}[l]`$ lẻ theo $r$ tăng dần và $`\text{bel}[l]`$ chẵn theo $r$ giảm dần. Khi chuyển từ khối $b$ sang $b+1$, $r$ quét *ngược lại* thay vì nhảy ngang qua $[1, n]$, giảm thời gian chạy thực tế khoảng **30–50%**.
2. **Sắp xếp theo đường cong Hilbert (Hilbert Curve Ordering):** Sắp xếp truy vấn theo chỉ số đường cong Hilbert 2D của $(l, r)$. Đạt $`O(n\sqrt{m})`$ với tính cục bộ còn chặt hơn trên các phân bố truy vấn cụm/đối kháng (yêu cầu làm tròn $n$ lên lũy thừa của $2$).
3. **Thuật toán Mo quay lui (Rollback Mo's Algorithm / 回滚莫队 / 不删除莫队):** Thiết yếu khi `add(x)` tốn $O(1)$ (ví dụ tần suất lớn nhất hoặc khoảng cách lớn nhất giữa hai phần tử bằng nhau) nhưng `del(x)` phải dùng heap/set.
   - Trả lời các truy vấn cùng khối ($`r - l \le B`$) bằng vét cạn trong $O(B)$ rồi xóa trạng thái.
   - Gom các truy vấn còn lại theo $`\text{bel}[l]`$ và sắp xếp **nghiêm ngặt theo $r$ tăng dần** (*tuyệt đối không* dùng sắp xếp chẵn-lẻ!).
   - Cố định mốc `curR = R[b]`, `curL = R[b] + 1`. Mở rộng `curR` vĩnh viễn; chụp trạng thái `saved_ans = ans`; mở rộng `curL` sang trái tới `q.l`; ghi nhận đáp án; rồi hoàn tác `curL` về `R[b] + 1` và khôi phục `ans = saved_ans`.
4. **Thuật toán Mo trên cây (Tree Mo's / 树上莫队):** Trải phẳng cây bằng **Hành trình ngoặc Euler (括号序)** độ dài $2n$ (`in[u]` khi vào, `out[u]` khi ra). Với đường đi $(u, v)$ thỏa `in[u] <= in[v]`:
   - Nếu $`u = \text{LCA}(u, v)`$: truy vấn `[in[u], in[v]]`.
   - Ngược lại: truy vấn `[out[u], in[v]]` và **tạm thời bật/tắt** $`\text{LCA}(u, v)`$ trước khi đọc đáp án.
   - Duy trì `vis[u]` (đảo chẵn-lẻ): các đỉnh cây con ngoài đường đi xuất hiện hai lần và tự triệt tiêu; các đỉnh trên đường đi xuất hiện một lần.
5. **Thuật toán Mo ngoại tuyến cấp hai (Secondary Offline Mo's / 莫队二次离线 — lxl, 2018, Ynoi):** Khi mỗi bước dịch con trỏ $x$ tính đóng góp có tính hiệu tiền tố $f(x, [l, r]) = f(x, [1, r]) - f(x, [1, l-1])$ trong $O(k)$, Thuật toán Mo thường tốn $`O(n\sqrt{m}\cdot k)`$. Dịch $`r \to r'`$ tách thành $`\sum_{x=r+1}^{r'} f(x, [1, x-1])`$ (tiền xử lý trong $O(nk)$) trừ $`\sum_{x=r+1}^{r'} f(x, [1, l-1])`$ (gắn thành một tác vụ đoạn ngoại tuyến `[r+1, r']` tại tiền tố `l-1`). Một lần quét trái sang phải thực hiện $O(n)$ cập nhật và $`O(n\sqrt{m})`$ truy vấn $O(1)$ (qua phân khối tổng tiền tố), giảm độ phức tạp xuống **thời gian** $`O(n\sqrt{m} + nk)`$ và **bộ nhớ** $O(n+m)$.

### 4.2 Phân khối trên cây & Tái cấu trúc định kỳ

- **Phân khối cây Liên bang Hoàng gia (王室联邦分块, SCOI 2005 / OI Wiki `ds/tree-decompose`):** DFS với ngăn xếp lưu các đỉnh chưa gán khối. Sau khi thăm mỗi con $v$ của $u$, nếu ngăn xếp tăng thêm $`\ge B`$, lấy các đỉnh đó tạo khối mới với **thủ phủ (省会)** $u$. Gộp phần dư ở gốc vào khối cuối. Đảm bảo mọi khối có kích thước trong $[B, 3B]$ và tạo thành thành phần liên thông (cùng thủ phủ) có đường kính $`\le 3B`$.
- **Gom lô thao tác trên cây (CF 342E *Xenia and Tree*):** Lưu đệm tối đa $`B = \sqrt{q}`$ đỉnh mới tô đỏ. Truy vấn `dist(u)` = $`\min(\text{bfs\_dist}[u],\ \min_{v \in \text{buf}} \text{dist}_{\text{LCA}}(u, v))`$. Sau mỗi $B$ cập nhật, chạy một lần BFS đa nguồn $O(n)$ từ tất cả đỉnh đỏ và xóa bộ đệm. Dùng Euler-tour + Sparse Table LCA $O(1)$ cho $`O((n + q)\sqrt{q})`$.
- **Con trỏ nhảy thoát khối (CF 13E *Holes*):** Với mỗi chỉ số $i$, tiền xử lý `next_out[i]` (chỉ số đầu tiên bên ngoài `bel[i]`), `steps[i]` (số bước nhảy để thoát `bel[i]`) và `last[i]` (chỉ số hợp lệ cuối cùng trước khi thoát). Cập nhật điểm chỉ xây dựng lại duy nhất khối `bel[i]` từ phải sang trái trong $`O(\sqrt{n})`$; truy vấn nhảy qua từng khối trong $`O(\sqrt{n})`$.

### 4.3 Tối ưu hằng số & Bộ nhớ đệm (`C++23` / `GCC` 14)

1. **Loại bỏ `/` và `%` trong vòng lặp nóng:** Phép chia nguyên tốn ~15–40 chu kỳ CPU trên x86-64. Hãy tiền xử lý `bel[i]`, `L[b]`, `R[b]` một lần, hoặc dùng hằng số lũy thừa của 2 tại thời điểm biên dịch `constexpr int B = 256;` (`i >> 8`, `i & 255`) khi $`n \approx 10^5`$.
2. **Xây dựng lại khối lẻ bằng trộn sắp xếp (Merge-Sort) trong** $O(B)$: Khi cập nhật một đoạn lẻ `[l, r]` trong khối đã sắp xếp (Mẫu A bên dưới), các phần tử bị sửa vẫn giữ nguyên thứ tự tương đối với nhau, và các phần tử không bị sửa cũng vậy! Tách khối đã sắp xếp thành hai danh sách đã có thứ tự (`touched`, `untouched`) trong $O(B)$ rồi gọi `std::merge` trong $O(B)$ thay vì `std::sort` ($`O(B \log B)`$).
3. **Tránh bảng QHĐ 2 chiều $`O(n\sqrt{n})`$ (Hàng rào chống MLE):** Trong các bài ngưỡng bước nhảy như CF 103D ($`n = 3 \cdot 10^5`$), lưu `dp[n][B]` kiểu `int64_t` ngốn $`\sim 1.3\text{ GB}`$ (MLE). Thay vào đó, hãy **gom các truy vấn bước nhỏ ngoại tuyến theo bước nhảy** $`b \le B`$ và tái sử dụng một mảng 1 chiều duy nhất kích thước $n$ (bộ nhớ $O(n)$).
4. **Ma trận quyết định — Khi nào dùng Chia căn so với cấu trúc khác:**

| Kịch bản | Lựa chọn tốt nhất | Lý do |
| :--- | :--- | :--- |
| Vị nhóm kết hợp + nhãn lười phân phối (Cộng đoạn + Max/Tổng đoạn) | **Segment Tree / Fenwick** | $`O(\log n)`$ thắng gọn $`O(\sqrt{n})`$ |
| Truy vấn đoạn không thể gộp (Yếu vị đoạn, Cộng đoạn + Đếm $< x$, Nhảy khối) | **Mảng phân khối (分块)** | Segment Tree không thể gộp trong $O(1)$ |
| Truy vấn đoạn ngoại tuyến với thêm/xóa đầu mút $O(1)$ | **Thuật toán Mo** | $`O(n\sqrt{m})`$, mã ngắn gọn, xử lý được thống kê không tách gộp được |
| Ngưỡng bước nhảy / Mô-đun / Bậc đồ thị / Tần suất | **Phân loại nặng-nhẹ (根号分治)** | Tách thành hai chế độ $`O(\sqrt{n})`$ tầm thường |
| Cập nhật động trực tuyến + truy vấn toàn cục đắt (vd khoảng cách ngắn nhất trên cây) | **Chia khối theo thời gian (定期重构)** | Tránh gánh nặng cài đặt Centroid động / LCT |
| Truy vấn nửa nhóm tĩnh (không lũy đẳng, vd tích ma trận mod $M$) trong $O(1)$ | **Sqrt Tree** | Xây dựng $`O(n\log\log n)`$, truy vấn $O(1)$ |

---

## 5. Cài đặt chuẩn mẫu (`C++23`) & Hàng rào tránh bẫy

### Mẫu A: Mảng phân khối — Cập nhật đoạn cộng thêm & Truy vấn đoạn đếm $< x$ (Xây dựng lại bằng trộn trong $O(B)$)

Minh họa biên khối không dùng phép chia, bảo vệ tường minh nhánh `bl == br`, dịch nhãn lười (lazy tag), và xây dựng lại khối lẻ trong $O(B)$ bằng `std::merge` hai chiều.

```cpp
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <vector>

struct SortedBlockArray {
    int n, B, num_blocks;
    std::vector<int64_t> a, lazy;
    std::vector<int> bel, L, R;
    // Lưu cặp (giá trị, chỉ số gốc) đã sắp xếp tăng dần theo giá trị trong từng khối
    std::vector<std::vector<std::pair<int64_t, int>>> sorted_blk;

    explicit SortedBlockArray(const std::vector<int64_t>& init)
        : n(static_cast<int>(init.size())), a(init) {
        // Kích thước khối tối ưu B = sqrt(n * log2(n)) cho xây lại O(B) và truy vấn O((n/B) log B)
        double lg = std::max(1.0, std::log2(std::max(2, n)));
        B = std::max(1, static_cast<int>(std::sqrt(n * lg)));
        num_blocks = (n + B - 1) / B;

        bel.resize(n);
        L.resize(num_blocks);
        R.resize(num_blocks);
        lazy.assign(num_blocks, 0);
        sorted_blk.resize(num_blocks);

        for (int b = 0; b < num_blocks; ++b) {
            L[b] = b * B;
            R[b] = std::min(n - 1, (b + 1) * B - 1);
            sorted_blk[b].reserve(R[b] - L[b] + 1);
            for (int i = L[b]; i <= R[b]; ++i) {
                bel[i] = b;
                sorted_blk[b].emplace_back(a[i], i);
            }
            std::ranges::sort(sorted_blk[b]);
        }
    }

    // Xây dựng lại khối lẻ [l, r] += delta trong O(B) bằng phép trộn
    void add_partial(int b, int l, int r, int64_t delta) {
        for (int i = l; i <= r; ++i) a[i] += delta;
        std::vector<std::pair<int64_t, int>> touched, untouched;
        touched.reserve(r - l + 1);
        untouched.reserve(sorted_blk[b].size() - (r - l + 1));

        for (auto [val, idx] : sorted_blk[b]) {
            if (idx >= l && idx <= r) {
                touched.emplace_back(val + delta, idx);
            } else {
                untouched.emplace_back(val, idx);
            }
        }
        sorted_blk[b].clear();
        std::ranges::merge(touched, untouched, std::back_inserter(sorted_blk[b]));
    }

    // Cộng delta vào a[l..r] (đánh chỉ số từ 0, đoạn đóng)
    void range_add(int l, int r, int64_t delta) {
        int bl = bel[l], br = bel[r];
        if (bl == br) { // QUAN TRỌNG: tránh cập nhật lặp khi cùng một khối
            add_partial(bl, l, r, delta);
            return;
        }
        add_partial(bl, l, R[bl], delta);
        for (int b = bl + 1; b < br; ++b) lazy[b] += delta;
        add_partial(br, L[br], r, delta);
    }

    // Đếm số chỉ số i trong [l..r] có giá trị thực < x
    int range_count_less(int l, int r, int64_t x) const {
        int bl = bel[l], br = bel[r], res = 0;
        if (bl == br) { // QUAN TRỌNG: tránh đếm lặp khi cùng một khối
            int64_t thresh = x - lazy[bl];
            for (int i = l; i <= r; ++i) res += (a[i] < thresh);
            return res;
        }
        int64_t tl = x - lazy[bl];
        for (int i = l; i <= R[bl]; ++i) res += (a[i] < tl);

        for (int b = bl + 1; b < br; ++b) {
            int64_t tb = x - lazy[b];
            auto it = std::ranges::lower_bound(
                sorted_blk[b], std::pair<int64_t, int>{tb, -1});
            res += static_cast<int>(it - sorted_blk[b].begin());
        }

        int64_t tr = x - lazy[br];
        for (int i = L[br]; i <= r; ++i) res += (a[i] < tr);
        return res;
    }
};
```

### Mẫu B: Thuật toán Mo cơ bản (Sắp xếp chẵn-lẻ) + Phân khối miền giá trị $`O(1)/O(\sqrt{V})`$

Minh họa kích thước khối tối ưu $`B = \max(1, \lfloor n / \sqrt{m} \rfloor)`$, sắp xếp chẵn-lẻ, thứ tự con trỏ **mở rộng trước khi thu hẹp** nghiêm ngặt, biến tích lũy 64-bit (mô hình CF 86D), và cấu trúc `ValueRangeBlock` tái sử dụng được cho truy vấn phần tử nhỏ thứ $k$ mà không tốn nhân tử $`\log n`$.

```cpp
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <vector>

struct ValueRangeBlock {
    int V, B, num_blocks;
    std::vector<int> cnt, bcnt, bel, L, R;

    explicit ValueRangeBlock(int max_val) : V(max_val) {
        B = std::max(1, static_cast<int>(std::sqrt(V)));
        num_blocks = (V + B - 1) / B;
        cnt.assign(V, 0);
        bcnt.assign(num_blocks, 0);
        bel.resize(V);
        L.resize(num_blocks);
        R.resize(num_blocks);
        for (int b = 0; b < num_blocks; ++b) {
            L[b] = b * B;
            R[b] = std::min(V - 1, (b + 1) * B - 1);
            for (int v = L[b]; v <= R[b]; ++v) bel[v] = b;
        }
    }

    // Cập nhật điểm O(1)
    void add(int v, int delta) {
        cnt[v] += delta;
        bcnt[bel[v]] += delta;
    }

    // Tìm giá trị nhỏ thứ k (đánh số từ 1) trong O(sqrt(V))
    int kth(int k) const {
        for (int b = 0; b < num_blocks; ++b) {
            if (k > bcnt[b]) {
                k -= bcnt[b];
            } else {
                for (int v = L[b]; v <= R[b]; ++v) {
                    if (k <= cnt[v]) return v;
                    k -= cnt[v];
                }
            }
        }
        return -1;
    }
};

struct MoQuery {
    int l, r, id, blk;
};

// Tính sum(cnt[v]^2 * v) trên [l, r] (đánh chỉ số từ 0, mô hình CF 86D)
std::vector<int64_t> solve_mo_power(
    const std::vector<int>& a,
    const std::vector<std::pair<int, int>>& raw_queries,
    int max_val) {
    int n = static_cast<int>(a.size());
    int m = static_cast<int>(raw_queries.size());
    if (m == 0) return {};

    // Kích thước khối tối ưu B = max(1, floor(n / sqrt(m)))
    int B = std::max(1, static_cast<int>(n / std::sqrt(static_cast<double>(m))));
    std::vector<MoQuery> qs(m);
    for (int i = 0; i < m; ++i) {
        auto [l, r] = raw_queries[i];
        qs[i] = {l, r, i, l / B};
    }

    // Sắp xếp chẵn-lẻ (tăng tốc quét con trỏ r khoảng 30-50%)
    std::ranges::sort(qs, [](const MoQuery& x, const MoQuery& y) {
        if (x.blk != y.blk) return x.blk < y.blk;
        return (x.blk & 1) ? (x.r > y.r) : (x.r < y.r);
    });

    std::vector<int64_t> cnt(max_val + 1, 0);
    std::vector<int64_t> ans(m, 0);
    int64_t cur_ans = 0;

    auto add = [&](int idx) {
        int v = a[idx];
        cur_ans += (2 * cnt[v] + 1) * v;
        ++cnt[v];
    };
    auto del = [&](int idx) {
        int v = a[idx];
        --cnt[v];
        cur_ans -= (2 * cnt[v] + 1) * v;
    };

    int curL = 0, curR = -1;
    for (const auto& q : qs) {
        // QUAN TRỌNG: Luôn MỞ RỘNG trước khi THU HẸP để giữ bất biến curL <= curR + 1
        while (curL > q.l) add(--curL);
        while (curR < q.r) add(++curR);
        while (curL < q.l) del(curL++);
        while (curR > q.r) del(curR--);
        ans[q.id] = cur_ans;
    }
    return ans;
}
```

### Danh sách kiểm tra Bẫy & Bất biến (Chuyên biệt theo lịch sử verdict của `Raiden_Shougun`)

- **Hàng rào chống `WRONG_ANSWER` (52/126 verdict lịch sử):**
  1. **Nhánh cùng khối (`if (bl == br)`):** Luôn xử lý `bl == br` trong một vòng lặp duy nhất rồi `return`. Không bao giờ để rơi xuống cả hai vòng lặp khối lẻ trái và phải.
  2. **Thứ tự Mở rộng trước Thu hẹp của Thuật toán Mo:** Luôn chạy `curL > q.l` và `curR < q.r` *trước* `curL < q.l` và `curR > q.r`. Nếu không, trạng thái tạm thời `curL > curR + 1` sẽ đẩy `cnt[v]` xuống âm và làm hỏng `cur_ans`.
  3. **Chỉ số XOR tiền tố (CF 617E):** Đoạn con $[l, r]$ có XOR là $`P_r \oplus P_{l-1}`$, nên truy vấn Mo chạy trên $[l-1, r]$ với `curL = 0, curR = -1` (không bao giờ quên chỉ số `0`!).
  4. **Tràn số 64-bit:** Luôn dùng `int64_t` cho `cnt[v] * cnt[v] * v`, tổng có trọng số `k * a[i]` và các nhãn lười.
  5. **Bẫy chẵn-lẻ trong Thuật toán Mo quay lui:** Không bao giờ áp dụng sắp xếp chẵn-lẻ trong Thuật toán Mo quay lui — `r` *bắt buộc* phải tăng đơn điệu trong mọi khối của `l`.
- **Hàng rào chống `RUNTIME_ERROR` (4/126):**
  1. **Chặn dưới kích thước khối:** Luôn viết `B = std::max(1, ...)` để `l / B` không bao giờ chia cho 0 khi $`m > n^2`$ hoặc $n = 1$.
  2. **Nén tọa độ / Lọc giá trị:** Trong các bài như CF 220B nơi $`a_i \le 10^9`$ nhưng chỉ các giá trị $`a_i \le n`$ mới có thể hợp lệ, hãy bỏ qua các giá trị $> n$ trước khi truy cập `cnt[v]`.
- **Hàng rào chống `TIME_LIMIT_EXCEEDED` (4/126) & `MEMORY_LIMIT_EXCEEDED` (1/126):**
  1. **Nhập/xuất nhanh:** Luôn thêm `std::ios::sync_with_stdio(false); std::cin.tie(nullptr);` và dùng `'\n'` thay vì `std::endl`.
  2. **Gom bước nhảy ngoại tuyến:** Không bao giờ cấp phát `int64_t dp[300005][600]` (~1.4 GB MLE); hãy gom các truy vấn bước nhỏ ngoại tuyến theo bước nhảy $b$ để giữ bộ nhớ ở mức $O(n)$.
  3. **Quy trình kiểm thử sinh test ngẫu nhiên (stress test) 5 phút:** Trước khi nộp bất kỳ lời giải mảng phân khối hay Thuật toán Mo nào, hãy chạy 2.000 test nhỏ ngẫu nhiên ($`n \in [1, 25], q \in [1, 40]`$) đối chiếu với thuật toán vét cạn (brute-force) $O(nq)$, ưu tiên sinh nhiều trường hợp `l == r`, `bl == br`, `bl + 1 == br`, và các chỉ số biên `0`, `n - 1`.

---

## 6. Bộ bài tập tuyển chọn theo chủ đề (Lộ trình luyện tập cá nhân hóa)

Toàn bộ **14 bài toán** bên dưới đều đã được xác minh **chưa giải** so với `data/cf_profile.json` (`solved_problem_ids` — không trùng lặp; bài `455D` đã giải được loại trừ rõ ràng). Hãy luyện tuần tự từ Tầng 1 → Tầng 2 → Tầng 3.

### Tầng 1: Nền tảng / Khởi động (Dưới khung mục tiêu)

| Bài toán | Rating | Biến thể / Kỹ thuật con | Gợi ý khởi đầu 1 dòng (không lộ lời giải) |
| :--- | :---: | :--- | :--- |
| [1198B — Welfare State](https://codeforces.com/problemset/problem/1198/B) | 1600 | Khởi động nhãn lười max theo khối (đối chiếu với hậu tố max) | Duy trì một nhãn lười chặn dưới `lazy_max` cho từng khối, và chỉ đẩy xuống các phần tử trong khối ngay trước khi gán điểm. |

### Tầng 2: Trọng tâm mục tiêu (`1800–2000` + Cầu nối `2100`)

| Bài toán | Rating | Biến thể / Kỹ thuật con | Gợi ý khởi đầu 1 dòng (không lộ lời giải) |
| :--- | :---: | :--- | :--- |
| [220B — Little Elephant and Array](https://codeforces.com/problemset/problem/220/B) | 1800 | Nhập môn Thuật toán Mo + lọc giá trị | Bỏ qua mọi $`a_i > n`$ (không bao giờ xuất hiện đủ $`a_i`$ lần), rồi duy trì điều kiện `cnt[v] == v` dưới các bước dịch con trỏ Mo $O(1)$. |
| [1921F — Sum of Progression](https://codeforces.com/problemset/problem/1921/F) | 1900 | Phân loại nặng-nhẹ theo bước nhảy ($`d \le B`$ vs $d > B$) | Với $`d \le \sqrt{n}`$, tiền xử lý cả tổng tiền tố thường lẫn tổng tiền tố có trọng số theo từng lớp đồng dư mod $d$; vét cạn khi $`d > \sqrt{n}`$. |
| [797E — Array Queries](https://codeforces.com/problemset/problem/797/E) | 2000 | Phân loại nặng-nhẹ theo ngưỡng bước nhảy + QHĐ ngược | Tiền xử lý `dp[p][k]` theo chiều ngược cho mọi $`k \le \sqrt{n}`$ trong $`O(n\sqrt{n})`$, và mô phỏng bước nhảy trực tiếp khi $`k > \sqrt{n}`$. |
| [103D — Time to Raid Cowavans](https://codeforces.com/problemset/problem/103/D) | 2100 | Chia căn bước nhảy ngoại tuyến bộ nhớ $O(n)$ (chống MLE) | Sắp xếp/gom các truy vấn có $`b \le \sqrt{n}`$ theo $b$ và tái sử dụng một mảng tổng hậu tố 1 chiều để giữ bộ nhớ ở mức $O(n)$ thay vì $`O(n\sqrt{n})`$. |
| [1207F — Remainder Problem](https://codeforces.com/problemset/problem/1207/F) | 2100 | Phân loại nặng-nhẹ theo mô-đun động | Duy trì `ans[m][r]` cho mọi $`m \le \sqrt{n}`$ ở mỗi cập nhật điểm, và cộng trực tiếp theo bước nhảy $x$ khi $`x > \sqrt{n}`$. |

### Tầng 3: Nâng cao / Cấp độ Olympic (`2200–3000`)

| Bài toán | Rating | Biến thể / Kỹ thuật con | Gợi ý khởi đầu 1 dòng (không lộ lời giải) |
| :--- | :---: | :--- | :--- |
| [86D — Powerful array](https://codeforces.com/problemset/problem/86/D) | 2200 | Thuật toán Mo kinh điển (`int64_t` + sắp xếp chẵn-lẻ) | Nhận xét $`(c+1)^2 - c^2 = 2c + 1`$ cho công thức cập nhật $O(1)$; dùng `B = n / sqrt(m)` và sắp xếp chẵn-lẻ. |
| [617E — XOR and Favorite Number](https://codeforces.com/problemset/problem/617/E) | 2200 | Thuật toán Mo trên mảng XOR tiền tố (chỉ số `[l-1, r]`) | Biến đổi XOR đoạn con thành đếm cặp $(i, j)$ trong $[l-1, r]$ có $`P_i \oplus P_j = k`$, và chú ý thứ tự `add`/`del` khi $k = 0$. |
| [1580C — Train Maintenance](https://codeforces.com/problemset/problem/1580/C) | 2200 | Chia căn theo chu kỳ ($`x+y \le B`$ vs $> B$) | Phân loại tàu theo chu kỳ $P = x + y$: cập nhật thùng mô-đun `cnt[P][day % P]` khi $`P \le B`$, và đánh dấu mảng hiệu khi $P > B$. |
| [342E — Xenia and Tree](https://codeforces.com/problemset/problem/342/E) | 2400 | Chia khối theo thời gian (gom lô + BFS đa nguồn) | Lưu đệm tối đa $`\sqrt{q}`$ đỉnh đỏ mới, kiểm tra mỗi truy vấn với `bfs_dist[u]` cùng khoảng cách LCA tới bộ đệm, và chạy lại BFS khi đầy. |
| [375D — Tree and Queries](https://codeforces.com/problemset/problem/375/D) | 2400 | Thuật toán Mo trên Euler-tour cây con + tần suất của tần suất | Trải phẳng cây con thành `[tin[v], tout[v]]` và duy trì `ge[c]` = số màu có tần suất $`\ge c`$ trong $O(1)$ mỗi bước dịch. |
| [940F — Machine Learning](https://codeforces.com/problemset/problem/940/F) | 2600 | Thuật toán Mo 3D có cập nhật điểm ($`B = n^{2/3}`$) + cận MEX | Nén tọa độ toàn bộ giá trị ban đầu và cập nhật, chạy Thuật toán Mo 3D, rồi quét tuyến tính tìm MEX — giá trị MEX không bao giờ vượt quá $`\sqrt{2n}`$. |
| [13E — Holes](https://codeforces.com/problemset/problem/13/E) | 2700 | Con trỏ nhảy thoát khối (`next_out`, `steps`, `last`) | Tiền xử lý vị trí đầu tiên mỗi chỉ số thoát khỏi khối của nó và số bước nhảy cần thiết; cập nhật điểm chỉ xây lại một khối từ phải sang trái. |
| [1446D2 — Frequency Problem (Hard)](https://codeforces.com/problemset/problem/1446/D2) | 3000 | Phân loại nặng-nhẹ theo tần suất ($`\text{freq} > \sqrt{n}`$ vs $`\le \sqrt{n}`$) | Chứng minh yếu vị toàn cục $M$ bắt buộc nằm trong nhóm các yếu vị hòa nhau; xử lý ứng viên $`\text{freq} > \sqrt{n}`$ bằng tổng tiền tố và $`\le \sqrt{n}`$ bằng hai con trỏ. |

---

## 7. Trích dẫn nguồn sơ cấp

### 7.1 OI Wiki (Tài liệu tham chiếu chuẩn sơ cấp)

1. **Chia căn / Mảng phân khối (分块思想 / 块状数组):** `https://oi-wiki.org/ds/decompose/` và `https://oi-wiki.org/ds/block-array/`
2. **Danh sách liên kết khối (块状链表):** `https://oi-wiki.org/ds/block-list/`
3. **Sqrt Tree (根号树):** `https://oi-wiki.org/ds/sqrt-tree/`
4. **Phân khối trên cây (树分块 / 王室联邦分块):** `https://oi-wiki.org/ds/tree-decompose/`
5. **Tổng quan Thuật toán Mo & Thuật toán Mo cơ bản (莫队算法):** `https://oi-wiki.org/misc/mo-algo/` và `https://oi-wiki.org/misc/mo-algo-intro/`
6. **Thuật toán Mo có cập nhật điểm (带修改莫队):** `https://oi-wiki.org/misc/mo-algo-with-update/`
7. **Thuật toán Mo quay lui (回滚莫队):** `https://oi-wiki.org/misc/mo-algo-rollback/`
8. **Thuật toán Mo trên cây (树上莫队):** `https://oi-wiki.org/misc/mo-algo-tree/`
9. **Thuật toán Mo ngoại tuyến cấp hai (莫队二次离线):** `https://oi-wiki.org/misc/mo-algo-secondary-offline/`

### 7.2 Tuyển tập bài báo Đội tuyển Quốc gia Trung Quốc (国家集训队论文 / NOI & IOI China)

1. **王悦同 (Wang Yuetong), 2014:** 《根号算法——不只是分块》, *2014年NOI国家集训队论文* — Hệ thống hóa phân loại nặng-nhẹ theo ngưỡng (bước nhảy/mô-đun, định hướng bậc đồ thị, tần suất/kích thước, gom lô thời gian).
2. **徐明宽 (Xu Mingkuan), 2017:** 《非常规大小分块算法初探》, *2017年IOI中国国家候选队论文集 (CTSC 2017)* — Kích thước khối phi chuẩn tổng quát $`B^* = \Theta((C n^\beta / A)^{1/(\alpha+\beta)})`$ và tối ưu hằng số đa tầng.
3. **苏煜 (Su Yu), 2008/2009:** 《对块状链表的一点研究》, *2008年信息学国家集训队论文* — Bất biến tách/gộp $[B/2, 2B]$ chính quy và phân tích trường hợp xấu nhất $`O(\sqrt{n})`$ của Danh sách liên kết khối.
4. **罗剑桥 (Luo Jianqiao), 2013:** 《浅谈分块思想在一类数据处理问题中的应用》, *2013年NOI国家集训队论文* — Bổ đề tập ứng viên yếu vị đoạn trực tuyến và phân khối trên miền giá trị.
5. **王子昱 (Wang Ziyu), 2013:** 《分块方法的应用》, *2013年NOI国家集训队论文* — Ứng dụng phân khối cho yếu vị đoạn và các truy vấn dãy không thể gộp.
6. **许昊然 (Xu Haoran / Claris), 2013:** 《浅谈数据结构题的几个非经典解法》, *2013年NOI国家集训队论文* — Đối chiếu tái cấu trúc định kỳ (定期重构) với phân nhóm nhị phân, tìm kiếm nhị phân song song và chia để trị CDQ.
7. **莫涛 (Mo Tao), 2010:** *2010年NOI国家集训队作业* (`小Z的袜子`, BZOJ 2038 / Luogu P1494) — Giới thiệu Thuật toán Mo và sự tương đương hình học với Cây khung nhỏ nhất khoảng cách Manhattan.
8. **lxl (刘承奥), 2018:** *Ynoi / 第十四分块* (Luogu P4887) — Thuật toán Mo ngoại tuyến cấp hai (thời gian $`O(n\sqrt{m} + nk)`$, bộ nhớ $O(n+m)$).

### 7.3 Codeforces API & Bộ bài toán chính thức

- **Tài liệu Codeforces API:** `https://codeforces.com/apiHelp`
- **Các bài toán được trích dẫn:** `1198B`, `220B`, `1921F`, `797E`, `103D`, `1207F`, `86D`, `617E`, `1580C`, `342E`, `375D`, `940F`, `13E`, `1446D2` (toàn bộ đã xác minh chưa giải so với `data/cf_profile.json`; bài `455D` đã giải được loại trừ rõ ràng).

### 7.4 Đối chiếu quốc tế

- **CP-Algorithms — Sqrt Decomposition:** `https://cp-algorithms.com/data_structures/sqrt_decomposition.html`
- **CP-Algorithms — Sqrt Tree:** `https://cp-algorithms.com/data_structures/sqrt_tree.html`
- **USACO Guide — Square Root Decomposition (Platinum):** `https://usaco.guide/plat/sqrt`
