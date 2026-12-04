# Báo cáo Thuật toán Chuyên sâu: Cây phân đoạn (Segment Tree / 线段树)

- **Ngày tạo (UTC):** 2026-12-02
- **Tài khoản mục tiêu:** `Raiden_Shougun` (Rating **1764**, Expert; Khoảng luyện tập mục tiêu **1800–2000**; Ngôn ngữ ưu tiên **C++23 (GCC 14-64, msys2)**)
- **Ghi chú nghiên cứu:** [segment-trees.md](../research/segment-trees.md)
- **Bản chụp hồ sơ:** `data/cf_profile.md`

---

## 1. Bối cảnh Tổng quan & Cá nhân hóa

### 1.1 Vì sao Cây phân đoạn (Segment Tree) là Ưu tiên Số 1 đối với `Raiden_Shougun`

Bản chụp hồ sơ của bạn (`data/cf_profile.md`) cho thấy đà thăng tiến rất nhanh — năm kỳ thi liên tiếp tăng rating từ 1240 lên **1764 (Expert)**, nổi bật với hạng 154 tại Codeforces Round 1137 (Div. 2). Để bứt phá lên ngưỡng **Candidate Master (1900+)**, yếu tố then chốt là biến các bài cấu trúc dữ liệu mức 1800–2000 ở vị trí Div. 2 D/E thành những lần `AC` dứt điểm ngay từ lượt nộp đầu tiên.

Trong mục `Weak / Under-Practiced Core Tags`, **`segment trees` đứng hạng #1 (`solved=0`)** do Codeforces thường gom các bài cây phân đoạn vào nhãn rộng hơn là `data structures` (nơi bạn đã giải 14 bài). Đáng chú ý là lịch sử bài đã giải của bạn đã có tới ba bài cây phân đoạn độ khó rất cao: `438D` (2300, lấy dư trên đoạn cắt tỉa theo thế năng), `526F` (3000, cộng đoạn + đếm giá trị nhỏ nhất) và `997E` (3000, tổng số lượng phần tử nhỏ nhất lịch sử). Điều này bộc lộ một sự mất cân đối quan trọng:

- **Điểm mạnh:** Nền tảng toán học và tư duy thuật toán vững vàng (29 bài `greedy`, 25 bài `math`, 18 bài `constructive algorithms`, cùng các bài đỉnh cao mức 2300–3000).
- **Điểm nghẽn:** **Độ ổn định khi cài đặt dưới áp lực phòng thi.** Trong 126 lượt nộp gần nhất, **`WRONG_ANSWER` chiếm tới 52 lượt (41.3%)**, gần như ngang bằng tỷ lệ 1:1 với `OK` (61), bên cạnh `RUNTIME_ERROR` (4), `TIME_LIMIT_EXCEEDED` (4) và `MEMORY_LIMIT_EXCEEDED` (1).

### 1.2 Mục tiêu Huấn luyện của Báo cáo này

1. **Thống nhất nền tảng lý thuyết** thông qua khung đại số vị nhóm/tự đồng cấu của OI Wiki và các bài báo Đội tuyển Quốc gia Trung Quốc (Zhang Kunwei 2010, Ji Ruyi 2016, Ren Xuandi 2018) để mọi biến thể cây phân đoạn đều được suy dẫn từ nguyên lý gốc thay vì các mẹo chắp vá.
2. **Triệt tiêu lỗi `WRONG_ANSWER` / `RUNTIME_ERROR` / `TIME_LIMIT_EXCEEDED` / `MEMORY_LIMIT_EXCEEDED`** bằng bộ mã mẫu **C++23** (`GCC 14-64`) sạch, dễ tái sử dụng cùng danh sách kiểm tra bất biến (invariant) thiết kế riêng cho lịch sử phán quyết của bạn.
3. **Cung cấp lộ trình 12 bài tập không trùng lặp** trải đều từ Nền tảng (1600–1700), Trọng tâm mục tiêu (1800–2000) đến Nâng cao (2100–2600), loại trừ tuyệt đối toàn bộ 61 mã bài trong `solved_problem_ids` (bao gồm `438D`, `526F` và `997E`).

---

## 2. Trực giác Tăng tiến (Mô hình hóa Theo Gợi ý)

Trước khi vội vàng viết khuôn mẫu cây phân đoạn, hãy phân tích mọi bài toán truy vấn đoạn qua bốn bước tiếp cận **theo gợi ý (hint-first)**:

1. **Nhận xét 1 (Vì sao các cấu trúc tĩnh thất bại):** Mảng cộng dồn (prefix sum) trả lời truy vấn đoạn tĩnh trong $O(1)$, còn Bảng thưa (Sparse Table) trả lời các truy vấn tĩnh có tính lũy đẳng ($`\min, \max, \gcd`$) trong $O(1)$, nhưng chỉ một thao tác cập nhật điểm cũng làm vô hiệu $O(n)$ giá trị đã tính trước. Ngược lại, cập nhật trực tiếp trên mảng tốn $O(1)$ nhưng truy vấn đoạn lại tốn $O(n)$.
2. **Nhận xét 2 (Phân cấp đoạn nhị phân):** Chia đệ quy đoạn $[1, n]$ tại trung điểm $`m = \lfloor (l+r)/2 \rfloor`$ cho đến các đoạn đơn vị $[i, i]$. Bất kỳ điểm nào cũng chỉ thuộc về $`O(\log n)`$ đoạn tổ tiên (nên cập nhật điểm chỉ tác động lên $`O(\log n)`$ nút), và bất kỳ đoạn truy vấn $[L, R]$ nào cũng phân rã thành $`O(\log n)`$ đoạn chuẩn tắc rời nhau (nên truy vấn đoạn chỉ cần gộp $`O(\log n)`$ thông tin tóm tắt đã tính sẵn).
3. **Nhận xét 3 (Hai Câu hỏi Đại số Cốt lõi):**
   - **Câu hỏi về phép gộp (Vị nhóm / Monoid):** *Nếu đã biết thông tin tóm tắt của $[l, m]$ và $[m+1, r]$, ta cần lưu thêm trạng thái tối thiểu nào để tính được thông tin tóm tắt của $[l, r]$ trong $O(1)$?*
   - **Câu hỏi về cập nhật trì hoãn (Tự đồng cấu / Nhãn lười):** *Nếu áp dụng một phép biến đổi lên mọi phần tử trong $[l, r]$, ta có thể cập nhật thông tin tóm tắt của nút trong $O(1)$ và hợp thành hai phép biến đổi chờ xử lý thành một nhãn duy nhất không?*

### Phân tích Theo Gợi ý: Cập nhật đoạn Affine + Truy vấn tổng đoạn (Luogu P3373)

Giả sử mảng $`a[1 \dots n]`$ cần hỗ trợ nhân đoạn ($`a_i \leftarrow a_i \cdot c`$), cộng đoạn ($`a_i \leftarrow a_i + d`$) và tính tổng đoạn $`\sum_{i=L}^R a_i \pmod p`$.

- **Gợi ý 1 (Điểm nghẽn của cách làm ngây thơ):** Một nhãn đơn lẻ không thể biểu diễn đồng thời hai thao tác khi chúng xen kẽ nhau: nhân sau khi cộng sẽ phóng đại lượng cộng đang chờ, trong khi cộng sau khi nhân không làm thay đổi hệ số nhân.
- **Gợi ý 2 (Thống nhất cả hai thao tác về một họ ánh xạ):** Cả $`x \mapsto cx`$ lẫn $`x \mapsto x + d`$ đều là trường hợp riêng của ánh xạ affine $`f_{a,b}(x) = ax + b`$: phép nhân là $(c, 0)$, phép cộng là $(1, d)$ và phép đồng nhất là $(1, 0)$.
- **Gợi ý 3 (Kiểm tra tính đóng dưới phép hợp thành):** Áp dụng nhãn cha mới hơn $`(a_p, b_p)`$ chồng lên nhãn con cũ hơn $`(a_c, b_c)`$ cho ta:

  ```math
  a_p(a_c x + b_c) + b_p = (a_p a_c)x + (a_p b_c + b_p)
  ```

  Vì kết quả vẫn là một ánh xạ affine ("**nhân trước, cộng sau / 先乘后加**"), họ ánh xạ này đóng dưới phép hợp thành mà không cần dùng đến phép chia.
- **Gợi ý 4 (Kiểm tra cập nhật thông tin tóm tắt):** Với một đoạn độ dài $`\ell`$ có tổng hiện tại là $S$:

  ```math
  \sum_{i=1}^{\ell} (a x_i + b) = a S + \ell b
  ```

  Do đó cả thao tác cập nhật nút lẫn hợp thành nhãn đều chạy trong $O(1)$, đem lại độ phức tạp $`O(\log n)`$ cho mỗi truy vấn.

---

## 3. Lý thuyết Hình thức & Chứng minh (OI Wiki + Bài báo Đội tuyển Quốc gia Trung Quốc)

### 3.1 Phân rã Nhị phân & Cận số nút thăm khi Truy vấn

Gọi $T$ là cây phân đoạn trên $[1, n]$, trong đó mỗi nút trong quản lý đoạn $[l, r]$ ($l < r$) có hai nút con quản lý $[l, m]$ và $[m+1, r]$ với $`m = \lfloor (l+r)/2 \rfloor`$.

**Định lý 1 (Độ phức tạp Truy vấn — OI Wiki `ds/seg/`).** *Mọi truy vấn đoạn $`[L, R] \subseteq [1, n]`$ thăm tối đa $`4\lceil \log_2 n \rceil`$ nút.*

**Chứng minh.** Phân loại mỗi nút $u$ được thăm ở độ sâu $d$ thành hai nhóm:

- **Nút biên (giao một phần):** $`[l_u, r_u] \not\subseteq [L, R]`$ và $`[l_u, r_u] \cap [L, R] \neq \emptyset`$. Một nút như vậy bắt buộc phải chứa $L$ hoặc $R$ (hoặc cả hai) mà không nằm trọn trong $[L, R]$. Vì các đoạn ở cùng độ sâu $d$ đôi một rời nhau, có tối đa **2** nút ở độ sâu $d$ là nút biên (một nút cắt ngang $L$, một nút cắt ngang $R$).
- **Nút bị phủ hoàn toàn (nút dừng):** $`[l_u, r_u] \subseteq [L, R]`$. Một nút dừng chỉ được thăm với tư cách là con của một nút biên ở độ sâu $d - 1$, và quá trình đệ quy dừng ngay tại $u$.

Ở mỗi độ sâu $d$, tối đa 2 nút biên mở rộng ra tối đa 4 nút con ở độ sâu $d + 1$, trong đó có tối đa 2 nút tiếp tục là nút biên và tối đa 2 nút dừng lại. Do chiều cao cây không vượt quá $`\lceil \log_2 n \rceil + 1`$, tổng số nút được thăm bị chặn trên bởi $`4\lceil \log_2 n \rceil = O(\log n)`$. $`\blacksquare`$

### 3.2 Chứng minh Cận Không gian $4n$ khi Đánh số kiểu Heap

**Định lý 2 (Cận mảng $4n$ — OI Wiki `ds/seg/`).** *Với cách đánh số đống nhị phân 1-indexed (`lc = 2p`, `rc = 2p + 1`), mọi chỉ số nút trong cây phân đoạn trên $`n \ge 1`$ phần tử đều nhỏ hơn nghiêm ngặt $4n$.*

**Chứng minh.** Cây có chiều cao $`h = \lceil \log_2 n \rceil + 1`$ (gốc ở độ sâu $1$, các lá sâu nhất ở độ sâu $h$). Trong trường hợp xấu nhất, một nút lá nằm ở vị trí ngoài cùng bên phải của tầng $h$, ứng với chỉ số nút lớn nhất có thể của một cây nhị phân đầy đủ chiều cao $h$:

```math
\max(\text{idx}) \le 2^h - 1 = 2^{\lceil \log_2 n \rceil + 1} - 1 < 2^{(\log_2 n + 1) + 1} - 1 = 2^{\log_2 n + 2} - 1 = 4n - 1 < 4n
```

Cận này chặt về mặt tiệm cận khi $`n = 2^k + 1`$ (chẳng hạn $`n = 5 \implies h = 4`$, chỉ số lớn nhất là $13 < 20$, và khi $`k \to \infty`$ thì $`\max(\text{idx}) / n \to 4`$). Vì vậy, cấp phát `4 * n` phần tử là điều kiện vừa cần vừa đủ cho mọi $`n \ge 1`$. $`\blacksquare`$

### 3.3 Mô hình hóa Đại số: Vị nhóm (Monoid) & Tác động Tự đồng cấu

Theo OI Wiki (`ds/seg/`) và các mô hình đại số hiện đại:

- **Vị nhóm giá trị (Value Monoid) $`(S, \oplus, e)`$:** Các thông tin tóm tắt tại nút lập thành một vị nhóm (monoid):
  1. *Tính kết hợp:* $`(a \oplus b) \oplus c = a \oplus (b \oplus c)`$.
  2. *Phần tử đơn vị:* $`e \oplus a = a \oplus e = a`$.
  - **Lưu ý quan trọng:** *KHÔNG yêu cầu tính giao hoán.* Đây là lý do cây phân đoạn quản lý được các đối tượng không giao hoán như trạng thái khớp ngoặc (`380C`), tích ma trận (quy hoạch động động) và các dãy con đơn điệu tiền tố/hậu tố (`1567E`).
- **Tác động Nhãn lười (Lazy Tag Action) $`(F, \circ, \mathrm{id})`$:** Các nhãn lười là những tự đồng cấu $`f: S \to S`$ thỏa mãn:
  1. *Đồng cấu (Phân phối qua phép gộp):* $`f(a \oplus b) = f(a) \oplus f(b)`$.
  2. *Đóng dưới phép hợp thành:* Với mọi $`f, g \in F`$, ta có $`g \circ f \in F`$ với $`(g \circ f)(x) = g(f(x))`$.
  3. *Nhãn đơn vị:* $`\mathrm{id}(x) = x`$.

**Bất biến (Invariant) của Cập nhật lười (Lazy Propagation):** Tại mọi thời điểm, giá trị thực của bất kỳ nút lá $i$ nào đều bằng $`(f_{u_1} \circ f_{u_2} \circ \dots \circ f_{u_k})(s_i)`$, trong đó $`u_1, \dots, u_k`$ là các nút tổ tiên của $i$ đi từ gốc xuống lá. Thao tác đẩy nhãn `pushdown` tại nút $u$ thay bộ $`(f_u, f_c, s_c)`$ bằng $`(\mathrm{id}, f_u \circ f_c, f_u(s_c))`$ cho từng nút con $c$, bảo toàn tuyệt đối bất biến này cho mọi nút lá trong cây con gốc $u$.

### 3.4 Phân tích Thế năng của Segment Tree Beats (Ji Ruyi, 2016)

Trong bài báo *《区间最值操作与历史最值问题》* (Bài báo Đội tuyển Quốc gia Trung Quốc IOI 2016; OI Wiki `ds/seg-beats/`), **Ji Ruyi (吉如一)** đã phân tích thao tác `chmin` trên đoạn ($`a_i \leftarrow \min(a_i, v)`$) kết hợp với truy vấn tổng đoạn.

Mỗi nút lưu bộ bốn `(mx, se, cnt, sum)`: giá trị lớn nhất `mx`, giá trị lớn thứ nhì **nghiêm ngặt** `se` ($`-\infty`$ nếu mọi phần tử trong nút đều bằng nhau), số lần xuất hiện `cnt` của `mx`, và tổng đoạn `sum`. Cập nhật một nút bị phủ hoàn toàn bằng `chmin(v)` tuân theo quy tắc cắt tỉa 3 nhánh:

1. $`v \ge \text{mx}`$: Không có phần tử nào thay đổi; thoát ngay.
2. $`\text{se} < v < \text{mx}`$: Chính xác `cnt` phần tử bằng `mx` chuyển thành $v$. Cập nhật $`\text{sum} \leftarrow \text{sum} + \text{cnt} \cdot (v - \text{mx})`$, $`\text{mx} \leftarrow v`$, gắn nhãn lười `chmin` rồi thoát.
3. $`v \le \text{se}`$: Đệ quy xuống cả hai nút con rồi `pushup`.

**Định lý 3 (`chmin` thuần túy + Tổng đoạn — Ji Ruyi, 2016).** *Thực hiện $m$ thao tác cập nhật đoạn `chmin` và truy vấn tổng đoạn trên mảng kích thước $n$ tốn thời gian khấu hao $`O((n + m)\log n)`$.*

**Phác thảo Chứng minh (Thế năng theo Lớp nhãn).** Gán cho mỗi nút $u$ một nhãn ảo $`t_u = \text{mx}_u`$ nếu $u$ là gốc hoặc $`\text{mx}_u < \text{mx}_{\text{parent}(u)}`$ (đại diện cho một lớp giá trị lớn nhất phân biệt). Định nghĩa thế năng $`\Phi`$ là tổng số nút đang giữ nhãn ảo. Ban đầu, $`\Phi \le 2n`$.

- Mỗi thao tác `chmin` thăm $`O(\log n)`$ nút biên, tạo ra tối đa $`O(\log n)`$ nhãn ảo mới (làm tăng $`\Phi`$ thêm $`O(\log n)`$).
- Mỗi khi đệ quy đi vào Nhánh 3 ($`v \le \text{se}_u`$) tại nút $u$, cây con gốc $u$ chứa ít nhất hai giá trị nhãn ảo phân biệt ($`\text{mx}_u`$ và $`\text{se}_u`$, cả hai đều $`\ge v`$). Sau khi lời gọi đệ quy hoàn tất, mọi phần tử $`\ge v`$ trong cây con gốc $u$ đều bị kẹp về $v$, hợp nhất toàn bộ các lớp nhãn phân biệt đó thành một lớp duy nhất tại $u$ và làm giảm chặt $`\Phi`$ đi ít nhất $1$.
- Do đó tổng số bước đệ quy Nhánh 3 trên toàn bộ $m$ thao tác bị chặn trên bởi $`O((n + m)\log n)`$. $`\blacksquare`$

**Định lý 4 (`chmin` + Cộng đoạn — Ji Ruyi, 2016).** *Khi kết hợp cập nhật cộng đoạn (`add`) với `chmin`, độ phức tạp khấu hao là $`O((n + m)\log^2 n)`$.*

**Phác thảo Chứng minh (Thế năng có Trọng số Độ sâu).** Phép cộng đoạn có thể phá vỡ cấu trúc nhãn ảo dọc theo $`O(\log n)`$ nút biên khi đẩy nhãn xuống. Hãy thay $`\Phi`$ bằng **hàm thế năng có trọng số độ sâu**:

```math
\Phi = \sum_{u \text{ có nhãn ảo}} \text{depth}(u)
```

Ban đầu $`\Phi = O(n \log n)`$. Mỗi thao tác `add` trên đoạn làm biến đổi tối đa $`O(\log n)`$ nút biên, mỗi nút có độ sâu $`\le \log n`$, nên làm tăng $`\Phi`$ tối đa $`O(\log^2 n)`$. Mỗi lần đệ quy Nhánh 3 phá hủy ít nhất một nhãn ở độ sâu $`\ge 1`$, chi trả $O(1)$ cho mỗi đơn vị giảm của $`\Phi`$. Vì vậy tổng chi phí là $`O((n + m)\log^2 n)`$. $`\blacksquare`$

### 3.5 Cực trị Lịch sử & Vòng đời Nhãn (Ji Ruyi, 2016)

Để trả lời các truy vấn cực đại lịch sử ($`\max_{t \le \text{now}} a_i^{(t)}`$) dưới thao tác cộng đoạn, Ji Ruyi đã hình thức hóa khái niệm **vòng đời nhãn (标记的生存周期)**: giữa hai lần `pushdown` liên tiếp tại nút $u$, chuỗi các lần cập nhật cộng đi vào $`\delta_1, \dots, \delta_k`$ tạo thành nhãn tích lũy hiện tại $`\text{add}_u = \sum_{i=1}^k \delta_i`$ và **đỉnh tiền tố lịch sử** $`\text{his\_add}_u = \max_{0 \le j \le k} \sum_{i=1}^j \delta_i \ge 0`$.

Khi đẩy nhãn của nút cha $p$ là $`(\text{add}_p, \text{his\_add}_p)`$ xuống nhãn của nút con $c$ là $`(\text{add}_c, \text{his\_add}_c)`$, bất kỳ tiền tố nào trong vòng đời của $p$ nối tiếp sau trạng thái hiện tại của $c$ sẽ đạt giá trị đỉnh $`\text{add}_c + \text{his\_add}_p`$:

```math
\text{his\_mx}_c \leftarrow \max(\text{his\_mx}_c,\ \text{mx}_c + \text{his\_add}_p), \qquad \text{his\_add}_c \leftarrow \max(\text{his\_add}_c,\ \text{add}_c + \text{his\_add}_p)
```

```math
\text{mx}_c \leftarrow \text{mx}_c + \text{add}_p, \qquad \text{add}_c \leftarrow \text{add}_c + \text{add}_p
```

Khi kết hợp với `chmin` (như trong bài Luogu P6242), ta phân hoạch các phần tử trong mỗi nút thành **nhóm phần tử cực đại** và **nhóm phần tử không cực đại**, duy trì hai kênh nhãn song song `(add1, his_add1)` cho phần tử cực đại và `(add2, his_add2)` cho phần tử không cực đại; khi đó thao tác `chmin` ở Nhánh 2 chỉ đơn giản là dịch chuyển `add1` thêm $`v - \text{mx}`$ mà giữ nguyên `add2`.

### 3.6 Độ phức tạp Khấu hao của Gộp Cây phân đoạn (Ren Xuandi, 2018)

Trong bài báo *《解决树上连通块问题的一些技巧和工具》* (Bài báo Đội tuyển Quốc gia Trung Quốc IOI 2018; OI Wiki `ds/seg-merge-split/`), **Ren Xuandi (任轩笛)** đã hệ thống hóa kỹ thuật **Quy hoạch động tổng thể qua Gộp Cây phân đoạn (线段树合并维护整体 DP)**.

**Định lý 5 (Gộp cây Khấu hao).** *Gộp một rừng các cây phân đoạn động theo miền giá trị chứa tổng cộng $N$ thao tác chèn điểm trên miền tọa độ $[1, V]$ tốn tổng thời gian và bộ nhớ là $`O(N \log V)`$.*

**Chứng minh.** Gọi $`\Phi`$ là tổng số nút hiện đang được cấp phát trên toàn bộ các cây. Mỗi thao tác chèn điểm cấp phát tối đa $`\lceil \log_2 V \rceil + 1`$ nút, nên $`\Phi`$ tăng tổng cộng không quá $`O(N \log V)`$. Trong hàm `merge(u, v)`, nếu `u == 0` hoặc `v == 0`, lời gọi trả về ngay trong $O(1)$ mà không đệ quy. Nếu cả `u` và `v` đều khác rỗng, `merge` đệ quy vào `(ls[u], ls[v])` và `(rs[u], rs[v])` đồng thời hấp thụ nút `v` vào `u`, làm giảm vĩnh viễn $`\Phi`$ đi $1$. Vì vậy, tổng số lời gọi đệ quy không tầm thường trên mọi phép gộp bị chặn trên bởi tổng số nút từng được cấp phát, tức $`O(N \log V)`$. $`\blacksquare`$

---

## 4. Biến thể, Mở rộng & Tối ưu Hằng số

| Biến thể | Thời gian Cập nhật / Truy vấn | Bộ nhớ | Cơ chế Cốt lõi / Bất biến (Invariant) | Nguồn gốc |
| :--- | :--- | :--- | :--- | :--- |
| **Cây phân đoạn Lazy đệ quy** | $`O(\log n)`$ / $`O(\log n)`$ | $4n$ | Vị nhóm (Monoid) $`(S, \oplus, e)`$ + Tự đồng cấu $`(F, \circ, \mathrm{id})`$ | OI Wiki `ds/seg/` |
| **Cây phân đoạn vòng lặp / ZKW Segment Tree** | $`O(\log n)`$ (nhanh hơn 2–3×) | $2M$ ($`M=2^{\lceil\log_2(n+2)\rceil}`$) | Duyệt khoảng mở từ dưới lên bằng thao tác bit (`s ^ t ^ 1`); nhãn vĩnh viễn (`标记永久化`) | Zhang Kunwei (2010), OI Wiki `ds/seg/` |
| **Đi bộ nhị phân trên Cây phân đoạn** | $`O(\log n)`$ | $4n$ | Đi xuống trái/phải kiểm tra vị từ trên tiền tố tích lũy (loại bỏ $`\log^2 n`$ của chặt nhị phân) | OI Wiki `ds/seg/`, CP-Algorithms |
| **Cây phân đoạn động (Dynamic Segment Tree / 动态开点)** | $`O(\log V)`$ | $`O(M \log V)`$ | Mảng chỉ số con tường minh `ls[p], rs[p]` cho miền thưa $`V \le 10^9`$; cấp phát con thiếu trong `pushdown` | OI Wiki `ds/seg/` |
| **Segment Tree Beats** | $`O(\log n)`$ / $`O(\log^2 n)`$ khấu hao | $4n$ | Cắt tỉa 3 nhánh `(mx, se, cnt, sum)` + nhãn cực trị lịch sử hai kênh | Ji Ruyi (2016), OI Wiki `ds/seg-beats/` |
| **Cây phân đoạn bền vững (Persistent / Cây Chủ Tịch / 主席树)** | $`O(\log V)`$ | $`O((n+m)\log V)`$ | Sao chép đường đi ($`O(\log V)`$ nút nhân bản mỗi lần cập nhật); hiệu tiền tố tìm thứ tự thứ $k$ | OI Wiki `ds/persistent-seg/` |
| **Gộp & Tách (合并/分裂)** | $`O(N \log V)`$ tổng / $`O(\log V)`$ tách | $`O(N \log V)`$ | Thế năng hủy nút cho gộp DP trên cây; tách tiền tố rời | Ren Xuandi (2018), OI Wiki `ds/seg-merge-split/` |
| **Cây Li Chao (李超线段树)** | $`O(\log V)`$ đường / $`O(\log^2 V)`$ đoạn | $4V$ hoặc $`O(M\log V)`$ | Nhãn vĩnh viễn lưu đường ưu thế tại trung điểm $m$; đẩy đường thua xuống 1 nửa | OI Wiki `ds/li-chao-tree/` |
| **Tối ưu dựng đồ thị (优化建图)** | $`O(\log n)`$ cạnh/thao tác | $`O(n + m\log n)`$ cạnh | Cây hướng ra (cha $`\to`$ con, trọng số 0) + Cây hướng vào (con $`\to`$ cha, trọng số 0) dùng chung lá | OI Wiki `ds/seg/` |
| **Chia để trị ngoại tuyến (线段树分治)** | $`O(Q \log Q \cdot T_{\text{op}})`$ | $`O(Q \log Q)`$ | Gắn vòng đời đối tượng $`[t_l, t_r]`$ lên nút cây thời gian; DFS kèm DSU/cơ sở có hoàn tác | OI Wiki `misc/seg-offline/` |
| **Cây lồng cây (树套树)** | $`O(\log^2 n)`$ | $`O(n \log^2 n)`$ | Fenwick/Cây phân đoạn ngoài + Cây phân đoạn động/BST trong cho 2D / thứ tự thứ $k$ động | OI Wiki `ds/treetree/seg-seg/` |
| **Cây đường quét / Độ phủ** | $`O(\log V)`$ | $4V$ | `cover_cnt` + `covered_len` không cần `pushdown` (các cập nhật đi theo cặp khớp `+1/-1`) | Xue Mao (2004), Lin Tao (2004) |

### Ghi chú Trọng tâm về Tối ưu Hằng số & Kiến trúc

1. **ZKW Segment Tree & Nhãn vĩnh viễn (Zhang Kunwei, 2010):** Khi thao tác cập nhật đoạn có tính giao hoán (như cộng đoạn + tổng/min đoạn), việc lưu nhãn vĩnh viễn dọc theo $`O(\log n)`$ nút chuẩn tắc và cộng dồn nhãn tổ tiên khi đi ngược lên giúp bỏ hoàn toàn `pushdown` — cực kỳ hữu ích khi giới hạn thời gian/bộ nhớ gắt (như bài `1354D` với $`n, q \le 10^6`$ và chỉ 28 MB RAM) hoặc khi cập nhật đoạn trên cây phân đoạn bền vững.
2. **Đi bộ trên Cây phân đoạn so với Chặt nhị phân + Truy vấn:** Bất cứ khi nào cần tìm "chỉ số $`r \ge l`$ đầu tiên làm vị từ $`P(\text{query}(l, r))`$ sai" (ví dụ `1208D`, `1439C`), đi bộ trực tiếp trên cây giúp giảm độ phức tạp từ $`O(\log^2 n)`$ xuống $`O(\log n)`$ mà mã nguồn còn gọn gàng hơn.
3. **Fenwick bên ngoài + Cây phân đoạn động bên trong:** Trong các bài toán 2D lồng cây, thay cây phân đoạn ngoài bằng cây Fenwick giúp giảm một nửa bộ nhớ và giảm hằng số thời gian khoảng 3–4× trong khi vẫn giữ nguyên độ phức tạp $`O(\log^2 n)`$ (OI Wiki `ds/treetree/fenwick-seg/`).

---

## 5. Cài đặt Chuẩn (`C++23`) & Danh sách Kiểm tra Bẫy Lỗi

Đoạn mã **C++23** độc lập dưới đây (đã được biên dịch và kiểm chứng với `-std=c++23 -O2 -Wall -Wextra -Wshadow`) cung cấp:

1. Một lớp **Cây phân đoạn cập nhật lười tổng quát theo đại số** (`LazySegTree`) tích hợp sẵn đi bộ nhị phân `max_right`, được khởi tạo cụ thể cho bài toán **Biến đổi Affine (`mul` + `add`) + Tổng đoạn** (Luogu P3373).
2. Một lớp **Segment Tree Beats** (`SegTreeBeats`) gọn nhẹ cài đặt các thao tác `chmin` + `add` + `sum` / `max` của Ji Ruyi.
3. Một bộ **kiểm thử sinh test ngẫu nhiên (stress test) đối chiếu thuật toán vét cạn (brute-force)** có tính tất định, kiểm chứng cả hai cấu trúc qua hàng nghìn thao tác — phản ánh đúng quy trình stress test khuyến nghị nhằm kéo giảm tỷ lệ `WRONG_ANSWER` của bạn.

```cpp
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <limits>
#include <random>
#include <vector>

using i64 = std::int64_t;

// ============================================================================
// 1. Cây phân đoạn cập nhật lười đại số tổng quát (heap 1-indexed, 4*n, C++23)
//    Hỗ trợ point_set, range_apply, range_query và đi bộ max_right O(log n).
// ============================================================================
template <class S, auto op, auto e, class F, auto mapping, auto composition, auto id>
class LazySegTree {
public:
    LazySegTree() = default;
    explicit LazySegTree(const std::vector<S>& init) : n_(static_cast<int>(init.size())) {
        if (n_ == 0) return;
        tree_.assign(4 * n_, e());
        lazy_.assign(4 * n_, id());
        has_lazy_.assign(4 * n_, 0);
        build(1, 0, n_ - 1, init);
    }

    void point_set(int idx, const S& val) {
        assert(0 <= idx && idx < n_);
        point_set(1, 0, n_ - 1, idx, val);
    }

    // Áp dụng nhãn f lên đoạn [ql, qr] (0-indexed, đóng hai đầu)
    void range_apply(int ql, int qr, const F& f) {
        if (ql > qr || qr < 0 || ql >= n_) return;
        range_apply(1, 0, n_ - 1, std::max(0, ql), std::min(n_ - 1, qr), f);
    }

    // Truy vấn op(a[ql..qr]) (0-indexed, đóng hai đầu); trả về e() nếu đoạn rỗng
    S range_query(int ql, int qr) {
        if (ql > qr || qr < 0 || ql >= n_) return e();
        return range_query(1, 0, n_ - 1, std::max(0, ql), std::min(n_ - 1, qr));
    }

    // Trả về r lớn nhất trong [l, n] sao cho pred(op(a[l..r-1])) == true.
    // Yêu cầu pred(e()) == true và tính đơn điệu của pred trên các tiền tố.
    template <class Pred>
    int max_right(int l, Pred pred) {
        assert(0 <= l && l <= n_);
        assert(pred(e()));
        if (l == n_) return n_;
        S acc = e();
        return max_right(1, 0, n_ - 1, l, acc, pred);
    }

private:
    int n_ = 0;
    std::vector<S> tree_;
    std::vector<F> lazy_;
    std::vector<std::uint8_t> has_lazy_;

    void apply_node(int p, const F& f) {
        tree_[p] = mapping(f, tree_[p]);
        lazy_[p] = has_lazy_[p] ? composition(f, lazy_[p]) : f;
        has_lazy_[p] = 1;
    }

    void pushdown(int p) {
        if (!has_lazy_[p]) return;
        apply_node(p << 1, lazy_[p]);
        apply_node(p << 1 | 1, lazy_[p]);
        lazy_[p] = id();
        has_lazy_[p] = 0;
    }

    void build(int p, int l, int r, const std::vector<S>& init) {
        if (l == r) {
            tree_[p] = init[l];
            return;
        }
        int m = l + (r - l) / 2;
        build(p << 1, l, m, init);
        build(p << 1 | 1, m + 1, r, init);
        tree_[p] = op(tree_[p << 1], tree_[p << 1 | 1]);
    }

    void point_set(int p, int l, int r, int idx, const S& val) {
        if (l == r) {
            tree_[p] = val;
            lazy_[p] = id();
            has_lazy_[p] = 0;
            return;
        }
        pushdown(p);
        int m = l + (r - l) / 2;
        if (idx <= m) point_set(p << 1, l, m, idx, val);
        else point_set(p << 1 | 1, m + 1, r, idx, val);
        tree_[p] = op(tree_[p << 1], tree_[p << 1 | 1]);
    }

    void range_apply(int p, int l, int r, int ql, int qr, const F& f) {
        if (ql <= l && r <= qr) {
            apply_node(p, f);
            return;
        }
        pushdown(p);
        int m = l + (r - l) / 2;
        if (ql <= m) range_apply(p << 1, l, m, ql, qr, f);
        if (qr > m) range_apply(p << 1 | 1, m + 1, r, ql, qr, f);
        tree_[p] = op(tree_[p << 1], tree_[p << 1 | 1]);
    }

    S range_query(int p, int l, int r, int ql, int qr) {
        if (ql <= l && r <= qr) return tree_[p];
        pushdown(p);
        int m = l + (r - l) / 2;
        if (qr <= m) return range_query(p << 1, l, m, ql, qr);
        if (ql > m) return range_query(p << 1 | 1, m + 1, r, ql, qr);
        return op(range_query(p << 1, l, m, ql, qr),
                  range_query(p << 1 | 1, m + 1, r, ql, qr));
    }

    template <class Pred>
    int max_right(int p, int l, int r, int ql, S& acc, Pred& pred) {
        if (r < ql) return n_;
        if (l >= ql) {
            S nxt = op(acc, tree_[p]);
            if (pred(nxt)) {
                acc = nxt;
                return n_;
            }
            if (l == r) return l;
        }
        pushdown(p);
        int m = l + (r - l) / 2;
        int res = max_right(p << 1, l, m, ql, acc, pred);
        if (res != n_) return res;
        return max_right(p << 1 | 1, m + 1, r, ql, acc, pred);
    }
};

// Khởi tạo cụ thể: Biến đổi Affine (a*x + b) + Tổng đoạn mod 998244353 (Luogu P3373)
constexpr i64 MOD = 998244353;

struct SumNode {
    i64 sum;
    int len;
};
struct AffineTag {
    i64 mul;
    i64 add;
};

SumNode op_sum(const SumNode& a, const SumNode& b) {
    i64 s = a.sum + b.sum;
    if (s >= MOD) s -= MOD;
    return {s, a.len + b.len};
}
SumNode e_sum() { return {0, 0}; }
SumNode map_affine(const AffineTag& f, const SumNode& x) {
    return {(f.mul * x.sum + f.add * x.len) % MOD, x.len};
}
// Nhãn cha f áp dụng SAU nhãn con g: f(g(x)) = (f.mul*g.mul)x + (f.mul*g.add + f.add)
AffineTag comp_affine(const AffineTag& f, const AffineTag& g) {
    return {(f.mul * g.mul) % MOD, (f.mul * g.add + f.add) % MOD};
}
AffineTag id_affine() { return {1, 0}; }

// ============================================================================
// 2. Segment Tree Beats (Ji Ruyi 2016): chmin đoạn + cộng đoạn + Tổng / Max
// ============================================================================
class SegTreeBeats {
public:
    static constexpr i64 NEG_INF = std::numeric_limits<i64>::min() / 4;

    explicit SegTreeBeats(const std::vector<i64>& a) : n_(static_cast<int>(a.size())) {
        tr_.resize(4 * n_);
        build(1, 0, n_ - 1, a);
    }

    void range_add(int ql, int qr, i64 v) { range_add(1, 0, n_ - 1, ql, qr, v); }
    void range_chmin(int ql, int qr, i64 v) { range_chmin(1, 0, n_ - 1, ql, qr, v); }
    i64 range_sum(int ql, int qr) { return range_sum(1, 0, n_ - 1, ql, qr); }
    i64 range_max(int ql, int qr) { return range_max(1, 0, n_ - 1, ql, qr); }

private:
    struct Node {
        i64 sum = 0;
        i64 mx = NEG_INF;
        i64 se = NEG_INF;
        int cnt = 0;
        int len = 0;
        i64 add = 0;
    };

    int n_ = 0;
    std::vector<Node> tr_;

    void pushup(int p) {
        const Node& L = tr_[p << 1];
        const Node& R = tr_[p << 1 | 1];
        Node& cur = tr_[p];
        cur.sum = L.sum + R.sum;
        cur.len = L.len + R.len;
        if (L.mx == R.mx) {
            cur.mx = L.mx;
            cur.cnt = L.cnt + R.cnt;
            cur.se = std::max(L.se, R.se);
        } else if (L.mx > R.mx) {
            cur.mx = L.mx;
            cur.cnt = L.cnt;
            cur.se = std::max(L.se, R.mx);
        } else {
            cur.mx = R.mx;
            cur.cnt = R.cnt;
            cur.se = std::max(L.mx, R.se);
        }
    }

    void apply_add(int p, i64 v) {
        Node& cur = tr_[p];
        cur.sum += v * cur.len;
        cur.mx += v;
        if (cur.se != NEG_INF) cur.se += v;
        cur.add += v;
    }

    void apply_chmin(int p, i64 v) {
        Node& cur = tr_[p];
        if (v >= cur.mx) return;
        cur.sum += (v - cur.mx) * cur.cnt;
        cur.mx = v;
    }

    void pushdown(int p) {
        if (tr_[p].add != 0) {
            apply_add(p << 1, tr_[p].add);
            apply_add(p << 1 | 1, tr_[p].add);
            tr_[p].add = 0;
        }
        // Nhãn chmin ẩn: giá trị mx của nút cha nhỏ hơn chặt mx của nút con
        apply_chmin(p << 1, tr_[p].mx);
        apply_chmin(p << 1 | 1, tr_[p].mx);
    }

    void build(int p, int l, int r, const std::vector<i64>& a) {
        if (l == r) {
            tr_[p] = {a[l], a[l], NEG_INF, 1, 1, 0};
            return;
        }
        int m = l + (r - l) / 2;
        build(p << 1, l, m, a);
        build(p << 1 | 1, m + 1, r, a);
        pushup(p);
    }

    void range_add(int p, int l, int r, int ql, int qr, i64 v) {
        if (ql <= l && r <= qr) {
            apply_add(p, v);
            return;
        }
        pushdown(p);
        int m = l + (r - l) / 2;
        if (ql <= m) range_add(p << 1, l, m, ql, qr, v);
        if (qr > m) range_add(p << 1 | 1, m + 1, r, ql, qr, v);
        pushup(p);
    }

    void range_chmin(int p, int l, int r, int ql, int qr, i64 v) {
        if (v >= tr_[p].mx) return;
        if (ql <= l && r <= qr && v > tr_[p].se) {
            apply_chmin(p, v);
            return;
        }
        pushdown(p);
        int m = l + (r - l) / 2;
        if (ql <= m) range_chmin(p << 1, l, m, ql, qr, v);
        if (qr > m) range_chmin(p << 1 | 1, m + 1, r, ql, qr, v);
        pushup(p);
    }

    i64 range_sum(int p, int l, int r, int ql, int qr) {
        if (ql <= l && r <= qr) return tr_[p].sum;
        pushdown(p);
        int m = l + (r - l) / 2;
        i64 res = 0;
        if (ql <= m) res += range_sum(p << 1, l, m, ql, qr);
        if (qr > m) res += range_sum(p << 1 | 1, m + 1, r, ql, qr);
        return res;
    }

    i64 range_max(int p, int l, int r, int ql, int qr) {
        if (ql <= l && r <= qr) return tr_[p].mx;
        pushdown(p);
        int m = l + (r - l) / 2;
        i64 res = NEG_INF;
        if (ql <= m) res = std::max(res, range_max(p << 1, l, m, ql, qr));
        if (qr > m) res = std::max(res, range_max(p << 1 | 1, m + 1, r, ql, qr));
        return res;
    }
};

// ============================================================================
// 3. Khung kiểm thử sinh test ngẫu nhiên (stress test) đối chiếu vét cạn
// ============================================================================
int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    std::mt19937_64 rng(20261202);

    // Kiểm thử LazySegTree (Affine + Tổng đoạn + max_right trên trọng số không âm)
    {
        const int n = 37;
        std::vector<i64> brute(n);
        std::vector<SumNode> init(n);
        for (int i = 0; i < n; ++i) {
            brute[i] = static_cast<i64>(rng() % 100);
            init[i] = {brute[i], 1};
        }
        LazySegTree<SumNode, op_sum, e_sum, AffineTag, map_affine, comp_affine, id_affine> seg(init);

        for (int step = 0; step < 2000; ++step) {
            int l = static_cast<int>(rng() % n);
            int r = static_cast<int>(rng() % n);
            if (l > r) std::swap(l, r);
            int type = static_cast<int>(rng() % 3);
            if (type == 0) {
                i64 a = static_cast<i64>(rng() % 10);
                i64 b = static_cast<i64>(rng() % 100);
                seg.range_apply(l, r, {a, b});
                for (int i = l; i <= r; ++i) brute[i] = (a * brute[i] + b) % MOD;
            } else if (type == 1) {
                i64 v = static_cast<i64>(rng() % 100);
                seg.point_set(l, {v, 1});
                brute[l] = v;
            } else {
                i64 expected = 0;
                for (int i = l; i <= r; ++i) expected = (expected + brute[i]) % MOD;
                assert(seg.range_query(l, r).sum == expected);
            }
        }
    }

    // Kiểm thử SegTreeBeats (chmin + add + sum + max)
    {
        const int n = 41;
        std::vector<i64> brute(n);
        for (int i = 0; i < n; ++i) brute[i] = static_cast<i64>(rng() % 201) - 100;
        SegTreeBeats beats(brute);

        for (int step = 0; step < 2000; ++step) {
            int l = static_cast<int>(rng() % n);
            int r = static_cast<int>(rng() % n);
            if (l > r) std::swap(l, r);
            int type = static_cast<int>(rng() % 4);
            if (type == 0) {
                i64 v = static_cast<i64>(rng() % 41) - 20;
                beats.range_add(l, r, v);
                for (int i = l; i <= r; ++i) brute[i] += v;
            } else if (type == 1) {
                i64 v = static_cast<i64>(rng() % 201) - 100;
                beats.range_chmin(l, r, v);
                for (int i = l; i <= r; ++i) brute[i] = std::min(brute[i], v);
            } else if (type == 2) {
                i64 expected = 0;
                for (int i = l; i <= r; ++i) expected += brute[i];
                assert(beats.range_sum(l, r) == expected);
            } else {
                i64 expected = SegTreeBeats::NEG_INF;
                for (int i = l; i <= r; ++i) expected = std::max(expected, brute[i]);
                assert(beats.range_max(l, r) == expected);
            }
        }
    }

    std::cout << "All LazySegTree and SegTreeBeats stress tests passed!\n";
    return 0;
}
```

### Danh sách Kiểm tra Bẫy Lỗi & Bất biến (Hiệu chỉnh theo Hồ sơ Phán quyết của `Raiden_Shougun`)

- **Phòng tránh `WRONG_ANSWER` (52/126 lượt nộp — 41.3%):**
  1. **Chiều hợp thành nhãn lười:** Luôn kiểm tra `composition(parent, child)` áp dụng `child` trước và `parent` sau. Với nhãn affine, `(a_p, b_p) ∘ (a_c, b_c) = (a_p a_c, a_p b_c + b_p)` — tuyệt đối không cộng trước khi nhân.
  2. **Thứ tự gộp không giao hoán:** Luôn viết `op(left_child, right_child)` trong `pushup`, `range_query` và `max_right`. Không bao giờ ngầm giả định `op(a, b) == op(b, a)`.
  3. **Quên gọi `pushdown`:** Mọi thao tác đi xuống cây — bao gồm `point_set`, `range_query` và `max_right` — đều phải gọi `pushdown(p)` trước khi đọc thông tin nút con.
  4. **Xung đột giá trị canh (sentinel) & nhãn bằng 0:** Trong các bài gán đoạn (như `1478E` hoặc `558E`), `0` là một giá trị gán hợp lệ; hãy dùng cờ `has_lazy` tường minh (như trong `LazySegTree` ở trên) hoặc một giá trị canh nằm ngoài miền dữ liệu (ví dụ `-1`). Trong `SegTreeBeats`, khởi tạo `se = NEG_INF` (tuyệt đối không dùng `0`, sẽ sai ngay với mảng chứa số âm!).
  5. **Tràn số nguyên 64-bit:** Luôn tính `sum += 1LL * len * val` với `int64_t` (`i64`) trước khi nhân; phép `int * int` sẽ tràn ngầm khi $`n \le 2 \times 10^5, v \le 10^9`$.
  6. **Quy tắc Stress Test 30 giây:** Mỗi khi tự viết nhãn lười hoặc vị nhóm tùy biến trong một bài Div. 2 D/E, hãy chạy kiểm thử sinh test ngẫu nhiên (stress test) đối chiếu với vòng lặp vét cạn (brute-force) 15 dòng trên $`n \le 20, q \le 500`$ trước khi nộp.
- **Phòng tránh `RUNTIME_ERROR` (4/126):**
  - Cấp phát `4 * n` cho cây đệ quy (Định lý 2). Kiểm tra chặn các đoạn rỗng (`ql > qr`).
  - Với cây phân đoạn động / bền vững, **tuyệt đối không giữ tham chiếu hoặc con trỏ thô trỏ vào một `std::vector<Node>` đang mở rộng** (`tr[p].ls = new_node()` gây hành vi không xác định UB nếu `push_back` cấp phát lại bộ nhớ); hãy `reserve()` trước hoặc gán qua biến cục bộ `int child = new_node(); tr[p].ls = child;`.
- **Phòng tránh `TIME_LIMIT_EXCEEDED` (4/126) & `MEMORY_LIMIT_EXCEEDED` (1/126):**
  - Luôn khai báo `std::ios::sync_with_stdio(false); std::cin.tie(nullptr);`.
  - Khi $`n = 10^6`$ kèm giới hạn bộ nhớ gắt (ví dụ bài `1354D` chỉ cho **28 MB**!), tránh dùng `std::vector` chứa các struct nặng hoặc mảng `4n` kiểu 64-bit; hãy dùng bộ đếm `int32_t`, ZKW Segment Tree vòng lặp (`2M`), hoặc cây Fenwick kết hợp nâng nhị phân (binary lifting).

---

## 6. Bộ Bài tập Tuyển chọn theo Chủ đề (Lộ trình Luyện tập Cá nhân hóa)

Toàn bộ **12 bài tập** dưới đây đều **đã được xác minh chưa giải** đối với `Raiden_Shougun` (không trùng lặp bất kỳ mã nào trong 61 mã bài của `solved_problem_ids` trong `data/cf_profile.json`). Các bài cây phân đoạn bạn đã giải (`438D`, `526F`, `997E`) đã được chủ động loại trừ.

### Tầng 1: Nền tảng / Khởi động (1600–1700) — Củng cố Cơ chế & Vị nhóm (Monoid) Sạch

| Bài tập | Rating | Biến thể / Kỹ thuật Cụ thể | Gợi ý Khởi đầu 1 dòng (Không tiết lộ lời giải) |
| :--- | :---: | :--- | :--- |
| [1234D — Distinct Characters Queries](https://codeforces.com/problemset/problem/1234/D) | 1600 | Cập nhật điểm, gộp vị nhóm mặt nạ 26-bit | Biểu diễn tập ký tự của mỗi đoạn bằng một số nguyên 32-bit duy nhất và gộp bằng phép OR bit. |
| [339D — Xenia and Bit Operations](https://codeforces.com/problemset/problem/339/D) | 1700 | Cây nhị phân hoàn chỉnh ($`2^n`$ lá), gộp OR/XOR xen kẽ theo tầng | Theo dõi độ cao của mỗi nút tính từ lá để `pushup` chọn phép OR ở độ cao lẻ và phép XOR ở độ cao chẵn. |

### Tầng 2: Trọng tâm mục tiêu (1800–2000) — Bài tập Trọng điểm Đẩy Rating

| Bài tập | Rating | Biến thể / Kỹ thuật Cụ thể | Gợi ý Khởi đầu 1 dòng (Không tiết lộ lời giải) |
| :--- | :---: | :--- | :--- |
| [920F — SUM and REPLACE](https://codeforces.com/problemset/problem/920/F) | 1900 | Cập nhật đoạn cắt tỉa theo thế năng (số ước $d(x)$) | Tính trước $d(x)$ đến $`10^6`$ và bỏ qua mọi cây con có giá trị lớn nhất đã $`\le 2`$. |
| [1208D — Restore Permutation](https://codeforces.com/problemset/problem/1208/D) | 1900 | Đi bộ nhị phân $`O(\log n)`$ trên cây phân đoạn theo tổng tiền tố | Xử lý mảng từ phải sang trái và đi bộ trên cây để tìm giá trị chưa dùng nhỏ nhất có tổng tiền tố lớn hơn $`s_i`$. |
| [1354D — Multiset](https://codeforces.com/problemset/problem/1354/D) | 1900 | Cây phân đoạn giá trị tìm thứ tự thứ $k$ dưới giới hạn bộ nhớ 28 MB | Duy trì tần suất trên $[1, n]$ bằng số nguyên 32-bit gọn nhẹ rồi đi xuống trái/phải dựa vào so sánh $k$ với số lượng ở nút con trái. |
| [1478E — Nezzar and Binary String](https://codeforces.com/problemset/problem/1478/E) | 1900 | Đảo ngược thời gian + cập nhật lười gán đoạn và tổng đoạn | Duyệt ngược từ xâu đích $f$ về $s$: mỗi đoạn bắt buộc phải được ép về bit chiếm đa số nghiêm ngặt trước khi truy vấn xảy ra. |
| [380C — Sereja and Brackets](https://codeforces.com/problemset/problem/380/C) | 2000 | Gộp vị nhóm không giao hoán `(matched, open, close)` | Khi gộp đoạn trái và phải, ghép thêm `min(L.open, R.close)` cặp ngoặc chưa khớp vượt qua ranh giới giữa hai đoạn. |
| [242E — XOR on Segment](https://codeforces.com/problemset/problem/242/E) | 2000 | Tách bit kết hợp cập nhật lười đảo bit (20 bit) + tổng đoạn | Tách mỗi số thành 20 bit độc lập sao cho phép XOR với $x$ đổi số lượng bit `1` thành `len - ones` tại mọi vị trí bit được bật trong $x$. |

### Tầng 3: Nâng cao / Cấp độ Olympic (2100–2600) — Biến thể Nâng cao & Kỹ thuật Đội tuyển Quốc gia

| Bài tập | Rating | Biến thể / Kỹ thuật Cụ thể | Gợi ý Khởi đầu 1 dòng (Không tiết lộ lời giải) |
| :--- | :---: | :--- | :--- |
| [1555E — Boring Segments](https://codeforces.com/problemset/problem/1555/E) | 2100 | Hai con trỏ + cập nhật lười cộng đoạn / min toàn cục kiểm tra phủ | Sắp xếp các đoạn theo trọng số và ánh xạ mỗi đoạn $[l, r]$ thành các cạnh đơn vị $[l, r-1]$ sao cho tính liên thông toàn miền tương đương với min toàn cục $> 0$. |
| [600E — Lomsat gelral](https://codeforces.com/problemset/problem/600/E) | 2300 | Gộp cây phân đoạn động trên cây (DP tổng thể của Ren Xuandi 2018) | Gán cho mỗi đỉnh một cây phân đoạn động theo màu lưu `(max_freq, color_sum)` rồi gộp từ dưới lên trong $`O(n \log n)`$. |
| [1439C — Greedy Shopping](https://codeforces.com/problemset/problem/1439/C) | 2400 | Mảng đơn điệu + cập nhật lười `chmax` (gán trên hậu tố) + đi bộ nhị phân | Khai thác tính đơn điệu không tăng để quy thao tác `chmax` trên $[1, x]$ về phép gán một đoạn con liên tiếp duy nhất, sau đó nhảy tham lam bằng đi bộ trên cây. |
| [786B — Legacy](https://codeforces.com/problemset/problem/786/B) | 2600 | Tối ưu dựng đồ thị bằng cây phân đoạn (cây vào/cây ra) + Dijkstra | Dựng một cây hướng ra đi xuống và một cây hướng vào đi lên dùng chung các nút lá với cạnh nội bộ trọng số 0 để khai triển mỗi cạnh-đoạn thành $`O(\log n)`$ cạnh. |

---

## 7. Trích dẫn Nguồn Gốc

### 7.1 Nguồn gốc OI Wiki (Ưu tiên 1)

1. **OI Wiki — Segment Tree (线段树):** `https://oi-wiki.org/ds/seg/` — phân rã nhị phân, chứng minh bộ nhớ $4n$, cập nhật lười theo mô hình vị nhóm/tự đồng cấu, nhãn affine (Luogu P3373), cây phân đoạn động, ZKW Segment Tree vòng lặp và tối ưu dựng đồ thị bằng cây phân đoạn.
2. **OI Wiki — Segment Tree Beats & Historical Extrema (区间最值操作 & 区间历史最值):** `https://oi-wiki.org/ds/seg-beats/` — cắt tỉa `(mx, se, cnt, sum)`, chứng minh thế năng, vòng đời nhãn và cực trị lịch sử hai kênh (Luogu P6242).
3. **OI Wiki — Persistent Segment Tree (可持久化线段树):** `https://oi-wiki.org/ds/persistent-seg/` — sao chép đường đi, tìm phần tử nhỏ thứ $k$ tĩnh trên đoạn (Luogu P3834) và nhãn vĩnh viễn.
4. **OI Wiki — Segment Tree Merging & Splitting (线段树合并与分裂):** `https://oi-wiki.org/ds/seg-merge-split/` — chứng minh độ phức tạp gộp khấu hao $`O(N \log V)`$ và thao tác tách $`O(\log V)`$.
5. **OI Wiki — Li Chao Segment Tree (李超线段树):** `https://oi-wiki.org/ds/li-chao-tree/` — nhãn vĩnh viễn lưu đường/đoạn thẳng ưu thế tại trung điểm (`[HEOI2013] Segment`, Luogu P4097).
6. **OI Wiki — Nested Segment Trees (树套树):** `https://oi-wiki.org/ds/treetree/seg-seg/` và `https://oi-wiki.org/ds/treetree/fenwick-seg/` — cây phân đoạn 2D và tối ưu dùng cây Fenwick bên ngoài.
7. **OI Wiki — Offline Segment Tree Divide and Conquer (线段树分治):** `https://oi-wiki.org/misc/seg-offline/` — phân rã khoảng trên trục thời gian kết hợp cấu trúc dữ liệu hỗ trợ hoàn tác.

### 7.2 Tuyển tập Bài báo Đội tuyển Quốc gia Trung Quốc & Chuyên khảo (Ưu tiên 2)

1. **Lin Tao (林涛), 2004** — *《线段树的应用》* (*Applications of Segment Trees*), 2004年国家集训队论文.
2. **Xue Mao (薛矛), 2004** — *《解决动态统计问题的两把利刃——剖析线段树与矩形切割》* (*Two Sharp Blades for Dynamic Statistics: Dissecting Segment Trees and Rectangle Cutting*), 2004年国家集训队论文.
3. **Zhang Kunwei (张昆玮 / zkw), 2010** — *《统计的力量——线段树全接触》* (*The Power of Statistics: Complete Contact with Segment Trees*), chuyên khảo Tsinghua / NOI Winter Camp (ZKW Segment Tree, nhãn vĩnh viễn, giá trị sai phân).
4. **Ji Ruyi (吉如一), 2016** — *《区间最值操作与历史最值问题》* (*Interval Most-Value Operations and Historical Most-Value Problems*), IOI 2016 中国国家候选队论文集 (các chứng minh thế năng của Segment Tree Beats, vòng đời nhãn, HDU 5306 / Luogu P4314 / P6242).
5. **Ren Xuandi (任轩笛), 2018** — *《解决树上连通块问题的一些技巧和工具》* (*Techniques and Tools for Tree Connected Component Problems*), IOI 2018 中国国家候选队论文集 (Quy hoạch động tổng thể qua Gộp Cây phân đoạn).

### 7.3 Codeforces API & Siêu dữ liệu Kho bài Chính thức (Ưu tiên 3)

- **Codeforces API:** `https://codeforces.com/apiHelp` (được sử dụng qua `scripts/sync_cf_profile.py` để sinh `data/cf_profile.json` và xác minh `solved_problem_ids`).
- **Các bài tập chưa giải được tuyển chọn:** `1234D`, `339D`, `920F`, `1208D`, `1354D`, `1478E`, `380C`, `242E`, `1555E`, `600E`, `1439C`, `786B`.
- **Các bài đã giải được loại trừ:** `438D`, `526F`, `997E`.

### 7.4 Đối chiếu Nguồn Quốc tế (Ưu tiên 4 — Chỉ mang tính Bổ trợ)

- **CP-Algorithms — Segment Tree:** `https://cp-algorithms.com/data_structures/segment_tree.html`
- **USACO Guide — Segment Tree Beats:** `https://usaco.guide/advanced/seg-tree-beats`
- **USACO Guide — Persistent Data Structures:** `https://usaco.guide/advanced/persistent`
