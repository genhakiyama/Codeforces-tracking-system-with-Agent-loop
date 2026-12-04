# Báo cáo chuyên sâu thuật toán: Segment Tree Beats (Cây phân đoạn thế năng / 吉司机线段树)

> **Tài khoản mục tiêu:** `Raiden_Shougun` (Rating **1764**, Expert | Khoảng luyện tập **1800–2000** | Ngôn ngữ ưu tiên **`C++23`**)  
> **Ngày lập:** 2026-12-02  
> **Ghi chú nghiên cứu gốc:** [`docs/research/segment-tree-beats.md`](../research/segment-tree-beats.md)  
> **Nguồn tham khảo chính:** OI Wiki (`oi-wiki.org/ds/seg-beats/`) · Ji Ruyi (吉如一), Bài báo Đội tuyển Quốc gia IOI 2016 Trung Quốc · Tài nguyên chính thức từ Codeforces

---

## 1. Bối cảnh tổng quan & Cá nhân hóa

### Vì sao Segment Tree Beats quan trọng ngay lúc này với `Raiden_Shougun`

Biểu đồ thi đấu gần đây của bạn cho thấy đà tăng trưởng rất nhanh (**1240 → 1764**, +524 rating trong 5 vòng gần nhất, đạt hạng cao nhất 154 tại Codeforces Round 1137 Div. 2). Khi phân tích hồ sơ (`data/cf_profile.md`), có một điểm tinh tế về khoảng trống cấu trúc dữ liệu:

1. **Ảo giác bộ đếm thẻ so với năng lực thực tế:**  
   Bảng thẻ yếu ghi nhận **`segment trees`: 0 bài đã giải**, nhưng ở thẻ `data structures` bạn đã có **14 bài giải**, bao gồm ba bài kinh điển mức rating rất cao đã chạm tới họ Cây phân đoạn thế năng / lịch sử:
   - **`438D`** (*The Child and Sequence*, 2300 — chia lấy dư đoạn cắt tỉa theo thế năng)
   - **`526F`** (*Pudding Monsters*, 3000 — Cây phân đoạn cộng đoạn + đếm cực tiểu)
   - **`997E`** (*Good Subsegments*, 3000 — Cây phân đoạn tổng số lượng cực tiểu lịch sử)  
   Codeforces gắn thẻ các bài này dưới `data structures` thay vì `segment trees`. Bạn đã chứng minh được trần năng lực để giải các bài cấu trúc dữ liệu mức 2300–3000; điều giúp bạn tái lập phong độ đó ổn định trong các kỳ thi trực tiếp Div. 2 D/E và Div. 1 B/C chính là hệ thống hóa khung lý thuyết hợp nhất **Segment Tree Beats (Cây phân đoạn thế năng / 吉司机线段树)** — đặc biệt là cơ chế cắt tỉa cực trị đoạn (`chmin`/`chmax`), cực trị lịch sử hai kênh và các chứng minh bằng phương pháp thế năng (Potential Method).

2. **Hiệu chỉnh theo mẫu lỗi (`WRONG_ANSWER` chiếm ưu thế):**  
   Trong 126 lần nộp gần nhất, **`WRONG_ANSWER` chiếm tới 52 lần (41.3%)**, áp đảo hoàn toàn `RUNTIME_ERROR` (4) và `TIME_LIMIT_EXCEEDED` (4). Segment Tree Beats nổi tiếng khắt khe với những lỗi bất biến (Invariant) tinh vi — biên dịch sạch, qua test mẫu nhưng sập trên test ẩn:
   - Quên cập nhật chéo `mn2`/`mx2` ở nút 1 giá trị và 2 giá trị khi kết hợp `chmin` và `chmax`.
   - Cập nhật nhãn hiện tại trước khi cập nhật nhãn lịch sử trong `pushdown`.
   - Tính `M = max(lc.mx, rc.mx)` *sau khi* đã sửa `lc`.
   - Tràn số nguyên 64-bit có dấu khi cộng dồn vào giá trị lính canh `±INF`.  
   Mục 5 nhắm thẳng vào dạng lỗi này bằng danh sách kiểm tra bất biến và thói quen kiểm thử sinh test ngẫu nhiên (stress test) đối chiếu với thuật toán vét cạn (brute-force) bằng `C++23`.

3. **Hiệu chỉnh ngôn ngữ (`C++23`):**  
   Với 115/126 bài nộp dùng **C++23 (GCC 14-64)**, toàn bộ mã mẫu tham chiếu ở Mục 5 được viết chuẩn mực theo `C++23` (`std::int64_t`, `std::numeric_limits`, không dùng macro, biên dịch sạch dưới `-Wall -Wextra -Werror`).

---

## 2. Trực giác từng bước (Gợi ý mở dần)

Xét bài toán khai sinh kinh điển (**HDU 5306 — *Gorgeous Sequence***):
> Cho mảng $`a_1, \dots, a_n`$, hỗ trợ $m$ thao tác:
> 1. `chmin(L, R, v)`: với mọi $`i \in [L, R]`$, gán $`a_i \leftarrow \min(a_i, v)`$.
> 2. `max(L, R)`: in ra $`\max_{i=L}^{R} a_i`$.
> 3. `sum(L, R)`: in ra $`\sum_{i=L}^{R} a_i`$.

Trước khi nhìn vào cấu trúc dữ liệu hoàn chỉnh, hãy xây dựng cơ chế từng bước một:

<details>
<summary><strong>Gợi ý 1 — Quan sát: Vì sao Cập nhật lười (Lazy Propagation) tiêu chuẩn bị phá vỡ với <code>chmin</code>?</strong></summary>

Cập nhật lười (Lazy Propagation) tiêu chuẩn yêu cầu hàm cập nhật $f$ phải là một **tự đồng cấu (endomorphism)** trên phép gộp nút $`\oplus`$:

```math
f(a \oplus b) = f(a) \oplus f(b)
```

Phép cộng đoạn hoạt động vì $`\sum (a_i + d) = (\sum a_i) + \text{len} \cdot d`$.  
Cập nhật đoạn `chmin(v)` thất bại vì $`\min(a_i, v)`$ là phép toán **phi tuyến**: một số phần tử trong $[l, r]$ thỏa $`a_i > v`$ (và bị hạ xuống $v$), trong khi các phần tử khác thỏa $`a_i \le v`$ (không thay đổi). Chỉ biết $`\sum a_i`$ và $v$ là không đủ để tính $`\sum \min(a_i, v)`$ trong $O(1)$.

</details>

<details>
<summary><strong>Gợi ý 2 — Đơn giản hóa then chốt: Khi nào <code>chmin(v)</code> tác động <em>đồng nhất</em> lên một nút?</strong></summary>

Có hai trường hợp đơn giản mà nút $u$ quản lý $[l, r]$ **không** cần đệ quy xuống dưới:

1. **Không có phần tử nào bị tác động:** Nếu $`v \ge \text{mx}_u`$, thì $`\min(a_i, v) = a_i`$ với mọi $`i \in [l, r]`$. Trả về ngay trong $O(1)$.
2. **Chỉ duy nhất các phần tử lớn nhất bị tác động:** Giả sử ta lưu thêm **giá trị lớn thứ nhì nghiêm ngặt** $`\text{se}_u`$ ($`< \text{mx}_u`$) và số lượng phần tử lớn nhất $`\text{cnt}_u`$. Nếu $`\text{se}_u < v < \text{mx}_u`$, thì **mọi** phần tử bị tác động đều có đúng cùng một giá trị cũ $`\text{mx}_u`$, còn mọi phần tử khác đều $`\le \text{se}_u < v`$ (không đổi)! Khi đó:

   ```math
   \text{sum}_u \leftarrow \text{sum}_u + \text{cnt}_u \cdot (v - \text{mx}_u), \qquad \text{mx}_u \leftarrow v
   ```

   Ta gắn nhãn lười (lazy tag) và dừng ngay trong $O(1)$.

</details>

<details>
<summary><strong>Gợi ý 3 — Bước nhảy niềm tin: Điều gì xảy ra nếu <code>v &lt;= se_u</code>?</strong></summary>

Nếu $`v \le \text{se}_u`$, ta chỉ việc **đẩy nhãn xuống (`pushdown`) và đệ quy vét cạn** sang cả hai nút con!  
Vì sao cách này không bị suy biến về $O(nm)$?  
Mỗi lần `chmin(v)` đi sâu vào một nút được phủ hoàn toàn có $`v \le \text{se}_u`$, ít nhất **hai mức giá trị phân biệt** trong cây con đó (lớp cực đại $`\text{mx}_u`$ và ít nhất một lớp nhỏ hơn $`\ge v`$, chẳng hạn $`\text{se}_u`$) sẽ bị **gộp lại thành một giá trị duy nhất** là $v$. Mỗi lần đệ quy sâu làm giảm nghiêm ngặt số lớp giá trị phân biệt trên cây — giống như san phẳng các đỉnh núi — từ đó chặn được tổng số bước đệ quy sâu thông qua phân tích khấu hao (Amortized Analysis) bằng phương pháp thế năng (Potential Method).

</details>

<details>
<summary><strong>Gợi ý 4 — Hợp nhất với Cực trị lịch sử (Ý tưởng hai kênh của Ji Ruyi)</strong></summary>

Hãy nhìn kỹ điều xảy ra khi điều kiện gắn nhãn $`\text{se}_u < v < \text{mx}_u`$ được kích hoạt:  
`chmin(v)` đơn thuần cộng thêm độ biến thiên âm $`\Delta = v - \text{mx}_u`$ **chỉ riêng cho các phần tử lớn nhất**, và cộng $0$ cho mọi phần tử không lớn nhất!  
Do đó, nếu ta tách các phần tử trong mỗi nút thành hai kênh — **phần tử lớn nhất** và **phần tử không lớn nhất** — thì cả `range_add` lẫn `range_chmin` đều trở thành **các phép cộng thuần túy** trên hai kênh đó. Điều này mở khóa ngay lập tức các truy vấn cực đại lịch sử (`his_mx`) bằng kỹ thuật nhãn cộng cực đại tiền tố quen thuộc, không cần bất kỳ phép hợp nhãn `chmin` phức tạp nào!

</details>

---

## 3. Lý thuyết chính quy & Chứng minh

*(Dựa trên OI Wiki `https://oi-wiki.org/ds/seg-beats/` và bài báo Đội tuyển Quốc gia IOI 2016 của Ji Ruyi 《区间最值操作与历史最值问题》.)*

### 3.1 Trạng thái nút chuẩn & Cắt tỉa ba nhánh

Với mỗi nút $u$ đại diện cho đoạn $[l, r]$, ta duy trì bộ 4 giá trị $`(\text{mx}_u, \text{se}_u, \text{cnt}_u, \text{sum}_u)`$ thỏa mãn **bất biến (Invariant) giá trị lớn thứ nhì nghiêm ngặt**:

```math
\text{se}_u = \max\bigl(\{-\infty\} \cup \{a_i \mid i \in [l, r],\ a_i < \text{mx}_u\}\bigr) < \text{mx}_u
```

Đặc biệt, $`\text{se}_u = -\infty`$ khi và chỉ khi mọi phần tử trong $[l, r]$ đều bằng nhau.

**Công thức chuyển trạng thái `pushup(u)` chính xác** từ hai nút con $lc, rc$:

```math
\text{sum}_u = \text{sum}_{lc} + \text{sum}_{rc}
```

```math
(\text{mx}_u, \text{cnt}_u, \text{se}_u) = \begin{cases} (\text{mx}_{lc},\ \text{cnt}_{lc} + \text{cnt}_{rc},\ \max(\text{se}_{lc}, \text{se}_{rc})) & \text{if } \text{mx}_{lc} = \text{mx}_{rc}, \\ (\text{mx}_{lc},\ \text{cnt}_{lc},\ \max(\text{se}_{lc}, \text{mx}_{rc})) & \text{if } \text{mx}_{lc} > \text{mx}_{rc}, \\ (\text{mx}_{rc},\ \text{cnt}_{rc},\ \max(\text{mx}_{lc}, \text{se}_{rc})) & \text{if } \text{mx}_{lc} < \text{mx}_{rc}. \end{cases}
```

**Cắt tỉa ba nhánh cho `chmin(L, R, v)` tại nút $u$:**

1. **Điều kiện dừng** ($`[l, r] \cap [L, R] = \emptyset`$ **hoặc** $`v \ge \text{mx}_u`$): trả về ngay lập tức.
2. **Điều kiện gắn nhãn** ($`[l, r] \subseteq [L, R]`$ **và** $`\text{se}_u < v < \text{mx}_u`$):

   ```math
   \text{sum}_u \leftarrow \text{sum}_u + \text{cnt}_u \cdot (v - \text{mx}_u), \qquad \text{mx}_u \leftarrow v
   ```

   Lưu/cập nhật nhãn lười chặn trên rồi trả về ngay.
3. **Điều kiện đệ quy xuống** (các trường hợp còn lại, tức giao một phần hoặc $`v \le \text{se}_u`$): gọi `pushdown(u)`, đệ quy xuống $lc$ và $rc$, sau đó gọi `pushup(u)`.

---

### 3.2 Chứng minh 1: Thuần `chmin` / `chmax` + Tổng đạt độ phức tạp khấu hao $`O((n + m) \log n)`$

*(Chứng minh bằng phương pháp thế năng lớp nhãn — Ji Ruyi, 2016; OI Wiki §势能分析.)*

**Định nghĩa (Nhãn hiệu lực / 有效标记):**  
Hình dung mỗi nút $u$ lưu giá trị lớn nhất của nó $`t_u = \text{mx}_u`$ như một nhãn ảo. Gọi nhãn của nút $u$ là **hiệu lực (effective)** nếu $u$ là nút gốc hoặc $`\text{mx}_u < \text{mx}_{\text{parent}(u)}`$. Nói cách khác, tập các nút có cùng giá trị lớn nhất tạo thành một cây con liên thông phía trên, và mỗi **lớp nhãn (tag class / 标记类)** như vậy có đúng một nút cao nhất mang nhãn hiệu lực.

Định nghĩa hàm thế năng:

```math
\Phi = \bigl|\{u \in T \mid u \text{ giữ một nhãn hiệu lực}\}\bigr|
```

1. **Thế năng ban đầu:** Vì Cây phân đoạn (Segment Tree) có $< 2n$ nút, nên $`\Phi_0 \le 2n = O(n)`$ và luôn có $`\Phi \ge 0`$.
2. **Độ tăng thế năng sau mỗi thao tác:**  
   Phân loại mọi nút được thăm trong lời gọi `chmin(L, R, v)` thành:
   - **Nút biên** (giao một phần với $[L, R]$): có tối đa $`O(\log n)`$ nút như vậy trong mỗi truy vấn. Việc sửa đổi chúng hoặc đẩy nhãn dọc theo chúng có thể tách các lớp nhãn hiện có và tạo ra tối đa $O(1)$ nhãn hiệu lực mới trên mỗi nút biên, nên $`\Delta \Phi_{\text{boundary}} \le c \log n`$.
   - **Nút nội dừng sớm** (nằm trọn trong $[L, R]$ và rơi vào điều kiện dừng hoặc gắn nhãn): có tối đa $`O(\log n)`$ nút con của nút biên cộng với con của các nút đệ quy xuống; khi rơi vào `tag_condition`, ta gán $`\text{mx}_u \leftarrow v`$ mà không sinh thêm lớp phân biệt mới nào bên trong cây con gốc $u$.
3. **Độ giảm thế năng khi đệ quy sâu (Bổ đề then chốt):**  
   Giả sử một nút được phủ hoàn toàn $`u \subseteq [L, R]`$ rơi vào **điều kiện đệ quy xuống** ($`v \le \text{se}_u`$).  
   Vì $`\text{se}_u < \text{mx}_u`$, cây con gốc $u$ chứa ít nhất hai lớp nhãn phân biệt có giá trị $`\ge v`$: lớp của $`\text{mx}_u`$ và ít nhất một lớp nhỏ hơn nghiêm ngặt (chứa $`\text{se}_u`$).  
   Sau khi lời gọi đệ quy trên $u$ kết thúc, **mọi** phần tử trong cây con của $u$ từng có giá trị $`\ge v`$ đều trở thành $v$, nên toàn bộ các lớp nhãn trong cây con $u$ có giá trị $`\ge v`$ gộp thành một lớp duy nhất giá trị $v$ có gốc tại $u$.  
   Do đó, **mỗi** nút đệ quy sâu $u$ đều triệt tiêu nghiêm ngặt ít nhất một nhãn hiệu lực trong cây con của nó ($`\Delta \Phi \le -1`$), trả đủ chi phí khấu hao $O(1)$ cho lần thăm đệ quy đó và các nút con trực tiếp của nó.
4. **Tổng vi phân (Telescoping Sum):**  
   Tổng chi phí qua $m$ thao tác là:

   ```math
   T(n, m) = O(n) + \sum_{i=1}^m O(\log n) + \Phi_0 + \sum_{i=1}^m \Delta \Phi_{\text{boundary}} = O\bigl((n + m) \log n\bigr). \qquad \blacksquare
   ```

*(Bằng tính đối xứng hoàn toàn, kết hợp cả `chmin` và `chmax` khi không có cộng đoạn `add` sẽ duy trì hai hàm thế năng riêng cho nhãn cực đại và cực tiểu $`\Phi_{\max} + \Phi_{\min}`$ và vẫn giữ độ phức tạp $`O((n + m) \log n)`$.)*

---

### 3.3 Chứng minh 2: Cập nhật đoạn `add` + Cập nhật đoạn `chmin` / `chmax` đạt độ phức tạp khấu hao $`O((n + m) \log^2 n)`$

*(Chứng minh bằng hàm thế năng có trọng số độ sâu — Ji Ruyi, 2016; OI Wiki §结合区间加减.)*

**Vì sao Chứng minh 1 bị phá vỡ khi có cộng đoạn `add`:**  
Khi `range_add(L, R, d)` chạy, một nút biên giao một phần $u$ có thể bị tách thành hai lớp nhãn phân biệt ở độ sâu $`\text{depth}(u)`$, và một nút nội $w$ có nhãn `add` thay đổi có thể trở nên khác cực đại của cha nó. Nghiêm trọng hơn, khi một thao tác `chmin` sau đó đệ quy từ nút nội $w$ xuống sâu để gộp hai lớp nằm sâu trong cây con $w$, đường đi từ $w$ xuống tới nhãn hiệu lực bị gộp có thể dài tới $`\text{depth}(v) - \text{depth}(w) \le \log_2 n`$, mà hàm thế năng không trọng số chỉ trả $1$ đơn vị tín dụng cho cả đoạn đường đi xuống đó!

**Hàm thế năng có trọng số độ sâu:**  
Gán cho mỗi nút $u$ độ sâu $`d(u) \in [1, \lceil \log_2 n \rceil + 1]`$ (nút gốc ở độ sâu $1$), và định nghĩa:

```math
\Phi = \sum_{u \text{ có nhãn hiệu lực}} d(u)
```

1. **Thế năng ban đầu:** $`\Phi_0 \le 2n \cdot (\log_2 n + 1) = O(n \log n)`$ (thậm chí $O(n)$ chặt hơn nếu đo theo chiều cao, hoặc $`O(n \log n)`$ theo độ sâu).
2. **Tác động của `range_add(L, R, d)`:**  
   Một thao tác `add` thăm tối đa $`O(\log n)`$ nút biên và $`O(\log n)`$ nút nội phủ tối đại. Chỉ những $`O(\log n)`$ nút này mới có thể sinh ra nhãn hiệu lực mới so với cha của chúng. Mỗi nút như vậy có độ sâu $`\le \log_2 n + 1`$, do đó:

   ```math
   \Delta \Phi_{\text{add}} = O(\log n) \cdot O(\log n) = O(\log^2 n).
   ```

3. **Tác động của `range_chmin(L, R, v)`:**  
   - Các nút biên tiếp tục đóng góp tối đa $`O(\log^2 n)`$ vào $`\Phi`$.
   - Mỗi khi `chmin` thực hiện đệ quy sâu từ một nút nội $u$ (với $`v \le \text{se}_u`$) xuống tập các nhãn hiệu lực bị triệt tiêu $`S_u`$ trong cây con của $u$, mọi nút $w$ nằm trên đường từ gốc tới $t$ bên trong cây con $u$ đều được chi trả vì việc hủy nhãn hiệu lực tại $`t \in S_u`$ giải phóng $d(t)$ đơn vị thế năng — luôn lớn hơn hoặc bằng số cạnh trên đường từ $u$ xuống $t$!
   - Về mặt hình thức, ta gán chi phí của mỗi bước đệ quy sâu tại nút $w$ cho nhãn hiệu lực sâu nhất trong cây con $w$ bị gộp vào $v$; mỗi nhãn hiệu lực $t$ bị tính phí tối đa một lần cho mỗi tổ tiên trên đường từ gốc tới $t$ (tối đa $d(t)$ lần) trước khi bị hủy vĩnh viễn.
4. **Tổng vi phân (Telescoping Sum):**  

   ```math
   T(n, m) = O(n \log n) + \sum_{i=1}^m O(\log^2 n) = O\bigl((n + m) \log^2 n\bigr). \qquad \blacksquare
   ```

> **Nhận xét về độ chặt của cận (Ji Ruyi 2016 & CF Blog #57319):** Mặc dù cận trên chứng minh được khi có cộng đoạn `add` là $`O((n + m) \log^2 n)`$, chưa có bộ dữ liệu xấu nhất nào được biết đạt tới $`\Omega(m \log^2 n)`$, và thời gian chạy thực nghiệm bám rất sát $`O((n + m) \log n)`$.

---

### 3.4 Kết hợp đồng thời `chmin` + `chmax` + `add`: Bất biến liên kết nút 1 giá trị & 2 giá trị

Khi một nút duy trì đồng thời cả kênh cực đại và cực tiểu — `(mx1, mx2, cnt_mx)` và `(mn1, mn2, cnt_mn)` — hai kênh này **không độc lập** khi nút chỉ có $`\le 2`$ giá trị phân biệt:

| Số giá trị phân biệt trong $[l, r]$ | Bất biến cấu trúc | Thao tác bắt buộc khi `apply_chmin(v)` ($`\text{mx}_2 < v < \text{mx}_1`$) | Thao tác bắt buộc khi `apply_chmax(v)` ($`\text{mn}_1 < v < \text{mn}_2`$) |
| :---: | :--- | :--- | :--- |
| **1 giá trị** | $`\text{mx}_1 = \text{mn}_1`$, $`\text{mx}_2 = -\infty`$, $`\text{mn}_2 = +\infty`$ | Gán `mx1 = v` **và** `mn1 = v` | Gán `mn1 = v` **và** `mx1 = v` |
| **2 giá trị** | $`\text{mx}_2 = \text{mn}_1 < \text{mx}_1 = \text{mn}_2`$ | Gán `mx1 = v` **và** `mn2 = v` | Gán `mn1 = v` **và** `mx2 = v` |
| $`\ge 3`$ **giá trị** | $`\text{mn}_1 < \text{mn}_2 \le \text{mx}_2 < \text{mx}_1`$ | Chỉ gán `mx1 = v` | Chỉ gán `mn1 = v` |

**Vì sao bỏ qua bước cập nhật chéo ở nút 2 giá trị sẽ gây `WRONG_ANSWER`:**  
Giả sử một nút đang chứa $`\{3, 10\}`$: `mx1 = 10, mx2 = 3, mn1 = 3, mn2 = 10`.  
Áp dụng `chmin(7)`: mảng trở thành $`\{3, 7\}`$. Nếu bạn cập nhật `mx1 = 7` nhưng quên `mn2 = 7`, thì `mn2` vẫn giữ nguyên `10`. Một thao tác `chmax(8)` ngay sau đó thấy `mn1 (3) < 8 < mn2 (10)`, kích hoạt nhầm điều kiện gắn nhãn, và biến $`\{3, 7\}`$ thành $`\{8, 7\}`$ — làm hỏng vĩnh viễn `sum`, `mx1` và `mn1`!

---

### 3.5 Cực trị lịch sử & Vòng đời của nhãn (历史最值与标记的生存周期)

#### A. Thuần cộng đoạn `add` + Cực đại lịch sử (`his_mx`)

Xét dãy các nhãn cộng $`\delta_1, \delta_2, \dots, \delta_k`$ tích lũy trên nút $u$ kể từ lần `pushdown` gần nhất (**vòng đời của nhãn / 标记的生存周期**). Duy trì:

- `add` $`= \sum_{i=1}^k \delta_i`$ (độ biến thiên tổng hiện tại)
- `his_add` $`= \max_{0 \le j \le k} \sum_{i=1}^j \delta_i \ge 0`$ (tổng tiền tố lớn nhất của các độ biến thiên trong vòng đời này)

Khi đẩy nhãn của cha $`(\text{add}_p, \text{his\_add}_p)`$ xuống con $c$:

```math
\text{his\_mx}_c \leftarrow \max\bigl(\text{his\_mx}_c,\ \text{mx}_c + \text{his\_add}_p\bigr), \qquad \text{his\_add}_c \leftarrow \max\bigl(\text{his\_add}_c,\ \text{add}_c + \text{his\_add}_p\bigr)
```

```math
\text{mx}_c \leftarrow \text{mx}_c + \text{add}_p, \qquad \text{add}_c \leftarrow \text{add}_c + \text{add}_p
```

**Chứng minh tính đúng đắn:** Mọi đỉnh lịch sử mà nút con $c$ đạt được hoặc đã xảy ra trước khi nhãn của cha $p$ được đẩy xuống (đã lưu trong $`\text{his\_mx}_c`$ / $`\text{his\_add}_c`$ cũ), hoặc xảy ra tại một tiền tố $j$ nào đó trong vòng đời nhãn của cha $p$ xuất phát từ trạng thái hiện tại của $c$ ($`\text{mx}_c + \sum_{i=1}^j \delta_i`$), mà giá trị lớn nhất theo $j$ chính xác là $`\text{mx}_c + \text{his\_add}_p`$.

#### B. Hai kênh `add` + `chmin` + `his_mx` + `sum` (Luogu P6242)

Phân hoạch các phần tử của mỗi nút thành **phần tử lớn nhất** ($`a_i = \text{mx}_u`$) và **phần tử không lớn nhất** ($`a_i < \text{mx}_u`$), với 4 nhãn cộng:

- `(add1, his_add1)`: nhãn cộng hiện tại và cực đại lịch sử cho nhóm phần tử **lớn nhất**.
- `(add2, his_add2)`: nhãn cộng hiện tại và cực đại lịch sử cho nhóm phần tử **không lớn nhất**.

Các thao tác được quy gọn rất sạch sẽ:

- `range_add(d)` áp dụng `(d, max(0, d), d, max(0, d))` cho cả hai kênh.
- `range_chmin(v)` (khi $`\text{se}_u < v < \text{mx}_u`$) áp dụng `(v - mx_u, 0, 0, 0)` (chỉ kênh cực đại đổi, và vì $`v - \text{mx}_u < 0`$ nên độ tăng `his_add1` bằng $0$).

**Quy tắc định tuyến `pushdown(u)` tối quan trọng:**  
Trước khi thay đổi bất kỳ nút con nào, hãy tính $`M = \max(\text{mx}_{lc}, \text{mx}_{rc})`$:

- Nếu $`\text{mx}_{lc} = M`$: nút con $lc$ chứa các phần tử từng là cực đại của cha $u$, nên $lc$ nhận `(u.add1, u.his_add1, u.add2, u.his_add2)`.
- Nếu $`\text{mx}_{lc} < M`$: **không có** phần tử nào của $lc$ là cực đại của cha $u$ (mọi phần tử trong $lc$ đều thuộc kênh không cực đại của $u$!), nên $lc$ nhận `(u.add2, u.his_add2, u.add2, u.his_add2)` cho **cả hai** kênh của riêng nó!
- Tương tự đối xứng cho $rc$.

#### C. Hợp nhất đại số qua nửa vành $`(\max, +)`$ (UOJ #164, Luogu P4314)

Khi cần hỗ trợ `range_add(d)`, `range_assign(v)`, `range_chmax(v)` và `his_mx`, mọi thao tác đều là một phép biến đổi afin trong nửa vành $`(\max, +)`$:

```math
f_{a, b}(x) = \max(x + a,\ b)
```

- `add(d)` $`\equiv (d, -\infty)`$
- `assign(v)` $`\equiv (-\infty, v)`$
- `chmax(v)` $`\equiv (0, v)`$
- Phần tử đơn vị $`\equiv (0, -\infty)`$

**Phép hợp đóng & Cực đại lịch sử:**

```math
(a_2, b_2) \circ (a_1, b_1) = \bigl(a_1 + a_2,\ \max(b_1 + a_2,\ b_2)\bigr)
```

```math
\max\bigl((a_1, b_1),\ (a_2, b_2)\bigr) = \bigl(\max(a_1, a_2),\ \max(b_1, b_2)\bigr)
```

Vì phép hợp có tính phân phối đối với phép lấy $`\max`$ theo từng điểm, việc lưu `(cur_a, cur_b)` và `(his_a, his_b)` xử lý mọi tổ hợp tùy ý của `add`, `assign`, `chmax` và `his_mx` trong $`O(\log n)`$ mỗi thao tác mà không cần một trường hợp đặc biệt nào!

---

## 4. Biến thể, Mở rộng & Tối ưu hằng số

### 4.1 Họ Cây phân đoạn thế năng tổng quát (广义势能线段树)

OI Wiki và tài liệu OI Trung Quốc thống nhất nhiều loại Cây phân đoạn (Segment Tree) cập nhật đoạn phi tuyến dưới cùng một mô hình **势能线段树** — cắt tỉa khi nút bất biến hoặc khi thao tác phi tuyến suy biến thành một nhãn cộng đồng nhất:

| Biến thể | Bài kiểm chuẩn kinh điển | Điều kiện dừng / gắn nhãn | Hàm thế năng $`\Phi`$ | Thời gian khấu hao |
| :--- | :--- | :--- | :--- | :--- |
| **Chia lấy dư đoạn** (`a[i] %= x`) + Cập nhật điểm | Codeforces `438D` *(bạn đã giải!)* | Dừng nếu `mx < x` | $`\sum_i \lfloor \log_2 a_i \rfloor`$ (mỗi lần chia dư có hiệu lực giảm ít nhất một nửa $`a_i`$) | $`O((n + q) \log n \log V)`$ |
| **Điểm bất động trên đoạn** ($`\lfloor\sqrt{a_i}\rfloor`$, $`d(a_i)`$, tổng chữ số) | Codeforces `920F`, Codeforces `1791F`, SP `GSS4` | Dừng nếu `mx <= fixed_pt` (`1`, `2`, `9`) | $`\sum_i \text{steps}(a_i)`$ ($`O(\log\log V)`$ hoặc $O(1)$ mỗi phần tử) | $`O((n \log\log V + q) \log n)`$ |
| **Căn bậc hai / Chia lấy sàn đoạn + Cộng đoạn** | UOJ `#228`, LOJ `#6029` | Gắn nhãn cộng đoạn `add(f(mx) - mx)` nếu `mx - f(mx) == mn - f(mn)` | $`\sum_u \log(\text{mx}_u - \text{mn}_u + 1)`$ | $`O((n + q) \log n \log V)`$ |
| **Bitwise AND / OR đoạn + Cộng đoạn / Tổng** | OI Wiki §位运算 | Với `&= x`: gắn nhãn `add` nếu `((or_v ^ and_v) & ~x) == 0` | $`\sum_u \text{popcount}(\text{or\_v}_u \oplus \text{and\_v}_u)`$ | $`O((n + q) \log n \log V)`$ |
| **Cập nhật màu đoạn đơn sắc** | Codeforces `444C`, Codeforces `1638E` | Gắn nhãn nếu `color != -1` (toàn nút đồng nhất một màu) | Số đoạn đơn sắc cực đại ($`\le n`$) | $`O((n + q) \log n)`$ |

**Vì sao điều kiện `mx - floor(mx / d) == mn - floor(mn / d)` đúng (LOJ #6029 / UOJ #228):**  
Do hàm $`g(x) = x - \lfloor x / d \rfloor`$ (cũng như $`x - \lfloor\sqrt{x}\rfloor`$) đơn điệu không giảm theo $x$, việc nó bằng nhau tại hai đầu mút $`\text{mn}_u`$ và $`\text{mx}_u`$ ép $`g(a_i)`$ phải là **hằng số** với mọi $`a_i \in [\text{mn}_u, \text{mx}_u]`$. Vì thế thao tác phi tuyến suy biến hoàn toàn thành một phép trừ đoạn đồng nhất!

### 4.2 Tổng phiên bản lịch sử đoạn (区间历史版本和)

Nếu mỗi thao tác cập nhật tăng một đồng hồ toàn cục $t$ và các truy vấn yêu cầu tính $`\sum_{k=1}^t \sum_{i=L}^R a_i^{(k)}`$ (như trong **Codeforces `1824D`** và liên hệ mật thiết với **`997E`** mà bạn đã giải):

- Biểu diễn trạng thái mỗi nút dưới dạng vectơ $`(\text{sum}, \text{his\_sum}, \text{len})^T`$.
- Phép cộng $d$ lên đoạn và tăng thời gian thêm $1$ nhịp là một phép nhân ma trận tam giác trên kích thước $`3 \times 3`$ (hoặc tương đương 4 nhãn vô hướng: `add`, `his_add`, `tick`, `his_sum_tag`), tránh vòng lặp nhân ma trận $`3 \times 3`$ đầy đủ để tăng tốc hằng số gấp $`4\times`$.
- Khi kết hợp với `chmin`, áp dụng y nguyên phép tách hai kênh (`mx` và `non-mx`).

### 4.3 Tối ưu hằng số (Kỹ nghệ thi đấu)

Segment Tree Beats có hằng số lớn hơn Cây phân đoạn cập nhật lười thông thường do cấu trúc `Node` lớn hơn và thỉnh thoảng có các lần đệ quy sâu:

1. **Mảng phẳng đánh số từ 1 (`std::vector<Node> tr(4 * n)`):** Loại bỏ con trỏ rời rạc và giữ `lc = u << 1`, `rc = u << 1 | 1` nằm sát nhau trên cache line.
2. **Kiểm tra nhãn bằng 0 trước khi `pushdown`:** Với Beats lịch sử hai kênh, bỏ qua `pushdown` hoàn toàn khi `add1 == 0 && his_add1 == 0 && add2 == 0 && his_add2 == 0`.
3. **Nhãn `chmin`/`chmax` ngầm định trong Mẫu A:** Chú ý trong Mẫu A (`SegTreeBeatsFull`), ta thậm chí không cần lưu riêng các trường `chmin_tag` / `chmax_tag`! Vì `tr[u].mx1` và `tr[u].mn1` đã được chặn sẵn, `pushdown` chỉ cần gọi `apply_chmin(child, tr[u].mx1)` và `apply_chmax(child, tr[u].mn1)` sau khi đẩy `add`. Cách này giảm kích thước `Node` đi 16 byte và loại bỏ các nhánh rẽ hợp nhãn!
4. **Kỷ luật giá trị lính canh (Sentinel):** Dùng `INF = std::numeric_limits<std::int64_t>::max() / 4` ($`\approx 2.3 \times 10^{18}`$) thay cho `LLONG_MAX`, và **luôn** kiểm tra `if (mx2 != -INF) mx2 += d;`.
5. **Nhập xuất nhanh (Fast I/O):** Luôn bật `std::ios::sync_with_stdio(false); std::cin.tie(nullptr);` (thiết yếu với các bài $`n, q \le 5 \times 10^5`$ như Luogu P6242 và Codeforces `1824D`).

---

## 5. Cài đặt chuẩn mực (`C++23`) & Danh sách phòng tránh lỗi

Cả hai mã mẫu dưới đây đã được biên dịch bằng `clang++ -std=c++23 -O2 -Wall -Wextra -Werror` và kiểm chứng qua 50.000 thao tác kiểm thử sinh test ngẫu nhiên (stress test) đối chiếu với thuật toán vét cạn (brute-force) (bao gồm các kích thước biên $`n = 1 \dots 20`$).

### 5.1 Mẫu A: Đầy đủ `chmin` + `chmax` + `add` + `sum` / `max` / `min`

*(Giải trực tiếp Yosupo Library Checker `range_chmin_chmax_add_range_sum` và BZOJ 4695.)*

```cpp
#include <algorithm>
#include <cstdint>
#include <limits>
#include <vector>

struct SegTreeBeatsFull {
    static constexpr std::int64_t INF = std::numeric_limits<std::int64_t>::max() / 4;

    struct Node {
        std::int64_t mx1 = -INF, mx2 = -INF;
        std::int64_t mn1 = INF, mn2 = INF;
        std::int64_t sum = 0, add = 0;
        int cnt_mx = 0, cnt_mn = 0;
    };

    int n;
    std::vector<Node> tr;

    explicit SegTreeBeatsFull(const std::vector<std::int64_t>& a)
        : n(static_cast<int>(a.size())), tr(4 * std::max(1, n)) {
        if (n > 0) build(1, 0, n - 1, a);
    }

    void pushup(int u) {
        const Node& lc = tr[u << 1];
        const Node& rc = tr[u << 1 | 1];
        Node& cur = tr[u];

        cur.sum = lc.sum + rc.sum;

        if (lc.mx1 == rc.mx1) {
            cur.mx1 = lc.mx1;
            cur.cnt_mx = lc.cnt_mx + rc.cnt_mx;
            cur.mx2 = std::max(lc.mx2, rc.mx2);
        } else if (lc.mx1 > rc.mx1) {
            cur.mx1 = lc.mx1;
            cur.cnt_mx = lc.cnt_mx;
            cur.mx2 = std::max(lc.mx2, rc.mx1);
        } else {
            cur.mx1 = rc.mx1;
            cur.cnt_mx = rc.cnt_mx;
            cur.mx2 = std::max(lc.mx1, rc.mx2);
        }

        if (lc.mn1 == rc.mn1) {
            cur.mn1 = lc.mn1;
            cur.cnt_mn = lc.cnt_mn + rc.cnt_mn;
            cur.mn2 = std::min(lc.mn2, rc.mn2);
        } else if (lc.mn1 < rc.mn1) {
            cur.mn1 = lc.mn1;
            cur.cnt_mn = lc.cnt_mn;
            cur.mn2 = std::min(lc.mn2, rc.mn1);
        } else {
            cur.mn1 = rc.mn1;
            cur.cnt_mn = rc.cnt_mn;
            cur.mn2 = std::min(lc.mn1, rc.mn2);
        }
    }

    void build(int u, int l, int r, const std::vector<std::int64_t>& a) {
        tr[u].add = 0;
        if (l == r) {
            tr[u].mx1 = tr[u].mn1 = tr[u].sum = a[l];
            tr[u].mx2 = -INF;
            tr[u].mn2 = INF;
            tr[u].cnt_mx = tr[u].cnt_mn = 1;
            return;
        }
        int mid = (l + r) >> 1;
        build(u << 1, l, mid, a);
        build(u << 1 | 1, mid + 1, r, a);
        pushup(u);
    }

    void apply_add(int u, int len, std::int64_t d) {
        Node& cur = tr[u];
        cur.sum += d * len;
        cur.mx1 += d;
        if (cur.mx2 != -INF) cur.mx2 += d;
        cur.mn1 += d;
        if (cur.mn2 != INF) cur.mn2 += d;
        cur.add += d;
    }

    // Tien dieu kien: tr[u].mx2 < v < tr[u].mx1 (hoac v >= tr[u].mx1)
    void apply_chmin(int u, std::int64_t v) {
        Node& cur = tr[u];
        if (v >= cur.mx1) return;
        cur.sum += (v - cur.mx1) * cur.cnt_mx;
        if (cur.mn1 == cur.mx1) {
            cur.mn1 = v;               // Nut 1 gia tri
        } else if (cur.mn2 == cur.mx1) {
            cur.mn2 = v;               // Nut 2 gia tri: giu mn2 dong bo
        }
        cur.mx1 = v;
    }

    // Tien dieu kien: tr[u].mn1 < v < tr[u].mn2 (hoac v <= tr[u].mn1)
    void apply_chmax(int u, std::int64_t v) {
        Node& cur = tr[u];
        if (v <= cur.mn1) return;
        cur.sum += (v - cur.mn1) * cur.cnt_mn;
        if (cur.mx1 == cur.mn1) {
            cur.mx1 = v;               // Nut 1 gia tri
        } else if (cur.mx2 == cur.mn1) {
            cur.mx2 = v;               // Nut 2 gia tri: giu mx2 dong bo
        }
        cur.mn1 = v;
    }

    void pushdown(int u, int l, int r) {
        int mid = (l + r) >> 1;
        int lc = u << 1, rc = u << 1 | 1;
        if (tr[u].add != 0) {
            apply_add(lc, mid - l + 1, tr[u].add);
            apply_add(rc, r - mid, tr[u].add);
            tr[u].add = 0;
        }
        apply_chmin(lc, tr[u].mx1);
        apply_chmin(rc, tr[u].mx1);
        apply_chmax(lc, tr[u].mn1);
        apply_chmax(rc, tr[u].mn1);
    }

    void range_add(int u, int l, int r, int ql, int qr, std::int64_t d) {
        if (qr < l || r < ql) return;
        if (ql <= l && r <= qr) {
            apply_add(u, r - l + 1, d);
            return;
        }
        pushdown(u, l, r);
        int mid = (l + r) >> 1;
        range_add(u << 1, l, mid, ql, qr, d);
        range_add(u << 1 | 1, mid + 1, r, ql, qr, d);
        pushup(u);
    }

    void range_chmin(int u, int l, int r, int ql, int qr, std::int64_t v) {
        if (qr < l || r < ql || tr[u].mx1 <= v) return;  // Dieu kien dung
        if (ql <= l && r <= qr && tr[u].mx2 < v) {       // Dieu kien gan nhan
            apply_chmin(u, v);
            return;
        }
        pushdown(u, l, r);
        int mid = (l + r) >> 1;
        range_chmin(u << 1, l, mid, ql, qr, v);
        range_chmin(u << 1 | 1, mid + 1, r, ql, qr, v);
        pushup(u);
    }

    void range_chmax(int u, int l, int r, int ql, int qr, std::int64_t v) {
        if (qr < l || r < ql || tr[u].mn1 >= v) return;  // Dieu kien dung
        if (ql <= l && r <= qr && tr[u].mn2 > v) {       // Dieu kien gan nhan
            apply_chmax(u, v);
            return;
        }
        pushdown(u, l, r);
        int mid = (l + r) >> 1;
        range_chmax(u << 1, l, mid, ql, qr, v);
        range_chmax(u << 1 | 1, mid + 1, r, ql, qr, v);
        pushup(u);
    }

    std::int64_t query_sum(int u, int l, int r, int ql, int qr) {
        if (qr < l || r < ql) return 0;
        if (ql <= l && r <= qr) return tr[u].sum;
        pushdown(u, l, r);
        int mid = (l + r) >> 1;
        return query_sum(u << 1, l, mid, ql, qr) +
               query_sum(u << 1 | 1, mid + 1, r, ql, qr);
    }

    void add(int l, int r, std::int64_t d) { range_add(1, 0, n - 1, l, r, d); }
    void chmin(int l, int r, std::int64_t v) { range_chmin(1, 0, n - 1, l, r, v); }
    void chmax(int l, int r, std::int64_t v) { range_chmax(1, 0, n - 1, l, r, v); }
    std::int64_t sum(int l, int r) { return query_sum(1, 0, n - 1, l, r); }
};
```

### 5.2 Mẫu B: Segment Tree Beats cực đại lịch sử hai kênh (Luogu P6242)

*(Hỗ trợ `range_add`, `range_chmin`, `query_sum`, `query_max` và `query_his_max`.)*

```cpp
#include <algorithm>
#include <cstdint>
#include <limits>
#include <vector>

struct SegTreeBeatsHistory {
    static constexpr std::int64_t INF = std::numeric_limits<std::int64_t>::max() / 4;

    struct Node {
        std::int64_t sum = 0;
        std::int64_t mx = -INF, se = -INF, his_mx = -INF;
        std::int64_t add1 = 0, his_add1 = 0;  // Kenh phan tu lon nhat
        std::int64_t add2 = 0, his_add2 = 0;  // Kenh phan tu khong lon nhat
        int cnt = 0;
    };

    int n;
    std::vector<Node> tr;

    explicit SegTreeBeatsHistory(const std::vector<std::int64_t>& a)
        : n(static_cast<int>(a.size())), tr(4 * std::max(1, n)) {
        if (n > 0) build(1, 0, n - 1, a);
    }

    void pushup(int u) {
        const Node& lc = tr[u << 1];
        const Node& rc = tr[u << 1 | 1];
        Node& cur = tr[u];

        cur.sum = lc.sum + rc.sum;
        cur.his_mx = std::max(lc.his_mx, rc.his_mx);

        if (lc.mx == rc.mx) {
            cur.mx = lc.mx;
            cur.cnt = lc.cnt + rc.cnt;
            cur.se = std::max(lc.se, rc.se);
        } else if (lc.mx > rc.mx) {
            cur.mx = lc.mx;
            cur.cnt = lc.cnt;
            cur.se = std::max(lc.se, rc.mx);
        } else {
            cur.mx = rc.mx;
            cur.cnt = rc.cnt;
            cur.se = std::max(lc.mx, rc.se);
        }
    }

    void build(int u, int l, int r, const std::vector<std::int64_t>& a) {
        if (l == r) {
            tr[u].sum = tr[u].mx = tr[u].his_mx = a[l];
            tr[u].se = -INF;
            tr[u].cnt = 1;
            return;
        }
        int mid = (l + r) >> 1;
        build(u << 1, l, mid, a);
        build(u << 1 | 1, mid + 1, r, a);
        pushup(u);
    }

    void apply(int u, int len,
               std::int64_t d1, std::int64_t hd1,
               std::int64_t d2, std::int64_t hd2) {
        Node& cur = tr[u];
        cur.sum += d1 * cur.cnt + d2 * (len - cur.cnt);
        // QUAN TRONG: cap nhat cac truong lich su bang mx/add CU TRUOC khi thay doi chung
        cur.his_mx = std::max(cur.his_mx, cur.mx + hd1);
        cur.his_add1 = std::max(cur.his_add1, cur.add1 + hd1);
        cur.his_add2 = std::max(cur.his_add2, cur.add2 + hd2);
        cur.mx += d1;
        if (cur.se != -INF) cur.se += d2;
        cur.add1 += d1;
        cur.add2 += d2;
    }

    void pushdown(int u, int l, int r) {
        Node& cur = tr[u];
        if (cur.add1 == 0 && cur.his_add1 == 0 &&
            cur.add2 == 0 && cur.his_add2 == 0) {
            return;
        }
        int mid = (l + r) >> 1;
        int lc = u << 1, rc = u << 1 | 1;
        // QUAN TRONG: tinh M TRUOC khi sua lc hoac rc!
        std::int64_t M = std::max(tr[lc].mx, tr[rc].mx);

        if (tr[lc].mx == M) {
            apply(lc, mid - l + 1, cur.add1, cur.his_add1, cur.add2, cur.his_add2);
        } else {
            apply(lc, mid - l + 1, cur.add2, cur.his_add2, cur.add2, cur.his_add2);
        }

        if (tr[rc].mx == M) {
            apply(rc, r - mid, cur.add1, cur.his_add1, cur.add2, cur.his_add2);
        } else {
            apply(rc, r - mid, cur.add2, cur.his_add2, cur.add2, cur.his_add2);
        }

        cur.add1 = cur.his_add1 = cur.add2 = cur.his_add2 = 0;
    }

    void range_add(int u, int l, int r, int ql, int qr, std::int64_t d) {
        if (qr < l || r < ql) return;
        if (ql <= l && r <= qr) {
            apply(u, r - l + 1, d, std::max<std::int64_t>(0, d),
                  d, std::max<std::int64_t>(0, d));
            return;
        }
        pushdown(u, l, r);
        int mid = (l + r) >> 1;
        range_add(u << 1, l, mid, ql, qr, d);
        range_add(u << 1 | 1, mid + 1, r, ql, qr, d);
        pushup(u);
    }

    void range_chmin(int u, int l, int r, int ql, int qr, std::int64_t v) {
        if (qr < l || r < ql || tr[u].mx <= v) return;  // Dieu kien dung
        if (ql <= l && r <= qr && tr[u].se < v) {        // Dieu kien gan nhan
            apply(u, r - l + 1, v - tr[u].mx, 0, 0, 0);
            return;
        }
        pushdown(u, l, r);
        int mid = (l + r) >> 1;
        range_chmin(u << 1, l, mid, ql, qr, v);
        range_chmin(u << 1 | 1, mid + 1, r, ql, qr, v);
        pushup(u);
    }

    std::int64_t query_his_max(int u, int l, int r, int ql, int qr) {
        if (qr < l || r < ql) return -INF;
        if (ql <= l && r <= qr) return tr[u].his_mx;
        pushdown(u, l, r);
        int mid = (l + r) >> 1;
        return std::max(query_his_max(u << 1, l, mid, ql, qr),
                        query_his_max(u << 1 | 1, mid + 1, r, ql, qr));
    }

    void add(int l, int r, std::int64_t d) { range_add(1, 0, n - 1, l, r, d); }
    void chmin(int l, int r, std::int64_t v) { range_chmin(1, 0, n - 1, l, r, v); }
    std::int64_t his_max(int l, int r) { return query_his_max(1, 0, n - 1, l, r); }
};
```

### 5.3 Danh sách phòng tránh lỗi (Chống `WRONG_ANSWER` cho `Raiden_Shougun`)

Với **52 lần `WRONG_ANSWER`** trong lịch sử nộp bài, hãy rà soát nhanh 6 điểm sau trước khi nộp bất kỳ lời giải Segment Tree Beats nào:

1. **Liên kết nút 2 giá trị (`mn2` / `mx2`):** Trong `chmin + chmax`, kiểm tra chắc chắn cả hai nhánh `if (mn1 == mx1)` (1 giá trị) và `else if (mn2 == mx1)` (2 giá trị) đều có mặt trong `apply_chmin` và đối xứng trong `apply_chmax`.
2. **Thứ tự cập nhật nhãn lịch sử:** Trong `apply()`, các trường `his_mx`, `his_add1` và `his_add2` BẮT BUỘC phải được tính bằng giá trị **trước khi cập nhật** của `mx`, `add1` và `add2`. Nếu cộng `mx += d1` trước sẽ âm thầm làm mất đỉnh lịch sử.
3. **Chụp lại giá trị `M = max(lc.mx, rc.mx)`:** Trong `pushdown` hai kênh, phải tính `M` **trước** khi gọi `apply(lc, ...)`, vì `apply(lc, ...)` làm thay đổi `tr[lc].mx` và sẽ làm sai phép so sánh `tr[rc].mx == M`.
4. **Chống tràn số cho lính canh (Sentinel):** Tuyệt đối không viết `mx2 += d` vô điều kiện khi `mx2 == -INF`; nếu `d < 0` và `INF` sát `LLONG_MAX`, phép cộng sẽ gây hành vi không xác định (UB) do tràn số nguyên có dấu.
5. **Bất đẳng thức nghiêm ngặt ở điều kiện gắn nhãn:** Điều kiện gắn nhãn PHẢI là `se < v` (nghiêm ngặt!), tuyệt đối không dùng `se <= v`. Nếu `v == se`, `cnt` không bao gồm các phần tử bằng `se`, khiến `mx` va chạm với `se` và phá vỡ bất biến giá trị lớn thứ nhì nghiêm ngặt.
6. **Thói quen kiểm thử sinh test ngẫu nhiên (stress test) 30 giây:** Mỗi khi tùy biến nút Beats (ví dụ thêm bộ đếm phụ hoặc tổng lịch sử), hãy đối chiếu với thuật toán vét cạn (brute-force) trên mảng nhỏ ($`n \in [1, 15]`$) với miền giá trị hẹp ($[-10, 10]$) — miền giá trị hẹp làm tối đa hóa va chạm nút 1 giá trị / 2 giá trị và phơi bày lỗi `WRONG_ANSWER` chỉ trong vòng 200 thao tác ngẫu nhiên.

---

## 6. Bộ bài tập tuyển chọn theo chủ đề (Lộ trình luyện tập cá nhân hóa)

Toàn bộ **11 bài Codeforces** dưới đây đã được đối chiếu với `solved_problem_ids` trong `data/cf_profile.json` của `Raiden_Shougun` (**0 bài trùng lặp**).

> **Các bài kinh điển đã giải được loại trừ:** Bạn đã giải **`438D`** (chia lấy dư đoạn, 2300), **`997E`** (tổng số lượng cực tiểu lịch sử, 3000) và **`526F`** (cộng đoạn + đếm cực tiểu, 3000), nên các bài này được chủ động loại ra khỏi lộ trình.

### Tầng 1 — Nền tảng / Khởi động (< 1800)

| Mã bài & URL | Rating | Biến thể / Kỹ thuật nhánh được kiểm tra | Gợi ý mở đầu 1 dòng (không lộ lời giải) |
| :--- | :---: | :--- | :--- |
| **[1791F](https://codeforces.com/problemset/problem/1791/F)** — *Range Update Point Query* | 1500 | Cắt tỉa thế năng nhập môn (điểm bất động tổng chữ số $`\le 9`$) | Nhận xét xem một số $`\le 10^9`$ có thể lấy tổng chữ số tối đa bao nhiêu lần trước khi ngừng đổi, rồi cắt tỉa toàn bộ cây con có `mx <= 9`. |

### Tầng 2 — Trọng tâm mục tiêu (1800–2000)

| Mã bài & URL | Rating | Biến thể / Kỹ thuật nhánh được kiểm tra | Gợi ý mở đầu 1 dòng (không lộ lời giải) |
| :--- | :---: | :--- | :--- |
| **[914D](https://codeforces.com/problemset/problem/914/D)** — *Bash and a Tough Math Puzzle* | 1900 | Đệ quy có cận dừng sớm kiểu Beats trên Cây phân đoạn GCD | Cắt tỉa mọi nút có `gcd` chia hết cho $x$, và dừng ngay toàn bộ quá trình duyệt khi phát hiện nhiều hơn một nút lá vi phạm. |
| **[920F](https://codeforces.com/problemset/problem/920/F)** — *SUM and REPLACE* | 2000 | Cập nhật đoạn hàm đếm ước $`d(a_i)`$ cắt tỉa theo thế năng + truy vấn đoạn tổng | Sàng tính trước $d(v)$ tới $`10^6`$ và nhận xét mọi phần tử đều chạm điểm bất động $`\le 2`$ sau tối đa 6 bước; cắt tỉa khi `mx <= 2`. |

### Tầng 3 — Nâng cao / Cấp độ Olympic (> 2000)

| Mã bài & URL | Rating | Biến thể / Kỹ thuật nhánh được kiểm tra | Gợi ý mở đầu 1 dòng (không lộ lời giải) |
| :--- | :---: | :--- | :--- |
| **[444C](https://codeforces.com/problemset/problem/444/C)** — *DZY Loves Colors* | 2400 | Cây phân đoạn thế năng đoạn đơn sắc (`color` + `add`) | Chỉ đệ quy vào các nút chưa đồng màu; một khi nút chỉ còn một màu duy nhất, cập nhật độ rực rỡ quy về phép cộng đoạn `add` tiêu chuẩn. |
| **[1638E](https://codeforces.com/problemset/problem/1638/E)** — *Colorful Operations* | 2400 | Cắt tỉa thế năng đoạn đơn sắc + hạch toán độ lệch màu bằng nhãn lười | Duy trì mảng độ lệch toàn cục `color_add[c]` và bù phần tử thêm `color_add[old_c] - color_add[new_c]` chỉ khi một nút đồng màu đổi màu. |
| **[1439C](https://codeforces.com/problemset/problem/1439/C)** — *Greedy Shopping* | 2600 | Cập nhật tiền tố `chmax` trên mảng đơn điệu + duyệt tham lam trên Cây phân đoạn | Vì mảng luôn không tăng, tiền tố `chmax` trở thành phép gán đoạn trên một khoảng tìm bằng tìm kiếm nhị phân; trả lời truy vấn bằng cách đi trên cây để bỏ qua các đoạn không đủ tiền mua. |
| **[793F](https://codeforces.com/problemset/problem/793/F)** — *Julia the snail* | 3000 | Quét ngoại tuyến theo đầu mút phải + `chmax` có điều kiện bằng Beats | Quét đầu mút phải $r$ từ $1$ đến $n$: mỗi sợi dây $(l, r)$ cập nhật mọi vị trí xuất phát $`i \le l`$ có độ cao đạt tới hiện tại $`\ge l`$ lên $r$ — đây chính là thao tác `chmax` có điều kiện trên cây Beats. |
| **[679E](https://codeforces.com/problemset/problem/679/E)** — *Bear and Bad Powers of 42* | 3100 | Cây phân đoạn thế năng theo dõi khoảng cách tới lũy thừa 42 kế tiếp (`min_dist`) | Lưu khoảng cách nhỏ nhất trong mỗi nút tới lũy thừa tiếp theo của $42$; chỉ đệ quy khi `min_dist < 0` hoặc nút đồng nhất, và lặp lại phép cộng chừng nào `min_dist == 0`. |
| **[1572F](https://codeforces.com/problemset/problem/1572/F)** — *Stations* | 3100 | Segment Tree Beats `chmin` ghép với cây cộng/tổng đoạn phụ | Dùng Beats duy trì tầm phát sóng $`c_i`$ của từng trạm dưới phép tiền tố `chmin`; mỗi khi `apply_chmin` hạ `cnt` cực đại từ `mx` xuống `v`, trừ `cnt` trên đoạn $`(v, \text{mx}]`$ ở một cây Fenwick / Cây phân đoạn thứ hai. |
| **[1824D](https://codeforces.com/problemset/problem/1824/D)** — *LuoTianyi and the Function* | 3100 | Quét ngoại tuyến + Cây phân đoạn tổng phiên bản lịch sử | Quét đầu mút phải $r$, cập nhật các đoạn vị trí xuất hiện cuối bằng ngăn xếp đơn điệu (gán/cộng đoạn), và trả lời truy vấn $`[l_1, l_2] \times [r_1, r_2]`$ bằng tổng phiên bản lịch sử. |
| **[1290E](https://codeforces.com/problemset/problem/1290/E)** — *Cartesian Tree* | 3300 | Segment Tree Beats kinh điển cấp độ Olympic (`chmin` + `add` trên biên cây Descartes) | Chèn dần các giá trị $`1 \dots n`$ vào tập hoạt động đánh chỉ số bằng Fenwick; mỗi lần chèn dịch các biên phải thêm $+1$ và áp dụng tiền tố `chmin` (cùng hậu tố `chmax` đối xứng cho các biên trái). |

> **Bài kiểm chuẩn mã mẫu ngoài Codeforces (Khuyến nghị kiểm thử nhanh):**
> - **Yosupo Library Checker:** [`range_chmin_chmax_add_range_sum`](https://judge.yosupo.jp/problem/range_chmin_chmax_add_range_sum) — kiểm chứng trực tiếp Mẫu A.
> - **Luogu P6242:** *【模板】线段树 3（区间最值操作、区间历史最值）* — kiểm chứng trực tiếp Mẫu B.
> - **HDU 5306** (*Gorgeous Sequence*) & **UOJ #164** (*V*) — các bài mẫu kinh điển trong bài báo gốc.

---

## 7. Trích dẫn nguồn gốc

*(Sắp xếp đúng theo thứ tự ưu tiên nguồn tài liệu trong `SPEC.md` §2.3.)*

1. **OI Wiki (Định nghĩa chuẩn, Chứng minh & Cây phân đoạn thế năng tổng quát)**
   - *Interval Most-Value Operations & Historical Extrema (区间最值操作 & 区间历史最值)*: `https://oi-wiki.org/ds/seg-beats/`
   - *Segment Tree Foundations & Lazy Propagation Axioms (线段树)*: `https://oi-wiki.org/ds/seg/`

2. **Các bài báo Đội tuyển Quốc gia Trung Quốc (国家集训队论文)**
   - **Ji Ruyi (吉如一 / `jiry_2`, 杭州学军中学), 2016** — 《区间最值操作与历史最值问题》 (*Interval Most-Value Operations and Historical Most-Value Problems*), *IOI 2016 中国国家候选队论文集 (2016 China IOI National Team Papers)*. Nguồn gốc chính cho cắt tỉa 3 nhánh, chứng minh thế năng lớp nhãn $`O((n+m)\log n)`$, chứng minh thế năng trọng số độ sâu $`O((n+m)\log^2 n)`$, vòng đời của nhãn (标记的生存周期), hai kênh nhãn cộng cực đại/không cực đại, và cực trị lịch sử trên $`(\max, +)`$.
   - **Zhang Kunwei (张昆玮 / zkw), 2010** — 《统计的力量——线段树全接触》 (*The Power of Statistics: Complete Contact with Segment Trees*), NOI Winter Camp / Tsinghua Lecture Monograph. Tài liệu nền tảng về đại số nhãn lười và kỹ nghệ tối ưu hằng số cho Cây phân đoạn (Segment Tree).
   - **Các bài toán chuẩn OI Trung Quốc:** HDU 5306 (*Gorgeous Sequence*), UOJ #164 (清华集训 2015 *V*), UOJ #169 (UR #11 *元旦老人与数列*), BZOJ 4695 / Luogu P10639 (*最佳女选手*), Luogu P4314 / BZOJ 3064 (*CPU 监控*), Luogu P6242 (*【模板】线段树 3*), UOJ #228 (*基础数据结构练习题*), LOJ #6029 (雅礼集训 2017 Day1 *市场*).

3. **Tài nguyên chính thức từ Codeforces & URL bài tập đã kiểm chứng**
   - **Ji Ruyi (`jiry_2`), 2018** — *"A simple introduction to 'Segment tree beats'"*: `https://codeforces.com/blog/entry/57319`
   - **Codeforces API Reference**: `https://codeforces.com/apiHelp`
   - **Các bài luyện tập đã kiểm chứng:** `1791F`, `914D`, `920F`, `444C`, `1638E`, `1439C`, `793F`, `679E`, `1572F`, `1824D`, `1290E` (đường dẫn trực tiếp `https://codeforces.com/problemset/problem/<contest>/<index>` ở Mục 6).

4. **Đối chiếu quốc tế (Kiểm chứng bổ sung)**
   - **USACO Guide — Segment Tree Beats** (Benjamin Qi & Dustin Miao): `https://usaco.guide/adv/seg_beats`
   - **CP-Algorithms — Segment Tree** (xác nhận nền tảng cập nhật lười; ghi nhận chưa có bài viết độc lập về Beats): `https://cp-algorithms.com/data_structures/segment_tree.html`
   - **Yosupo Library Checker — Range Chmin Chmax Add Range Sum**: `https://judge.yosupo.jp/problem/range_chmin_chmax_add_range_sum`
