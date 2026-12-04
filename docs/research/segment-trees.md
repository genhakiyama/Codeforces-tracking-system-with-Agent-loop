# Ghi chú Nghiên cứu Nguồn Gốc: Cây phân đoạn (Segment Tree / 线段树)

- **Ngày tổng hợp (UTC):** 2026-12-02
- **Chủ đề mục tiêu:** Cây phân đoạn (`segment trees`)
- **Hiệu chỉnh theo tài khoản:** `Raiden_Shougun` (Rating 1764, Expert; Khoảng luyện tập khuyến nghị 1800–2000; Ngôn ngữ ưu tiên `C++23`; số bài `segment trees` đã giải = 0; phán quyết không đạt `AC` chiếm ưu thế: `WRONG_ANSWER` 52/126)
- **Thứ tự ưu tiên nguồn (`SPEC.md` §2.3):**
  1. OI Wiki (`https://oi-wiki.org/`)
  2. Tuyển tập bài báo Đội tuyển Quốc gia Trung Quốc (国家集训队论文 / NOI & IOI China National Team Papers)
  3. Codeforces API & Lời giải chính thức (`https://codeforces.com/apiHelp`)
  4. Đối chiếu nguồn quốc tế (CP-Algorithms, USACO Guide)

---

## 1. Nguồn gốc từ OI Wiki (`https://oi-wiki.org/`)

### 1.1 Cơ sở về Cây phân đoạn (Segment Tree) — `https://oi-wiki.org/ds/seg/`

- **Định nghĩa & Cấu trúc cây:**
  - Cây phân đoạn (Segment Tree) chia đệ quy một đoạn chỉ số $[1, n]$ thành các đoạn nhị phân (dyadic intervals) $[l, m]$ và $[m+1, r]$ với $`m = \lfloor (l+r)/2 \rfloor`$, cho đến khi đạt các nút lá đơn vị $[i, i]$.
  - Mọi đoạn truy vấn hoặc cập nhật $[L, R]$ đều phân rã thành tối đa $`O(\log n)`$ đoạn chuẩn tắc cực đại (tối đa 2 nút ở mỗi mức độ sâu, tổng cộng thăm $`\le 4\lceil \log_2 n \rceil`$ nút).
- **Cận trên không gian đánh số kiểu Heap (Chứng minh $4n$):**
  - Khi sử dụng cách đánh số đống nhị phân 1-indexed (`lc = 2p`, `rc = 2p + 1`), chiều cao của cây là $`\lceil \log_2 n \rceil + 1`$.
  - Làm tròn số lượng nút lá lên lũy thừa của 2 kế tiếp cho ta $`2^{\lceil \log_2 n \rceil}`$ nút lá và chỉ số nút lớn nhất là:

    ```math
    2^{\lceil \log_2 n \rceil + 1} - 1 < 2^{\log_2 n + 2} - 1 = 4n - 1 < 4n
    ```

  - Do đó, cấp phát `4 * n` nút là chặt chẽ và hoàn toàn đủ cho mọi $`n \ge 1`$.
- **Mô hình hóa Đại số (Vị nhóm / Monoid + Tác động Tự đồng cấu):**
  - **Giá trị nút $`(S, \oplus, e)`$:** Phép gộp có tính kết hợp `pushup(a, b) = a ⊕ b` cùng phần tử đơn vị $`e \in S`$ (**không** yêu cầu tính giao hoán, cho phép xử lý khớp dãy ngoặc, nhân ma trận và quy hoạch động tiền tố/hậu tố).
  - **Nhãn lười (lazy tag) $`(F, \circ, \mathrm{id})`$:** Các tự đồng cấu (endomorphism) tác động lên $S$ thỏa mãn:
    1. Đồng cấu (Homomorphism): $`f(a \oplus b) = f(a) \oplus f(b)`$.
    2. Đóng dưới phép hợp thành: $`(g \circ f)(x) = g(f(x)) \in F`$.
    3. Nhãn đơn vị: $`\mathrm{id}(x) = x`$.
  - **Độ phức tạp Thời gian/Không gian:** Khởi tạo (build) $O(n)$, cập nhật điểm/cập nhật đoạn $`O(\log n)`$, truy vấn đoạn $`O(\log n)`$, bộ nhớ $O(n)$ (tối đa $4n$).
- **Cập nhật lười (Lazy Propagation) hàm tuyến tính Affine (`mul` + `add`, ví dụ Luogu P3373):**
  - Biểu diễn chuẩn tắc $f(x) = a x + b$ (**nhân trước, cộng sau / 先乘后加**) với phần tử đơn vị $(1, 0)$.
  - Hợp thành nhãn cha $`(a_p, b_p)`$ lên nhãn con $`(a_c, b_c)`$:

    ```math
    a_p(a_c x + b_c) + b_p = (a_p a_c)x + (a_p b_c + b_p)
    ```

  - Thứ tự `pushdown`: cập nhật tổng nút con `sum[c] = sum[c] * a_p + len[c] * b_p`, cập nhật `mul[c] *= a_p`, cập nhật `add[c] = add[c] * a_p + b_p`, sau đó đặt lại nhãn cha về `(1, 0)`.
- **Cây phân đoạn động (Dynamic Segment Tree / 动态开点线段树):**
  - Lưu chỉ số nút con tường minh `ls[p], rs[p]` được cấp phát theo nhu cầu từ một vùng nhớ nút (node pool) cho miền giá trị tọa độ lớn $[1, V]$ ($`V \le 10^9`$).
  - Tạo ra $`O(\log V)`$ nút cho mỗi lần cập nhật; tổng bộ nhớ $`O(M \log V)`$ cho $M$ lần cập nhật. Khi kết hợp với nhãn lười, `pushdown` phải cấp phát các nút con còn thiếu trước khi đẩy nhãn xuống.
- **Cây phân đoạn vòng lặp / ZKW Segment Tree (非递归线段树):**
  - Được trình bày trong `ds/seg/` (khởi nguồn từ Zhang Kunwei): đệm số nút lá lên $`M = 2^{\lceil \log_2(n+2) \rceil}`$ trong mảng kích thước $2M$; duyệt khoảng mở bằng thao tác bit (`s = l + M - 1`, `t = r + M + 1`, lặp khi `s ^ t ^ 1`) giúp triệt tiêu chi phí gọi hàm đệ quy.
- **Tối ưu dựng đồ thị bằng Cây phân đoạn (线段树优化建图):**
  - Là một ứng dụng trong `ds/seg/`: dựng hai cây trên tập đỉnh $`1 \dots n`$ — một **cây hướng ra (out-tree)** (các cạnh có hướng từ cha $`\to`$ con với trọng số $0$) và một **cây hướng vào (in-tree)** (các cạnh có hướng từ con $`\to`$ cha với trọng số $0$), dùng chung các nút lá.
  - Một cạnh có hướng từ điểm tới đoạn hoặc từ đoạn tới điểm giảm từ $O(n)$ cạnh xuống còn $`O(\log n)`$ cạnh, rút gọn tổng kích thước đồ thị từ $`O(n^2)`$ xuống $`O(n + m \log n)`$ cho Dijkstra / 0-1 BFS / tìm thành phần liên thông mạnh (SCC).

### 1.2 Segment Tree Beats & Cực trị Lịch sử — `https://oi-wiki.org/ds/seg-beats/`

- **Thao tác Chmin/Chmax trên đoạn (`a[i] = min(a[i], v)`) + Truy vấn tổng đoạn:**
  - Mỗi nút lưu bộ bốn `(mx, se, cnt, sum)`: giá trị lớn nhất `mx`, giá trị lớn thứ nhì **nghiêm ngặt** `se` ($`-\infty`$ nếu mọi phần tử đều bằng nhau), số lần xuất hiện của `mx` (`cnt`) và tổng đoạn `sum`.
  - Quy tắc cắt tỉa đệ quy 3 nhánh:
    1. `v >= mx`: không có phần tử nào thay đổi; thoát ngay.
    2. `se < v < mx`: chỉ các phần tử bằng `mx` thay đổi; cập nhật `sum += cnt * (v - mx)`, `mx = v`, gắn nhãn lười rồi thoát.
    3. `v <= se`: đệ quy xuống cả hai nút con rồi `pushup`.
- **Phân tích Thế năng (势能分析):**
  - Chỉ có `chmin`/`chmax` + tổng đoạn: độ phức tạp khấu hao $`O((n + m) \log n)`$ (mỗi lần đệ quy sâu đều gộp chặt các lớp giá trị phân biệt / phá hủy các lớp nhãn).
  - Kết hợp với cộng đoạn (`add` + `chmin`/`chmax`): độ phức tạp khấu hao $`O((n + m) \log^2 n)`$ bằng hàm thế năng có trọng số độ sâu $`\Phi = \sum_{u \text{ tagged}} \text{depth}(u)`$.
- **Cực trị lịch sử & Vòng đời nhãn (历史最值与标记的生存周期):**
  - Theo dõi đồng thời nhãn cộng tích lũy hiện tại (`add`) và tổng tiền tố lớn nhất mà nhãn từng đạt được kể từ lần `pushdown` gần nhất (`his_add`).
  - Gộp nhãn cha `(add_p, his_add_p)` vào nhãn con `(add_c, his_add_c)`:

    ```math
    \text{his\_add}_c \leftarrow \max(\text{his\_add}_c,\ \text{add}_c + \text{his\_add}_p), \qquad \text{add}_c \leftarrow \text{add}_c + \text{add}_p
    ```

  - Khi kết hợp với `chmin` (Luogu P6242), phân hoạch các phần tử thành **phần tử cực đại** và **phần tử không cực đại**, duy trì hai kênh nhãn độc lập `(add1, his_add1)` và `(add2, his_add2)`.

### 1.3 Cây phân đoạn bền vững (Persistent Segment Tree / Cây Chủ Tịch / 主席树) — `https://oi-wiki.org/ds/persistent-seg/`

- **Sao chép đường đi (Path Copying / 路径复制):**
  - Ở mỗi lần cập nhật điểm, chỉ nhân bản $`O(\log n)`$ nút nằm trên đường đi từ gốc tới nút lá, đồng thời dùng chung các cây con trái/phải không đổi với phiên bản trước đó.
  - Thời gian $`O(\log n)`$ cho mỗi thao tác cập nhật/truy vấn; tổng bộ nhớ $`O((n + m) \log n)`$.
- **Ứng dụng kinh điển:** Tìm phần tử nhỏ thứ $k$ tĩnh trên đoạn (Luogu P3834) thông qua các cây phân đoạn giá trị tiền tố, trong đó tần suất của miền giá trị $[L, R]$ trong đoạn con $[l, r]$ bằng `cnt[root[r]] - cnt[root[l-1]]`, cho phép đi xuống đồng thời trên hai cây trong $`O(\log V)`$.
- **Cập nhật đoạn trên cây bền vững:** Tránh thao tác `pushdown` làm hỏng cấu trúc chia sẻ bằng kỹ thuật **nhãn vĩnh viễn (标记永久化)** khi các phép toán có tính giao hoán (ví dụ: cộng đoạn + tổng đoạn).

### 1.4 Gộp & Tách Cây phân đoạn (Segment Tree Merging & Splitting) — `https://oi-wiki.org/ds/seg-merge-split/`

- **Gộp cây (`merge(u, v)`):**
  - Đệ quy gộp hai cây phân đoạn động theo miền giá trị; nếu một trong hai nút rỗng (`0`), trả về nút còn lại trong $O(1)$.
  - **Chứng minh độ phức tạp khấu hao:** Mọi lời gọi đệ quy khi cả `u` và `v` đều khác rỗng sẽ phá hủy một nút (hấp thụ `v` vào `u`). Vì $N$ lần chèn điểm tạo ra tối đa $`O(N \log V)`$ nút, tổng chi phí gộp trên toàn bộ các phép gộp là $`O(N \log V)`$.
- **Tách cây (`split(u, k)`):**
  - Tách $k$ phần tử nhỏ nhất (hoặc một khoảng giá trị $[L, R]$) sang một cây phân đoạn động mới trong thời gian $`O(\log V)`$ và cấp phát thêm $`O(\log V)`$ nút mới.

### 1.5 Cây phân đoạn Li Chao (Li Chao Segment Tree / 李超线段树) — `https://oi-wiki.org/ds/li-chao-tree/`

- **Bài toán:** Chèn các đường thẳng $y = kx + b$ hoặc đoạn thẳng xác định trên $[L, R]$, và truy vấn $`\max_i y_i(x_0)`$ (hoặc $`\min`$) tại một tọa độ nguyên $`x_0`$.
- **Cơ chế:** Mỗi nút quản lý $[l, r]$ lưu đường thẳng/đoạn thẳng "ưu thế" tại trung điểm $`m = \lfloor (l+r)/2 \rfloor`$ theo dạng nhãn vĩnh viễn (không `pushdown`). Khi chèn đường thẳng mới, so sánh tại $m$, giữ lại đường tốt hơn và đẩy đường thua xuống nửa duy nhất mà hai đường có thể cắt nhau.
- **Độ phức tạp:** Chèn đường thẳng toàn miền $`O(\log V)`$, chèn đoạn thẳng $`O(\log^2 V)`$ ($`O(\log V)`$ đoạn $`\times`$ $`O(\log V)`$ lần đi xuống), truy vấn điểm $`O(\log V)`$ (lấy cực trị dọc đường đi từ gốc tới lá).

### 1.6 Cây phân đoạn lồng nhau (Nested Segment Trees / 树套树) — `https://oi-wiki.org/ds/treetree/seg-seg/`

- Tham khảo thêm các trang liên quan trên OI Wiki: `https://oi-wiki.org/ds/treetree/seg-balanced/`, `https://oi-wiki.org/ds/treetree/fenwick-seg/`.
- **Cây 2D / Cây lồng cây:** Cây phân đoạn ngoài quản lý chiều thứ nhất, mỗi nút sở hữu một cây phân đoạn động (hoặc cây tìm kiếm nhị phân cân bằng) bên trong quản lý chiều thứ hai; hỗ trợ cập nhật điểm 2D / truy vấn hình chữ nhật hoặc tìm phần tử nhỏ thứ $k$ động trên đoạn trong thời gian $`O(\log^2 n)`$ và bộ nhớ $`O(n \log^2 n)`$ (dùng cây Fenwick bên ngoài kết hợp cây phân đoạn động bên trong giúp giảm đáng kể hằng số và bộ nhớ).

### 1.7 Chia để trị trên Cây phân đoạn / Truy vấn ngoại tuyến (线段树分治) — `https://oi-wiki.org/misc/seg-offline/`

- **Cơ chế:** Biểu diễn khoảng thời gian tồn tại $`[t_l, t_r]`$ của mỗi đối tượng bằng cách gắn nó vào $`O(\log Q)`$ nút chuẩn tắc của một cây phân đoạn dựng trên trục thời gian $[1, Q]$.
- **Duyệt DFS:** Duyệt cây thời gian cùng một cấu trúc dữ liệu hỗ trợ hoàn tác (rollback, ví dụ DSU có hoàn tác, cơ sở tuyến tính): áp dụng tất cả đối tượng gắn tại nút $u$ khi đi vào, trả lời truy vấn tại các nút lá và hoàn tác các thay đổi khi rời nút.
- **Độ phức tạp:** $`O(Q \log Q \cdot T_{\text{op}})`$ mà không đòi hỏi cấu trúc dữ liệu nền phải hỗ trợ thao tác xóa.

---

## 2. Tuyển tập Bài báo Đội tuyển Quốc gia Trung Quốc & Chuyên khảo Nền tảng (国家集训队论文)

1. **Lin Tao (林涛), 2004 — 《线段树的应用》 (*Applications of Segment Trees*, 2004年国家集训队论文)**
   - Hệ thống hóa sớm của Đội tuyển Quốc gia Trung Quốc về mô hình hóa cây phân đoạn cho thống kê đoạn, rời rạc hóa tọa độ và quy về đường quét (sweep-line).
2. **Xue Mao (薛矛), 2004 — 《解决动态统计问题的两把利刃——剖析线段树与矩形切割》 (*Two Sharp Blades for Dynamic Statistics: Dissecting Segment Trees and Rectangle Cutting*, 2004年国家集训队论文)**
   - So sánh chuyên sâu giữa cây phân đoạn và kỹ thuật cắt hình chữ nhật cho bài toán phủ đoạn động, duy trì màu sắc, và tính diện tích/chu vi hợp các hình chữ nhật 2D bằng cây phân đoạn đường quét.
3. **Zhang Kunwei (张昆玮 / zkw), 2010 — 《统计的力量——线段树全接触》 (*The Power of Statistics: Complete Contact with Segment Trees*, chuyên khảo bài giảng Tsinghua / NOI Winter Camp)**
   - Hình thức hóa **ZKW Segment Tree** (cây nhị phân hoàn chỉnh dạng vòng lặp từ dưới lên, bộ nhớ $2M$, duyệt khoảng mở bằng thao tác bit), **nhãn vĩnh viễn (标记永久化)** và **giá trị sai phân (差分)** cho cập nhật đoạn giao hoán không cần `pushdown`.
4. **Ji Ruyi (吉如一), 2016 — 《区间最值操作与历史最值问题》 (*Interval Most-Value Operations and Historical Most-Value Problems*, IOI 2016 中国国家候选队论文集 / 2016年国家集训队论文)**
   - Giới thiệu **Segment Tree Beats (吉司机线段树 / 势能线段树)**:
     - Chứng minh độ phức tạp khấu hao $`O((n + m) \log n)`$ cho cập nhật đoạn `chmin`/`chmax` + truy vấn tổng đoạn bằng hàm thế năng theo lớp nhãn / số giá trị phân biệt.
     - Chứng minh độ phức tạp khấu hao $`O((n + m) \log^2 n)`$ cho `chmin`/`chmax` kết hợp cộng đoạn bằng hàm thế năng có trọng số độ sâu $`\Phi = \sum_{u \text{ tagged}} \text{depth}(u)`$.
     - Xây dựng khái niệm **vòng đời nhãn (标记的生存周期)** và nhãn cộng hai kênh (`max` so với `non-max`) để duy trì cực đại lịch sử (`his_max`) và tổng lịch sử song song với `chmin` + `add`.
     - Các bài toán chuẩn (benchmark): HDU 5306 (*Gorgeous Sequence*), Luogu P4314 / BZOJ 4696 (*CPU 监控*), Luogu P6242 (*【模板】线段树 3*).
5. **Ren Xuandi (任轩笛), 2018 — 《解决树上连通块问题的一些技巧和工具》 (*Techniques and Tools for Tree Connected Component Problems*, IOI 2018 中国国家候选队论文集)**
   - Hệ thống hóa **Quy hoạch động tổng thể qua Gộp Cây phân đoạn (线段树合并维护整体 DP)** và quy hoạch động động trên phân rã chuỗi, chứng minh cách gộp cây phân đoạn động đạt độ phức tạp khấu hao $`O(n \log n)`$ cho các bước chuyển trạng thái quy hoạch động trên cây.
6. **Ghi chú lịch sử về Cây phân đoạn Li Chao (李超线段树):**
   - Được phát minh và phổ biến bởi **Li Chao (李超)** (Huy chương Vàng IOI 2012 của Trung Quốc); bài toán kinh điển gắn liền là `[HEOI2013] Segment` (Luogu P4097). Lưu ý: Li Chao không xuất bản bài báo Đội tuyển Quốc gia chính thức năm 2013 về cấu trúc này; tài liệu tham chiếu chuẩn là OI Wiki (`https://oi-wiki.org/ds/li-chao-tree/`).

---

## 3. Danh mục Bài tập Codeforces Chính thức & Siêu dữ liệu

Tất cả các bài tập ứng viên dưới đây đều đã được đối chiếu với siêu dữ liệu kho bài Codeforces và **kiểm tra nghiêm ngặt không trùng lặp với `solved_problem_ids` trong `data/cf_profile.json`** của `Raiden_Shougun`.

### 3.1 Các bài tập luyện tập chưa giải (Không trùng lặp với `solved_problem_ids`)

| Phân tầng | Mã bài | Tên bài | URL | Rating | Ràng buộc | Biến thể / Kỹ thuật |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **Nền tảng** | `1234D` | Distinct Characters Queries | `https://codeforces.com/problemset/problem/1234/D` | 1600 | $`\lvert s \rvert, q \le 10^5`$ | Cập nhật điểm, gộp vị nhóm (monoid) mặt nạ 26-bit |
| **Nền tảng** | `339D` | Xenia and Bit Operations | `https://codeforces.com/problemset/problem/339/D` | 1700 | $`n \le 17`$ ($`2^n`$ lá), $`m \le 10^5`$ | Cập nhật điểm với phép gộp OR/XOR xen kẽ theo tầng |
| **Trọng tâm (1800–2000)** | `920F` | SUM and REPLACE | `https://codeforces.com/problemset/problem/920/F` | 1900 | $`n, m \le 3 \times 10^5`$, $`a_i \le 10^6`$ | Cập nhật đoạn cắt tỉa theo thế năng ($d(x)$ hội tụ về $`\le 2`$ sau $`\le 6`$ bước) |
| **Trọng tâm (1800–2000)** | `1208D` | Restore Permutation | `https://codeforces.com/problemset/problem/1208/D` | 1900 | $`n \le 2 \times 10^5`$ | Đi bộ nhị phân trên cây phân đoạn (tìm kiếm nhị phân trên tổng tiền tố) |
| **Trọng tâm (1800–2000)** | `1354D` | Multiset | `https://codeforces.com/problemset/problem/1354/D` | 1900 | $`n, q \le 10^6`$ | Cây phân đoạn giá trị / xóa phần tử thứ tự thứ $k$ (bộ nhớ/thời gian gắt) |
| **Trọng tâm (1800–2000)** | `1478E` | Nezzar and Binary String | `https://codeforces.com/problemset/problem/1478/E` | 1900 | $`n, q \le 2 \times 10^5`$ | Đảo ngược thời gian + cập nhật lười gán đoạn và truy vấn tổng đoạn |
| **Trọng tâm (1800–2000)** | `380C` | Sereja and Brackets | `https://codeforces.com/problemset/problem/380/C` | 2000 | $`\lvert s \rvert \le 10^6`$, $`m \le 10^5`$ | Gộp vị nhóm không giao hoán `(matched, open, close)` |
| **Trọng tâm (1800–2000)** | `242E` | XOR on Segment | `https://codeforces.com/problemset/problem/242/E` | 2000 | $`n, m \le 10^5`$, $`a_i, x \le 10^6`$ | Tách bit kết hợp cập nhật lười đảo bit (20 bit) + truy vấn tổng đoạn |
| **Nâng cao (> 2000)** | `474F` | Ant colony | `https://codeforces.com/problemset/problem/474/F` | 2100 | $`n, t \le 10^5`$, $`s_i \le 10^9`$ | Vị nhóm đa trường `(gcd, min, min_cnt)` |
| **Nâng cao (> 2000)** | `1555E` | Boring Segments | `https://codeforces.com/problemset/problem/1555/E` | 2100 | $`n \le 3 \times 10^5`$, $`m \le 10^6`$ | Hai con trỏ + cập nhật lười cộng đoạn / duy trì min toàn cục kiểm tra độ phủ |
| **Nâng cao (> 2000)** | `52C` | Circular RMQ | `https://codeforces.com/problemset/problem/52/C` | 2200 | $`n, m \le 2 \times 10^5`$, $`\lvert a_i \rvert, \lvert v \rvert \le 10^6`$ | Cập nhật lười cộng đoạn + truy vấn min đoạn có tách đoạn vòng tròn ($l > r$) |
| **Nâng cao (> 2000)** | `1567E` | Non-Decreasing Dilemma | `https://codeforces.com/problemset/problem/1567/E` | 2200 | $`n, q \le 2 \times 10^5`$, $`a_i \le 10^9`$ | Vị nhóm không giao hoán nối biên (đoạn không giảm tiền tố/hậu tố) |
| **Nâng cao (> 2000)** | `1295E` | Permutation Separation | `https://codeforces.com/problemset/problem/1295/E` | 2200 | $`n \le 2 \times 10^5`$ | Quét theo giá trị + cập nhật lười cộng đoạn chi phí tiền tố / min toàn cục |
| **Nâng cao (> 2000)** | `558E` | A Simple Task | `https://codeforces.com/problemset/problem/558/E` | 2300 | $`n \le 10^5`$, $`q \le 5 \times 10^4`$ | Sắp xếp xâu con bằng 26 cây phân đoạn cập nhật lười gán đoạn |
| **Nâng cao (> 2000)** | `600E` | Lomsat gelral | `https://codeforces.com/problemset/problem/600/E` | 2300 | $`n \le 10^5`$ | Gộp cây phân đoạn động (tổng màu xuất hiện nhiều nhất trên cây) |
| **Nâng cao (> 2000)** | `145E` | Lucky Queries | `https://codeforces.com/problemset/problem/145/E` | 2400 | $`n \le 10^6`$, $`m \le 3 \times 10^5`$ | Nhãn lười đảo trạng thái + vị nhóm kép LIS/LDS `(c4, c7, c47, c74)` |
| **Nâng cao (> 2000)** | `446C` | DZY Loves Fibonacci Numbers | `https://codeforces.com/problemset/problem/446/C` | 2400 | $`n, m \le 3 \times 10^5`$ | Nhãn lười truy hồi tuyến tính Fibonacci 2 tham số |
| **Nâng cao (> 2000)** | `1439C` | Greedy Shopping | `https://codeforces.com/problemset/problem/1439/C` | 2400 | $`n, q \le 2 \times 10^5`$ | Mảng đơn điệu kết hợp cập nhật lười `chmax` (gán trên hậu tố) + đi bộ nhị phân |
| **Nâng cao (> 2000)** | `786B` | Legacy | `https://codeforces.com/problemset/problem/786/B` | 2600 | $`n, q \le 10^5`$ | Tối ưu dựng đồ thị bằng cây phân đoạn + Dijkstra |

### 3.2 Các bài `Raiden_Shougun` đã giải (BẮT BUỘC LOẠI TRỪ khỏi bộ luyện tập)

- `438D` (2300, *The Child and Sequence* — cây phân đoạn lấy dư trên đoạn cắt tỉa theo thế năng): **đã giải**, không đề xuất.
- `997E` (3000, *Good Subsegments* — cây phân đoạn tính tổng số lượng phần tử nhỏ nhất lịch sử): **đã giải**, không đề xuất.
- `526F` (3000, *Pudding Monsters* — cây phân đoạn cộng đoạn + đếm giá trị nhỏ nhất): **đã giải**, không đề xuất.

---

## 4. Đối chiếu Nguồn Quốc tế (Chỉ mang tính Bổ trợ)

- **CP-Algorithms — Segment Tree:** `https://cp-algorithms.com/data_structures/segment_tree.html`
  - Xác nhận cận bộ nhớ $4n$, cài đặt đệ quy `build`/`query`/`update`, cập nhật lười (lazy propagation), tìm kiếm nhị phân trên cây phân đoạn ("searching for the first element greater than a given amount") và cây phân đoạn 2D. Lưu ý: trang không có bài viết riêng về cây phân đoạn bền vững.
- **USACO Guide — Segment Tree Beats:** `https://usaco.guide/advanced/seg-tree-beats`
  - Đối chiếu chéo chứng minh thế năng năm 2016 của Ji Ruyi cho `chmin`/`chmax` ($`O((n+m)\log n)`$ khi không có cộng đoạn, $`O((n+m)\log^2 n)`$ khi có cộng đoạn) và cắt tỉa phép lấy dư trên đoạn.
- **USACO Guide — Persistent Data Structures:** `https://usaco.guide/advanced/persistent`
  - Đối chiếu chéo kỹ thuật sao chép đường đi ($`O(\log n)`$ nút cho mỗi lần cập nhật điểm) so với cách tiếp cận fat-node cho cây phân đoạn bền vững.
