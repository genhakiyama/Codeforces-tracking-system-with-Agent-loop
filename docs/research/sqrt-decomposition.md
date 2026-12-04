# Ghi chú nghiên cứu nguồn sơ cấp: Chia căn (Sqrt Decomposition / 分块 / 根号分治 / 莫队)

- **Ngày biên soạn (UTC):** 2026-12-03
- **Chủ đề mục tiêu:** Chia căn (`sqrt decomposition` / 分块思想 / 块状数组 / 根号分治 / 莫队算法 / 块状链表 / Sqrt Tree)
- **Hiệu chỉnh theo tài khoản:** `Raiden_Shougun` (Rating 1764, Expert; Khung luyện tập khuyến nghị 1800–2000; Ngôn ngữ ưu tiên `C++23`; các verdict không phải `AC` chiếm ưu thế: `WRONG_ANSWER` 52/126, `RUNTIME_ERROR` 4/126, `TIME_LIMIT_EXCEEDED` 4/126; bài chia căn đã giải `455D` được loại trừ rõ ràng khỏi danh sách gợi ý)
- **Thứ tự ưu tiên nguồn (`SPEC.md` §2.3):**
  1. OI Wiki (`https://oi-wiki.org/`)
  2. Tuyển tập bài báo Đội tuyển Quốc gia Trung Quốc (国家集训队论文 / NOI & IOI China National Team Papers)
  3. Codeforces API & lời giải chính thức (`https://codeforces.com/apiHelp`, `https://codeforces.com/problemset`)
  4. Đối chiếu quốc tế (CP-Algorithms, USACO Guide)

---

## 1. Nguồn sơ cấp từ OI Wiki (`https://oi-wiki.org/`)

### 1.1 Chia căn & Mảng phân khối (分块思想 / 块状数组) — `https://oi-wiki.org/ds/decompose/`

*(Cũng được lập chỉ mục tại `https://oi-wiki.org/ds/block-array/` và `https://oi-wiki.org/ds/`.)*

#### A. Định nghĩa chuẩn & Cân bằng độ phức tạp

- **Ý tưởng cốt lõi:** Phân hoạch một dãy độ dài $n$ thành $`\lceil n / B \rceil`$ khối liên tiếp có kích thước khối $B$ (thường chọn $`B \approx \sqrt{n}`$). Mỗi chỉ số $`i \in [0, n-1]`$ thuộc khối $`\text{bel}[i] = \lfloor i / B \rfloor`$, trong đó khối $b$ phủ đoạn $`[L_b, R_b] = [bB, \min(n-1, (b+1)B - 1)]`$.
- **Phân rã Truy vấn đoạn / Cập nhật đoạn thành hai phần:** Bất kỳ đoạn $[l, r]$ nào đều được phân rã thành:
  1. Tối đa **2 khối lẻ (khối biên)** (散块), mỗi khối chứa $< B$ phần tử, xử lý từng phần tử một (hoặc xây dựng lại cục bộ).
  2. Tối đa $`\lfloor n / B \rfloor`$ **khối nguyên (khối bên trong)** (整块), xử lý trong $O(1)$ mỗi khối thông qua thông tin tổng hợp cấp khối và nhãn lười (lazy tag).
- **Cân bằng chi phí chính xác (Kích thước khối $B$ tổng quát):**
  - Nếu một khối lẻ tốn $`O(B \cdot f_1)`$ và mỗi khối nguyên tốn $`O(f_2)`$, chi phí một thao tác là:

    ```math
    T(B) = O\!\left(B \cdot f_1 + \frac{n}{B} \cdot f_2\right)
    ```

  - Theo bất đẳng thức AM-GM, giá trị tối ưu là $`B^* = \sqrt{\frac{n \cdot f_2}{f_1}}`$, cho độ phức tạp $`T(B^*) = O(\sqrt{n \cdot f_1 f_2})`$.
  - **Ví dụ (Cập nhật đoạn cộng thêm + Truy vấn đoạn đếm số phần tử $< x$):** Duy trì một bản sao đã sắp xếp cho mỗi khối cho $`f_1 = \log B`$ (hoặc $O(B)$ bằng cách trộn hai nửa đã sắp xếp mà không tốn thêm nhân tử $`\log B`$!) cho thao tác cập nhật và $`f_2 = \log B`$ (tìm kiếm nhị phân trên mỗi khối nguyên) cho thao tác truy vấn. Chọn $`B = \sqrt{n \log n}`$ tối ưu cho $`O(\sqrt{n \log n})`$ mỗi thao tác.
- **Tại sao Chia căn thành công ở nơi Segment Tree thất bại:**
  - Segment Tree đòi hỏi một **vị nhóm có tính kết hợp (associative monoid)** (và các tự đồng cấu có tính phân phối cho nhãn lười) để gộp hai đoạn con trong $O(1)$.
  - Phân khối (Block Decomposition) chỉ cần duy trì thông tin trên *các khối nguyên liên tiếp* kết hợp vét cạn (brute-force) $O(B)$ phần tử ở biên — cho phép giải các truy vấn **không thể gộp (non-mergable)** như **tìm yếu vị đoạn trực tuyến (online range mode / 区间众数)**, **thống kê thứ tự trên khối đã sắp xếp**, và **con trỏ nhảy thoát khối**.

#### B. Cân bằng căn (根号平衡) — Đánh đổi bất đối xứng $`O(1) / O(\sqrt{n})`$

- **Định nghĩa:** Khi một thuật toán thực hiện $U$ lần cập nhật và $Q$ lần truy vấn với $`U \gg Q`$ hoặc $`Q \gg U`$ (chẳng hạn bên trong Thuật toán Mo nơi con trỏ di chuyển $`O(n\sqrt{m})`$ lần nhưng chỉ truy vấn $O(m)$ lần), ta chọn một cấu trúc phân khối đẩy nhân tử $`\sqrt{n}`$ về phía thao tác ít xảy ra hơn:
  - **Cập nhật điểm** $O(1)$ / **Truy vấn tiền tố hoặc đoạn** $`O(\sqrt{n})`$ **(Phân khối trên miền giá trị / 值域分块):** Duy trì tần suất phần tử `cnt[v]` và tổng tần suất khối `bcnt[v / B]`. Cập nhật điểm tăng cả hai trong $O(1)$. Tìm phần tử nhỏ thứ $k$ hoặc tổng đoạn theo miền giá trị chỉ cần duyệt $`\le \lceil V/B \rceil`$ khối và $`\le B`$ phần tử trong khối đích, tốn $`O(\sqrt{V})`$.
  - **Cập nhật điểm** $`O(\sqrt{n})`$ / **Truy vấn tiền tố hoặc đoạn** $O(1)$: Duy trì mảng tổng tiền tố bên trong từng khối và mảng tổng tiền tố giữa các khối. Cập nhật chỉ số $i$ sửa $O(B)$ phần tử hậu tố trong khối $`\text{bel}[i]`$ và $O(n/B)$ tổng tiền tố của các khối; truy vấn tổng tiền tố chỉ cần đọc hai ô mảng trong $O(1)$.
- **Ứng dụng kinh điển:** Kết hợp Thuật toán Mo ($`O(n\sqrt{m})`$ cập nhật, $O(m)$ truy vấn) với phân khối trên miền giá trị cập nhật $O(1)$ / truy vấn $`O(\sqrt{n})`$ giúp khử hoàn toàn nhân tử $`\log n`$ của Fenwick/Segment Tree, giảm $`O(n\sqrt{m}\log n)`$ xuống $`O(n\sqrt{m} + m\sqrt{n})`$.

#### C. Chia khối theo thời gian / Tái cấu trúc định kỳ (定期重构 / 对操作分块)

- **Cơ chế:** Chia luồng $q$ thao tác thành các lô (batch) kích thước $`B \approx \sqrt{q}`$.
  - Duy trì một **cấu trúc toàn cục tĩnh** (xây dựng trong $`O(T_{\text{build}})`$) phản ánh toàn bộ các cập nhật đã chốt trước lô hiện tại.
  - Lưu $`\le B`$ cập nhật trong lô hiện tại vào một bộ đệm (buffer) nhỏ.
  - Với mỗi truy vấn, kết hợp kết quả từ cấu trúc tĩnh với việc kiểm tra vét cạn trên toàn bộ $`\le B`$ cập nhật trong bộ đệm ($`O(B \cdot T_{\text{check}})`$).
  - Khi bộ đệm đầy kích thước $B$, xây dựng lại cấu trúc toàn cục từ đầu và xóa rỗng bộ đệm.
- **Tổng độ phức tạp:**

  ```math
  O\!\left(\frac{q}{B} \cdot T_{\text{build}} + q \cdot B \cdot T_{\text{check}}\right) \implies B^* = \sqrt{\frac{T_{\text{build}}}{T_{\text{check}}}}
  ```

- **Ví dụ kinh điển trên cây (CF 342E — Xenia and Tree):** `T_build = O(n)` (BFS đa nguồn từ tất cả các đỉnh đỏ), `T_check = O(\log n)` (khoảng cách LCA bằng nâng nhị phân, hoặc $O(1)$ bằng Euler Tour + Sparse Table RMQ). Chọn $`B = \sqrt{q}`$ với LCA $O(1)$ cho $`O((n + q)\sqrt{q})`$.

---

### 1.2 Danh sách liên kết khối (Block Linked List / 块状链表) — `https://oi-wiki.org/ds/block-list/`

- **Định nghĩa:** Một danh sách liên kết đơn/đôi mà mỗi nút lưu một mảng dung lượng cố định (chunk) kích thước $`\Theta(\sqrt{n})`$. Kết hợp khả năng nối/tách cấu trúc $O(1)$ của danh sách liên kết với tính cục bộ bộ nhớ liên tiếp của mảng.
- **Bất biến (Invariant) & Duy trì:**
  - Kích thước khối mục tiêu $`B = \Theta(\sqrt{n})`$.
  - **Tách khối (`split(node, pos)`):** Khi kích thước một khối vượt quá $2B$ sau khi chèn, tách thành hai khối kích thước $`\approx B`$ trong $O(B)$.
  - **Gộp khối (`maintain()`):** Bất cứ khi nào hai khối kề nhau thỏa mãn `size(u) + size(v) <= B`, gộp chúng trong $O(B)$ để tránh phân mảnh thành $`\Theta(n)`$ khối quá nhỏ.
- **Độ phức tạp:** Định vị theo chỉ số, chèn đoạn, xóa đoạn và trích xuất xâu con đều chạy trong $`O(\sqrt{n})`$ thời gian khấu hao (và $`O(\sqrt{n})`$ trong trường hợp xấu nhất mỗi thao tác nếu tách/gộp được thực hiện ngay lập tức).

---

### 1.3 Sqrt Tree (根号树) — `https://oi-wiki.org/ds/sqrt-tree/`

- **Định nghĩa:** Một cấu trúc phân khối đệ quy hỗ trợ mọi phép toán **nửa nhóm kết hợp (associative semigroup)** $`\oplus`$ (không yêu cầu tính lũy đẳng hay có nghịch đảo — dùng được cho nhân ma trận, tích đoạn modulo $M$, min/max, v.v.).
- **Xây dựng:**
  - Chia mảng kích thước $n$ thành các khối kích thước $`B = \lceil \sqrt{n} \rceil`$.
  - Tiền xử lý cho mỗi khối: `prefix[i]` (tích từ đầu khối tới $i$) và `suffix[i]` (tích từ $i$ tới cuối khối) trong $O(n)$.
  - Tiền xử lý `between[b1][b2]` (tích các khối nguyên $`b_1 \dots b_2`$) trong $`O((\sqrt{n})^2) = O(n)`$ (hoặc $O(n)$ thông qua một mảng chỉ số cấp hai kích thước $`\sqrt{n}`$ khi cần hỗ trợ cập nhật).
  - Đệ quy vào bên trong mỗi khối kích thước $`\sqrt{n}`$ để xử lý các truy vấn có $l$ và $r$ nằm trong **cùng một khối**.
- **Độ phức tạp:**
  - **Độ sâu đệ quy:** $`T(n) = \sqrt{n} \cdot T(\sqrt{n}) + O(n) \implies O(n \log \log n)`$ thời gian xây dựng và $`O(n \log \log n)`$ bộ nhớ.
  - **Truy vấn đoạn tĩnh:** Bằng cách đệm $n$ lên lũy thừa của $2$, tầng cao nhất mà $l$ và $r$ rơi vào hai khối khác nhau được tìm trong $O(1)$ bằng `std::bit_width(l ^ r)` (hoặc `__builtin_clz`), nhờ đó mọi truy vấn đoạn `[l, r]` được trả lời trong $O(1)$ (tối đa 2 phép gộp nửa nhóm: `suffix[l] ⊕ between[bl+1][br-1] ⊕ prefix[r]`).
  - **Cập nhật điểm:** Xây dựng lại khối bị ảnh hưởng + bảng `between` tốn $`O(\sqrt{n})`$ (sử dụng một Sqrt Tree chỉ số trên $`\sqrt{n}`$ giá trị tổng hợp của các khối).

---

### 1.4 Họ Thuật toán Mo (Mo's Algorithm / 莫队算法) — `https://oi-wiki.org/misc/mo-algo/`

1. **Thuật toán Mo cơ bản (Ordinary Mo's Algorithm / 普通莫队) — `https://oi-wiki.org/misc/mo-algo-intro/`**
   - **Điều kiện áp dụng:** Truy vấn đoạn ngoại tuyến $`[l_i, r_i]`$ không có thao tác sửa đổi, trong đó chuyển trạng thái từ $[l, r]$ sang $`[l \pm 1, r]`$ hoặc $`[l, r \pm 1]`$ tốn $O(1)$ (hoặc $O(f)$).
   - **Chứng minh kích thước khối:** Gọi $n$ là độ dài mảng, $m$ là số truy vấn, và kích thước khối là $B$.
     - Sắp xếp các truy vấn theo $`(\lfloor l_i / B \rfloor,\ r_i)`$.
     - Trong mỗi khối của $l$, con trỏ $r$ di chuyển đơn điệu tối đa $n$ bước qua tất cả truy vấn trong khối đó; trên $`\lceil n / B \rceil`$ khối, tổng số bước dịch chuyển của $r$ là $`\le \frac{n^2}{B}`$.
     - Giữa hai truy vấn liên tiếp trong cùng một khối, $l$ di chuyển tối đa $B$; khi chuyển sang khối kế tiếp, $l$ di chuyển tối đa $2B$. Tổng số bước dịch chuyển của $l$ là $`\le mB + n`$.
     - Tổng số bước dịch chuyển: $`O\!\left(\frac{n^2}{B} + mB\right)`$. Đạt cực tiểu tại $`B^* = \frac{n}{\sqrt{m}}`$ (chặn dưới bởi $`\ge 1`$), cho tổng $`O(n\sqrt{m})`$ bước dịch chuyển con trỏ!
     - *(Cảnh báo bẫy: dùng $`B = \sqrt{n}`$ thay vì $`B = n/\sqrt{m}`$ làm giảm hiệu năng nghiêm trọng khi $n$ và $m$ chênh lệch lớn, ví dụ $`n = 10^5, m = 10^6`$.)*
   - **Tối ưu sắp xếp chẵn-lẻ (Odd-Even Parity Sort / 奇偶性排序):** Sắp xếp truy vấn ở các khối lẻ theo $r$ tăng dần và ở các khối chẵn theo $r$ giảm dần. Khi chuyển từ khối $b$ sang $b+1$, con trỏ $r$ quét ngược lại thay vì nhảy qua toàn bộ mảng — giảm lượng di chuyển của $r$ và thời gian chạy thực tế khoảng **30–50%**.
   - **Sắp xếp theo đường cong Hilbert (Hilbert Curve Ordering):** Sắp xếp truy vấn theo thứ tự đường cong Hilbert 2D của $(l, r)$ đạt $`O(n\sqrt{m})`$ với hằng số còn nhỏ hơn nữa trên các phân bố truy vấn cụm hoặc bộ test đối kháng.
   - **Thứ tự cập nhật con trỏ bắt buộc:** Luôn **mở rộng** `[curL, curR]` *trước khi* **thu hẹp** nó:

     ```cpp
     while (curL > q.l) add(--curL);
     while (curR < q.r) add(++curR);
     while (curL < q.l) del(curL++);
     while (curR > q.r) del(curR--);
     ```

     Thu hẹp trước khi mở rộng có thể tạm thời gây ra trạng thái `curL > curR + 1`, làm hỏng mảng tần suất (ví dụ đếm âm) và dẫn tới `WRONG_ANSWER` hoặc `RUNTIME_ERROR`.

2. **Thuật toán Mo có cập nhật điểm (3D Mo's / 带修改莫队) — `https://oi-wiki.org/misc/mo-algo-with-update/`**
   - **Trạng thái:** Gắn thêm mốc thời gian $`t_i`$ (số cập nhật điểm xảy ra trước truy vấn $i$) cho mỗi truy vấn: $`(l_i, r_i, t_i)`$.
   - **Sắp xếp:** Sắp xếp theo $`(\lfloor l / B \rfloor,\ \lfloor r / B \rfloor,\ t)`$.
   - **Suy dẫn độ phức tạp:** Với $n$ phần tử, $q$ truy vấn và $c$ cập nhật:
     - Bước dịch $l$: $O(qB)$; bước dịch $r$: $`O(qB + \frac{n^2}{B})`$; bước dịch $t$: $`O\!\left(\frac{n^2 c}{B^2}\right)`$.
     - Cân bằng $`qB = \frac{n^2 c}{B^2}`$ cho $`B^* = (n^2 c / q)^{1/3}`$ (khi $`n \approx q \approx c`$, $`B^* = n^{2/3}`$), đạt tổng $`O(n^{5/3})`$ bước dịch chuyển.

3. **Thuật toán Mo quay lui (Rollback Mo's Algorithm / 回滚莫队 / 不删除莫队) — `https://oi-wiki.org/misc/mo-algo-rollback/`**
   - **Trường hợp sử dụng:** Khi `add(x)` tốn $O(1)$ (ví dụ cập nhật tần suất lớn nhất hoặc khoảng cách lớn nhất giữa hai phần tử bằng nhau) nhưng `del(x)` không thể làm trong $O(1)$ mà không dùng heap/set.
   - **Thuật toán:**
     - Các truy vấn nằm gọn trong một khối ($`r - l \le B`$): trả lời bằng vét cạn trong $O(B)$ rồi xóa sạch.
     - Gom các truy vấn còn lại theo $`\text{bel}[l]`$ và sắp xếp nghiêm ngặt theo $r$ tăng dần (tuyệt đối không đảo chiều chẵn-lẻ!).
     - Khởi tạo `curR = R_b` (biên phải khối $b$) và `curL = R_b + 1`.
     - Khi $r$ tăng đơn điệu, mở rộng `curR` vĩnh viễn bằng `add`.
     - Lưu ảnh chụp (snapshot) đáp án; tạm thời dịch `curL` sang trái tới `q.l` bằng `add`; ghi nhận đáp án; sau đó **quay lui (rollback)** `curL` về lại `R_b + 1` (hoàn tác mảng đếm và khôi phục ảnh chụp đáp án).
   - **Độ phức tạp:** $`O(n\sqrt{m})`$ với không một lần gọi `del` nào.

4. **Thuật toán Mo trên cây (Tree Mo's Algorithm / 树上莫队) — `https://oi-wiki.org/misc/mo-algo-tree/`**
   - **Hành trình ngoặc Euler (Euler Bracket Tour / 括号序):** Ghi nhận mỗi đỉnh $u$ hai lần trong DFS: lúc vào `in[u]` và lúc ra `out[u]` (mảng độ dài $2n$).
   - **Ánh xạ đường đi cho $(u, v)$ với `in[u] <= in[v]`:**
     - Nếu $`u = \text{LCA}(u, v)`$: truy vấn đoạn `[in[u], in[v]]`.
     - Ngược lại: truy vấn đoạn `[out[u], in[v]]`, và **bật/tắt riêng** $`\text{LCA}(u, v)`$ trước khi đọc đáp án (rồi bật/tắt lại như cũ).
   - **Kỹ thuật đảo chẵn-lẻ (Parity Toggle Trick):** Duy trì `vis[u]`. Các đỉnh xuất hiện hai lần trong đoạn thuộc cây con nằm ngoài đường đi nên tự triệt tiêu; các đỉnh xuất hiện đúng một lần nằm chính xác trên đường đi đơn $`u \leadsto v`$.

5. **Thuật toán Mo ngoại tuyến cấp hai (Secondary Offline Mo's Algorithm / 莫队二次离线) — `https://oi-wiki.org/misc/mo-algo-secondary-offline/`**
   - **Bài toán:** Khi mỗi bước dịch con trỏ $x$ cần tính đóng góp $f(x, [l, r])$ đối với đoạn hiện tại trong $O(k)$, Thuật toán Mo thông thường tốn $`O(n\sqrt{m} \cdot k)`$.
   - **Quy giản:** Nếu $f(x, [l, r]) = f(x, [1, r]) - f(x, [1, l-1])$ (có tính hiệu tiền tố), việc dịch $`r \to r'`$ đóng góp $`\sum_{x=r+1}^{r'} f(x, [1, x-1]) - \sum_{x=r+1}^{r'} f(x, [1, l-1])`$.
     - Tổng thứ nhất chỉ phụ thuộc vào $x$ nên tiền xử lý được trong $`O(n \cdot k)`$.
     - Tổng thứ hai gắn một tác vụ đoạn ngoại tuyến duy nhất `[r+1, r']` vào tiền tố `l-1` (tổng cộng chỉ có $O(m)$ tác vụ được gắn, bộ nhớ $O(m)$!).
     - Quét tiền tố $`1 \dots n`$ một lần duy nhất: thực hiện $O(n)$ lần cập nhật (chi phí $`O(n \cdot k)`$) và $`O(n\sqrt{m})`$ lần truy vấn $O(1)$ (qua mảng/bảng cân bằng căn).
   - **Tổng độ phức tạp:** Giảm từ $`O(n\sqrt{m} \cdot k)`$ xuống $`O(n\sqrt{m} + n \cdot k)`$ với bộ nhớ $O(n + m)$.

### 1.5 Phân khối trên cây (Tree Block Decomposition / 树分块) — `https://oi-wiki.org/ds/tree-decompose/`

- **Thuật toán Liên bang Hoàng gia (Royal Federation Algorithm / 王室联邦分块, SCOI 2005 / BZOJ 1086):** DFS kết hợp một ngăn xếp lưu các đỉnh chưa gán khối. Với mỗi con $v$ của $u$, gọi đệ quy; ngay khi ngăn xếp tăng thêm $`\ge B`$ đỉnh so với trước khi thăm $v$, lấy các đỉnh đó ra tạo thành một khối mới với **thủ phủ (省会)** là $u$. Các đỉnh còn sót trong ngăn xếp ở gốc được gộp vào khối cuối cùng.
  - **Các bất biến (Invariant) được đảm bảo:** Mọi khối đều có kích thước thuộc $[B, 3B]$, và mọi khối cùng với thủ phủ của nó tạo thành một cây con liên thông có đường kính $`\le 3B`$ (mỗi đỉnh trong khối đều có đường đi tới thủ phủ nằm hoàn toàn trong khối $`\cup \{\text{thủ phủ}\}`$).

---

## 2. Tuyển tập bài báo Đội tuyển Quốc gia Trung Quốc (国家集训队论文 / NOI & IOI China Papers)

### 2.1 王悦同 (2014), 《根号算法——不只是分块》

- **Hội nghị / Tuyển tập:** 2014年全国青少年信息学奥林匹克（NOI）国家集训队论文 (Tác giả: Wang Yuetong, Trường Ngoại ngữ Nam Kinh / Đại học Thanh Hoa).
- **Nhận định lý thuyết cốt lõi & Khung tư duy:**
  - Bác bỏ ngộ nhận rằng "thuật toán chia căn = chỉ phân khối dãy số". Hệ thống hóa **Phân loại nặng-nhẹ (Heavy-Light Trick / Ngưỡng căn / 根号分治)** như một nguyên lý cân bằng độ phức tạp phổ quát trên dãy, đồ thị, xâu và số học.
  - **Phân loại chuẩn các ngưỡng chia căn:**
    1. **Ngưỡng bước nhảy / Mô-đun ($`d \le B`$ so với $d > B$):** Tiền xử lý/duy trì đáp án cho bước nhảy hoặc mô-đun nhỏ $`\le B`$ trong $O(nB)$; mô phỏng trực tiếp bước nhảy lớn $> B$ trong $O(n/B)$ mỗi truy vấn (ví dụ: CF 1207F, CF 797E, CF 103D, CF 1921F, CF 1580C).
    2. **Ngưỡng bậc đồ thị (Đỉnh nặng $`\deg(u) > \sqrt{m}`$ so với Đỉnh nhẹ $`\deg(u) \le \sqrt{m}`$):** Tồn tại tối đa $`2m / \sqrt{m} = 2\sqrt{m}`$ đỉnh nặng. Định hướng cạnh từ đỉnh bậc nhỏ sang đỉnh bậc lớn (phá hòa theo chỉ số ID) sao cho mọi đỉnh có bán bậc ra $`\le \sqrt{2m}`$ — lập tức thu được thuật toán đếm tam giác (三元环计数) trong $`O(m\sqrt{m})`$ và truy vấn láng giềng động (CF 398D).
    3. **Ngưỡng tổng kích thước / Tần suất ($`\sum |S_i| = N`$):** Có tối đa $`\sqrt{N}`$ tập hợp/xâu/giá trị phân biệt có kích thước hoặc tần suất $`> \sqrt{N}`$. Ghép các đối tượng nặng với mọi đối tượng khác trong $`O(N\sqrt{N})`$; xử lý các đối tượng nhẹ bằng vét cạn theo cặp hoặc theo thùng (bucket) (ví dụ: CF 1446D2, tập độ dài xâu).
    4. **Ngưỡng trục thời gian (Chia khối theo thời gian / Tái cấu trúc định kỳ):** Lưu đệm $`\le B`$ cập nhật và xây dựng lại trạng thái toàn cục định kỳ.

### 2.2 徐明宽 (2017), 《非常规大小分块算法初探》

- **Hội nghị / Tuyển tập:** 2017年IOI中国国家候选队论文集 (CTSC 2017) (Tác giả: Xu Mingkuan).
- **Nhận định lý thuyết cốt lõi:**
  - **Kích thước khối phi chuẩn ($`B \ne \sqrt{n}`$):** Chứng minh rằng cố định $`B = \sqrt{n}`$ thường kém tối ưu một cách nghiêm ngặt khi chi phí tiền xử lý, cập nhật, truy vấn hoặc các phép toán song song cấp từ máy (bit-parallel) có độ bất đối xứng.
  - **Cân bằng tổng quát:** Với hàm chi phí $`A \cdot B^\alpha + C \cdot (n / B)^\beta`$, kích thước khối tối ưu là $`B^* = \Theta\!\left((C n^\beta / A)^{1/(\alpha + \beta)}\right)`$ (ví dụ: $`B = n^{2/3}`$ trong Thuật toán Mo 3D; $`B = \sqrt{n \log n}`$ khi khối nguyên tốn tìm kiếm nhị phân $`\log n`$; $`B = \frac{1}{2}\log_2 n`$ trong phương pháp Four Russians / vi khối $`\pm 1`$ RMQ).
  - **Phân khối đa tầng & Tối ưu hằng số:** Trình bày kích thước khối dạng lũy thừa của 2 thân thiện với bộ nhớ đệm (cache) và bảng tra cứu vi khối giúp nối liền truy vấn $O(1)$ lý thuyết với tốc độ thực chiến trong kỳ thi.

### 2.3 苏煜 (2008/2009), 《对块状链表的一点研究》

- **Hội nghị / Tuyển tập:** 2008年信息学国家集训队论文 (lưu hành năm 2009) (Tác giả: Su Yu, Trường Trung học Thực nghiệm Đại học Sơn Tây).
- **Nhận định lý thuyết cốt lõi:**
  - Hình thức hóa có hệ thống **Danh sách liên kết khối (块状链表)** như một phương án thay thế thực dụng, hằng số nhỏ cho cây tìm kiếm nhị phân cân bằng (Splay/Treap) trong bài toán chỉnh sửa dãy động (NOI 2003 *Editor*).
  - Chứng minh rằng việc duy trì kích thước khối trong $[B/2, 2B]$ thông qua tách ngay ($> 2B$) và gộp hai khối kề nhau ($`\text{sz}_u + \text{sz}_v \le B`$) đảm bảo có tối đa $2n/B$ khối và thời gian trường hợp xấu nhất $`O(\sqrt{n})`$ cho định vị, chèn, xóa và trích xuất xâu con.

### 2.4 罗剑桥 (2013), 《浅谈分块思想在一类数据处理问题中的应用》 & 王子昱 (2013), 《分块方法的应用》

- **Hội nghị / Tuyển tập:** 2013年NOI国家集训队论文 (Tác giả: Luo Jianqiao; Wang Ziyu).
- **Nhận định lý thuyết cốt lõi:**
  - **Định lý Yếu vị đoạn trực tuyến (Online Range Mode Theorem — `[Violet] 蒲公英`, Luogu P4168):**
    - *Bổ đề:* Với mọi truy vấn $[l, r]$ phủ các khối nguyên $`[b_l, b_r]`$, yếu vị (mode) của $[l, r]$ BẮT BUỘC phải thuộc tập $`\{\text{mode}(b_l, b_r)\} \cup \{a_i : i \text{ thuộc các khối lẻ của } [l, r]\}`$.
    - *Chứng minh:* Mọi giá trị $v$ không xuất hiện trong hai khối lẻ đều có đúng cùng tần suất trên $[l, r]$ như trên dải khối nguyên $`[b_l, b_r]`$, nên không thể thắng nghiêm ngặt $`\text{mode}(b_l, b_r)`$ (cũng không thể hòa với giá trị nhỏ hơn).
    - *Độ phức tạp:* Tiền xử lý yếu vị của mọi cặp khối nguyên $f[i][j]$ và tần suất tiền tố theo khối (hoặc danh sách vị trí đã sắp xếp cho từng giá trị) giúp trả lời truy vấn yếu vị đoạn trực tuyến trong $`O(\sqrt{n})`$ thời gian và $O(n)$ bộ nhớ (dùng quét con trỏ tăng dần trên danh sách vị trí bắt đầu từ `mode_cnt`, đạt $`O(n\sqrt{n})`$ thời gian và $O(n)$ bộ nhớ!).
  - **Phân khối trên miền giá trị (值域分块):** Cân bằng cập nhật $O(1)$ với truy vấn $`O(\sqrt{V})`$.

### 2.5 许昊然 (2013), 《浅谈数据结构题的几个非经典解法》

- **Hội nghị / Tuyển tập:** 2013年NOI国家集训队论文 (Tác giả: Xu Haoran / Claris).
- **Nhận định lý thuyết cốt lõi:**
  - Đối chiếu **tái cấu trúc định kỳ theo thời gian (定期重构)** với **phân nhóm nhị phân (二进制分组)**, **tìm kiếm nhị phân song song (整体二分)** và **chia để trị CDQ (CDQ分治)** — làm rõ khi nào chia căn theo thời gian $`O(n\sqrt{n})`$ đơn giản hơn hẳn hoặc là bắt buộc (ví dụ truy vấn buộc trực tuyến nơi CDQ/ngoại tuyến thất bại, hoặc truy vấn không tách gộp được nơi phân nhóm nhị phân không thể hợp nhất đáp án).

### 2.6 莫涛 (2010), 国家集训队作业《小Z的袜子》 & lxl (2018), 二次离线莫队

- **Nguồn gốc Thuật toán Mo (莫涛, 2010年NOI国家集训队, BZOJ 2038 / Luogu P1494):** Giới thiệu kỹ thuật sắp xếp truy vấn ngoại tuyến theo khối kết hợp hai con trỏ và thiết lập sự tương đương hình học với **Cây khung nhỏ nhất khoảng cách Manhattan (Manhattan Minimum Spanning Tree / 曼哈顿距离最小生成树)**: coi mỗi truy vấn là một điểm $`(l_i, r_i) \in [1, n]^2`$, tổng lượng dịch chuyển con trỏ chính là độ dài hành trình Manhattan, qua đó chứng minh cận $`\Theta(n\sqrt{m})`$.
- **Thuật toán Mo ngoại tuyến cấp hai (lxl, 2018, Ynoi / 第十四分块, Luogu P4887):** Tách rời việc tính đóng góp $O(k)$ khỏi $`O(n\sqrt{m})`$ bước dịch con trỏ để đạt thời gian $`O(n\sqrt{m} + n \cdot k)`$ và bộ nhớ $O(n + m)$.

---

## 3. Siêu dữ liệu & Xác minh bài toán Codeforces chính thức

Tất cả các bài toán ứng viên bên dưới đều đã được đối chiếu chéo với `data/cf_profile.json` (`solved_problem_ids` — 61 bài đã giải).
- **Loại trừ rõ ràng (Đã giải):** `455D` (*Sereja and Fun*, bài chia căn kinh điển dùng deque cho từng khối).
- **Xác minh không trùng lặp:** Không có bài nào trong 16 bài bên dưới xuất hiện trong `solved_problem_ids`.

| Cấp độ | Mã bài & URL | Tên bài | Rating xác minh | Nhãn chuẩn CF | Biến thể / Kỹ thuật Chia căn cụ thể |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **Nền tảng** | [1198B](https://codeforces.com/problemset/problem/1198/B) *(Div. 2: 1199D)* | Welfare State | 1600 | `binary search`, `data structures`, `implementation` | Khởi động nhãn lười max theo khối (so sánh với nền hậu tố max) |
| **Trọng tâm mục tiêu (1800–2000)** | [220B](https://codeforces.com/problemset/problem/220/B) | Little Elephant and Array | 1800 | `constructive algorithms`, `data structures` | Nhập môn Thuật toán Mo (đếm tần suất kèm lọc $`a_i \le n`$) |
| **Trọng tâm mục tiêu (1800–2000)** | [1921F](https://codeforces.com/problemset/problem/1921/F) | Sum of Progression | 1900 | `brute force`, `data structures`, `dp`, `implementation`, `math` | Phân loại nặng-nhẹ theo bước nhảy ($`d \le B`$ tổng tiền tố có trọng số vs $d > B$ vét cạn) |
| **Trọng tâm mục tiêu (1800–2000)** | [797E](https://codeforces.com/problemset/problem/797/E) | Array Queries | 2000 | `brute force`, `data structures`, `dp` | Phân loại nặng-nhẹ theo ngưỡng bước nhảy ($`k \le B`$ QHĐ ngược vs $k > B$ mô phỏng nhảy trực tiếp) |
| **Trọng tâm / Cầu nối cao** | [103D](https://codeforces.com/problemset/problem/103/D) | Time to Raid Cowavans | 2100 | `brute force`, `data structures`, `sortings` | Chia căn bước nhảy ngoại tuyến bộ nhớ $O(n)$ (gom truy vấn $b$ nhỏ để tránh MLE $`O(n\sqrt{n})`$!) |
| **Trọng tâm / Cầu nối cao** | [1207F](https://codeforces.com/problemset/problem/1207/F) | Remainder Problem | 2100 | `brute force`, `data structures`, `implementation` | Phân loại nặng-nhẹ theo mô-đun động ($`x \le B`$ bảng 2 chiều vs $x > B$ duyệt nhảy trực tiếp) |
| **Trọng tâm / Cầu nối cao** | [1790F](https://codeforces.com/problemset/problem/1790/F) | Timofey and Black-White Tree | 2100 | `brute force`, `dfs and similar`, `divide and conquer`, `graphs`, `greedy`, `shortest paths`, `trees` | Chia khối theo thời gian / cập nhật khoảng cách BFS cắt tỉa trên cây |
| **Nâng cao** | [86D](https://codeforces.com/problemset/problem/86/D) | Powerful array | 2200 | `data structures`, `implementation`, `math`, `two pointers` | Thuật toán Mo kinh điển ($`\sum c_x^2 \cdot x`$, tràn số `long long` & sắp xếp chẵn-lẻ) |
| **Nâng cao** | [617E](https://codeforces.com/problemset/problem/617/E) | XOR and Favorite Number | 2200 | `data structures` | Thuật toán Mo trên mảng XOR tiền tố (bẫy chỉ số $[l-1, r]$!) |
| **Nâng cao** | [1580C](https://codeforces.com/problemset/problem/1580/C) | Train Maintenance | 2200 | `brute force`, `data structures`, `implementation` | Chia căn theo chu kỳ ($`x+y \le B`$ thùng mô-đun vs $x+y > B$ mảng hiệu) |
| **Nâng cao** | [342E](https://codeforces.com/problemset/problem/342/E) | Xenia and Tree | 2400 | `data structures`, `dfs and similar`, `divide and conquer`, `trees` | Chia khối theo thời gian (gom lô $`\sqrt{q}`$ cập nhật đỏ + BFS đa nguồn + LCA) |
| **Nâng cao** | [375D](https://codeforces.com/problemset/problem/375/D) | Tree and Queries | 2400 | `data structures`, `dfs and similar`, `trees` | Thuật toán Mo trên Euler-tour cây con + duy trì tần suất của tần suất trong $O(1)$ |
| **Nâng cao** | [551E](https://codeforces.com/problemset/problem/551/E) | GukiZ and GukiZiana | 2500 | `binary search`, `data structures`, `implementation` | Mảng phân khối có sắp xếp + nhãn lười cộng + tìm kiếm nhị phân vị trí $y$ trái nhất/phải nhất |
| **Nâng cao** | [940F](https://codeforces.com/problemset/problem/940/F) | Machine Learning | 2600 | `brute force`, `data structures` | Thuật toán Mo 3D có cập nhật điểm ($`B = n^{2/3}`$, $`O(n^{5/3})`$) + cận MEX $`\le \sqrt{2n}`$ |
| **Nâng cao** | [13E](https://codeforces.com/problemset/problem/13/E) | Holes | 2700 | `data structures`, `dsu` | Con trỏ nhảy thoát khối (`next_out[i]`, `steps[i]`, `last[i]`) với xây dựng lại 1 khối trong $`O(\sqrt{n})`$ |
| **Nâng cao (Cấp độ Olympic)** | [1446D2](https://codeforces.com/problemset/problem/1446/D2) | Frequency Problem (Hard Version) | 3000 | `data structures`, `greedy`, `two pointers` | Phân loại nặng-nhẹ theo tần suất ($`\text{freq} > \sqrt{n}`$ vs $`\le \sqrt{n}`$ cửa sổ trượt) |

---

## 4. Đối chiếu quốc tế

### 4.1 CP-Algorithms (`https://cp-algorithms.com/`)

- **`https://cp-algorithms.com/data_structures/sqrt_decomposition.html`** — Đối chiếu cơ chế tổng đoạn trên mảng phân khối, vòng lặp biên khối không dùng phép chia (tránh `%` và `/` đắt đỏ trong vòng lặp nóng bằng cách tính `c_l = l / B`, `c_r = r / B` một lần duy nhất), và Thuật toán Mo kèm sắp xếp chẵn-lẻ.
- **`https://cp-algorithms.com/data_structures/sqrt_tree.html`** — Đối chiếu xây dựng Sqrt Tree trong $`O(n \log \log n)`$, truy vấn tĩnh $O(1)$ qua tra tầng bằng độ rộng bit trên lũy thừa của 2, và cập nhật điểm $`O(\sqrt{n})`$ bằng Sqrt Tree chỉ số.

### 4.2 USACO Guide (`https://usaco.guide/`)

- **`https://usaco.guide/plat/sqrt`** — Đối chiếu ba trụ cột chính cấp Platinum của chia căn: (1) Phân khối trên mảng, (2) Chia căn trên truy vấn / Gom lô thao tác (lấy CF 342E làm ví dụ chuẩn), và (3) Thuật toán Mo (bao gồm sắp xếp chẵn-lẻ và sắp xếp theo đường cong Hilbert).

---

## 5. Các bẫy cài đặt trọng yếu & Hàng rào bảo vệ (Chuyên biệt cho `WRONG_ANSWER` / `RUNTIME_ERROR` / `TIME_LIMIT_EXCEEDED`)

1. **Trường hợp biên cùng khối (`bel[l] == bel[r]`):** Trong mảng phân khối, luôn rẽ nhánh `if (bl == br)` và chạy một vòng lặp duy nhất `for (int i = l; i <= r; ++i)` — nếu không, vòng lặp khối lẻ trái và khối lẻ phải sẽ đếm lặp hoặc cập nhật lặp các chỉ số trong `[l, r]`.
2. **Thứ tự con trỏ Thuật toán Mo (`mở rộng` trước `thu hẹp`):** Luôn thực thi `curL > q.l` và `curR < q.r` *trước* `curL < q.l` và `curR > q.r` để đảm bảo bất biến `curL <= curR + 1` tại mọi thời điểm.
3. **Lệch chỉ số 1 đơn vị ở XOR tiền tố (CF 617E):** Đoạn con $[l, r]$ có XOR là $`P_r \oplus P_{l-1}`$, nên truy vấn Mo chạy trên $[l-1, r]$ — khởi tạo `curL = 0, curR = -1` (hoặc `1, 0`) và chú ý biên mảng tại chỉ số `0`.
4. **Bẫy giới hạn bộ nhớ (Bảng QHĐ 2 chiều $`O(n\sqrt{n})`$, ví dụ CF 103D):** Lưu bảng `int64_t` kích thước $`n \times \sqrt{n}`$ với $`n = 3 \times 10^5`$ ngốn $`\sim 1.3\text{ GB}`$ (MLE!). Hãy xử lý các truy vấn bước nhỏ **ngoại tuyến gom theo bước nhảy** $b$ để giảm bộ nhớ xuống $O(n)$.
5. **Hiệu chỉnh kích thước khối & Chi phí phép chia nguyên:**
   - Tránh gọi `i / B` bên trong vòng lặp nóng; tiền xử lý `bel[i]`, `L[b]`, `R[b]` hoặc dùng hằng số thời gian biên dịch `constexpr int B = ...` (đặc biệt là lũy thừa của 2 như `B = 256` hoặc `512` khi phù hợp).
   - Với Thuật toán Mo, dùng $`B = \max(1, \lfloor n / \sqrt{m} \rfloor)`$ thay vì $`\sqrt{n}`$; với Thuật toán Mo 3D, dùng $`B = \max(1, \lfloor n^{2/3} \rfloor)`$.
6. **Tràn số 64-bit (`WRONG_ANSWER`):** Tổng bình phương tần suất (`cnt[x] * cnt[x] * x` trong CF 86D) và tổng cấp số cộng có trọng số (`k * a[i]` trong CF 1921F) đều tràn kiểu `int` 32-bit; hãy dùng `int64_t` (`long long`) cho mọi biến tích lũy.
