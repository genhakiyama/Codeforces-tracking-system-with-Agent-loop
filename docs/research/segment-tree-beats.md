# Ghi chú nghiên cứu nguồn gốc: Segment Tree Beats (Cây phân đoạn thế năng / 吉司机线段树)

- **Ngày tổng hợp (UTC):** 2026-12-02
- **Chủ đề mục tiêu:** Segment Tree Beats (`Segment Tree Beats` / Cây phân đoạn thế năng / 吉司机线段树 / 势能线段树)
- **Hiệu chỉnh theo tài khoản:** `Raiden_Shougun` (Rating 1764, Expert; Khoảng luyện tập khuyến nghị 1800–2000; Ngôn ngữ ưu tiên `C++23`; số bài đã giải ở thẻ `segment trees` = 0; phân bố kết quả chưa `AC` chủ đạo: `WRONG_ANSWER` 52/126, `RUNTIME_ERROR` 4/126, `TIME_LIMIT_EXCEEDED` 4/126)
- **Thứ tự ưu tiên nguồn tài liệu (`SPEC.md` §2.3):**
  1. OI Wiki (`https://oi-wiki.org/`)
  2. Các bài báo Đội tuyển Quốc gia Trung Quốc (国家集训队论文 / NOI & IOI China National Team Papers)
  3. API và bài giải chính thức của Codeforces (`https://codeforces.com/apiHelp`, `https://codeforces.com/blog/entry/57319`)
  4. Đối chiếu quốc tế (CP-Algorithms, USACO Guide, Yosupo Judge)

---

## 1. Nguồn chính từ OI Wiki (`https://oi-wiki.org/`)

### 1.1 Thao tác cực trị đoạn & Cực trị lịch sử — `https://oi-wiki.org/ds/seg-beats/`

*(Đối chiếu chéo với định nghĩa Cây phân đoạn (Segment Tree) cơ sở và các tiên đề cập nhật lười (Lazy Propagation) tại `https://oi-wiki.org/ds/seg/`.)*

#### A. Vì sao Cập nhật lười (Lazy Propagation) tiêu chuẩn không hoạt động

- Cập nhật lười (Lazy Propagation) tiêu chuẩn đòi hỏi một nhãn lười (lazy tag) tự đồng cấu $`f \in F`$ có tính phân phối trên phép gộp nút: $`f(a \oplus b) = f(a) \oplus f(b)`$.
- Với các thao tác đoạn phi tuyến như **cập nhật đoạn `chmin`** ($`a_i \leftarrow \min(a_i, x)`$ với mọi $`i \in [L, R]`$) hoặc **cập nhật đoạn `chmax`** ($`a_i \leftarrow \max(a_i, x)`$), các phần tử bên trong đoạn của một nút bị tác động không đồng đều (chỉ các phần tử $> x$ mới thay đổi dưới `chmin`), do đó $`\sum_{i \in u} \min(a_i, x)`$ không thể tính trong $O(1)$ chỉ từ $`\sum_{i \in u} a_i`$ và $x$.

#### B. Trạng thái nút chuẩn & Cắt tỉa ba nhánh (Cập nhật đoạn `chmin` + Truy vấn đoạn tổng / cực đại)

Mỗi nút $u$ quản lý đoạn $[l, r]$ lưu trữ:

- `mx` ($`mx_1`$): giá trị lớn nhất trong $[l, r]$.
- `se` ($`mx_2`$): giá trị lớn thứ nhì **nghiêm ngặt** trong $[l, r]$ (khởi tạo bằng $`-\infty`$ khi mọi phần tử trong $[l, r]$ đều bằng nhau).
- `cnt`: số chỉ số $`i \in [l, r]`$ thỏa mãn $`a_i = \text{mx}`$.
- `sum`: tổng đoạn $`\sum_{i=l}^r a_i`$.

Khi áp dụng `chmin(L, R, v)` lên nút $u$:

1. **Điều kiện dừng (`v >= mx`):** Không có phần tử nào trong $[l, r]$ lớn hơn $v$; kết thúc ngay trong $O(1)$.
2. **Điều kiện gắn nhãn (`se < v < mx`):** **Chính xác** `cnt` phần tử lớn nhất đổi từ `mx` thành `v`; mọi phần tử còn lại ($`\le \text{se} < v`$) không đổi. Cập nhật:

   ```math
   \text{sum} \leftarrow \text{sum} + \text{cnt} \cdot (v - \text{mx}), \qquad \text{mx} \leftarrow v
   ```

   Gắn/cập nhật nhãn lười (lazy tag) `chmin` lên $u$ và kết thúc ngay mà không đệ quy xuống dưới.
3. **Điều kiện đệ quy xuống (`v <= se`):** Cả các phần tử lớn nhất lẫn không lớn nhất đều bị tác động; đẩy nhãn lười xuống (`pushdown`), đệ quy sang hai nút con trái và phải, rồi gọi `pushup(u)`.

> **Bất biến (Invariant) của `pushup` (Giá trị lớn thứ nhì nghiêm ngặt):**
> - Nếu `lc.mx == rc.mx`: `u.mx = lc.mx`, `u.cnt = lc.cnt + rc.cnt`, `u.se = max(lc.se, rc.se)`.
> - Nếu `lc.mx > rc.mx`: `u.mx = lc.mx`, `u.cnt = lc.cnt`, `u.se = max(lc.se, rc.mx)`.
> - Nếu `lc.mx < rc.mx`: `u.mx = rc.mx`, `u.cnt = rc.cnt`, `u.se = max(lc.mx, rc.se)`.

#### C. Phân tích thế năng & Cận độ phức tạp (势能分析)

1. **Thuần `chmin` (hoặc `chmin` + `chmax`) + Truy vấn đoạn tổng / cực đại — Phân tích khấu hao (Amortized Analysis) $`O((n + m) \log n)`$:**
   - Định nghĩa một **lớp nhãn (tag class / 标记类)** trên Cây phân đoạn (Segment Tree): gán cho mỗi nút $u$ một nhãn ảo $`t_u = \text{mx}_u`$, và nói nút $u$ giữ một **nhãn hiệu lực (effective tag)** nếu $u$ là gốc hoặc $`\text{mx}_u < \text{mx}_{\text{parent}(u)}`$ (tương đương với việc đếm các thành phần liên thông cực đại gồm các nút có cùng giá trị lớn nhất dọc theo các đường đi trên cây).
   - Định nghĩa hàm thế năng $`\Phi`$ là số nút giữ nhãn hiệu lực (hoặc số nút mà $`\text{mx}_{\text{lc}} \ne \text{mx}_{\text{rc}}`$; ban đầu $`\Phi_0 \le 2n`$).
   - **Bổ đề then chốt:** Mỗi khi một lời gọi `chmin(v)` rơi vào điều kiện đệ quy xuống (`v <= se`), có ít nhất hai lớp nhãn phân biệt trong cây con gốc $u$ (cụ thể là lớp của `mx` và ít nhất một lớp có giá trị $`\ge v`$, chẳng hạn `se`) bị gộp thành một lớp duy nhất mang giá trị $v$. Vì vậy, mỗi bước đệ quy không dừng vượt quá $`O(\log n)`$ nút trên đường biên đều làm giảm nghiêm ngặt $`\Phi`$ đi ít nhất $1$.
   - Mỗi thao tác `chmin` đi qua tối đa $`O(\log n)`$ nút biên (làm tăng $`\Phi`$ thêm tối đa $`O(\log n)`$ khi tách các nút bị phủ một phần). Cộng dồn qua $m$ thao tác cho tổng chi phí $`O((n + m) \log n)`$.
2. **Cập nhật đoạn `add` + Cập nhật đoạn `chmin` / `chmax` + Truy vấn đoạn tổng — Phân tích khấu hao (Amortized Analysis) $`O((n + m) \log^2 n)`$:**
   - Khi có thêm phép cộng đoạn, một thao tác `add` trên $[L, R]$ có thể tách các lớp nhãn hiện có dọc theo $`O(\log n)`$ nút biên, tạo ra tối đa $`O(\log n)`$ nhãn hiệu lực mới ở độ sâu lên đến $`O(\log n)`$.
   - Định nghĩa **hàm thế năng có trọng số độ sâu**:

     ```math
     \Phi = \sum_{u \text{ có nhãn hiệu lực}} \text{depth}(u)
     ```

   - Ban đầu $`\Phi_0 = O(n \log n)`$ (chính xác hơn, tổng $`\sum \text{depth}`$ của các nút có giá trị lớn nhất phân biệt ban đầu là $O(n)$ hoặc $`O(n \log n)`$).
   - Mỗi thao tác cộng đoạn `add` tạo ra tối đa $`O(\log n)`$ nhãn hiệu lực mới, mỗi nhãn có độ sâu $`\le \log_2 n`$, nên $`\Delta \Phi_{\text{add}} = O(\log^2 n)`$.
   - Mỗi bước đệ quy sâu (`v <= se`) trong `chmin` triệt tiêu ít nhất một nhãn hiệu lực ở độ sâu $`\ge \text{depth}(u)`$ và bù đủ chi phí đi xuống nút đó; khấu hao trên $m$ thao tác cho cận trên $`O((n + m) \log^2 n)`$.
   - *(Ghi chú về độ chặt của cận: Ji Ruyi đã nhận xét trong bài báo năm 2016 và blog trên Codeforces rằng chưa có bộ dữ liệu xấu nhất nào được biết đạt tới $`\Omega(m \log^2 n)`$ khi có cộng đoạn, và trên thực tế thời gian chạy rất gần với $`O((n + m) \log n)`$; việc cận chặt thực sự khi kết hợp cộng đoạn là $`\Theta((n + m) \log n)`$ hay $`\Theta((n + m) \log^2 n)`$ vẫn là một câu hỏi mở/được thảo luận rộng rãi trong giới lập trình thi đấu.)*

#### D. Kết hợp đồng thời `chmin` + `chmax` + `add` + `sum` (Bất biến cho trường hợp biên)

Khi duy trì đồng thời cả `(mx1, mx2, cnt_mx)` và `(mn1, mn2, cnt_mn)` trong một nút, **các cây con có 1 giá trị và 2 giá trị làm liên kết hai kênh cực đại và cực tiểu với nhau**:

- Nếu một nút có **1 giá trị phân biệt** (`mx1 == mn1`, `mx2 == -INF`, `mn2 == +INF`), việc áp dụng `chmin(v)` sẽ đặt `mx1 = mn1 = v` (và giữ nguyên `mx2 = -INF`, `mn2 = +INF`).
- Nếu một nút có **2 giá trị phân biệt** (`mx2 == mn1` và `mn2 == mx1`), việc áp dụng `chmin(v)` với `mx2 < v < mx1` cập nhật `mx1 = v` **và bắt buộc cũng phải cập nhật `mn2 = v`** (nếu không `mn2` sẽ bị lỗi thời!). Tương tự đối xứng, khi áp dụng `chmax(v)` với `mn1 < v < mn2` cập nhật `mn1 = v` **và bắt buộc cũng phải cập nhật `mx2 = v`**.
- Quên cập nhật chéo `mn2` / `mx2` ở nút 2 giá trị là nguyên nhân số 1 gây `WRONG_ANSWER` trong các cài đặt đầy đủ `chmin + chmax + add`.

#### E. Cực trị lịch sử & Vòng đời của nhãn (历史最值与标记的生存周期)

1. **Thuần cộng đoạn + Cực đại lịch sử (`his_mx`):**
   - Xét dãy các nhãn cộng được áp lên một nút giữa hai lần `pushdown`: $`\delta_1, \delta_2, \dots, \delta_k`$.
   - Lưu hai giá trị trong nhãn lười (lazy tag):
     - `add` $`= \sum_{i=1}^k \delta_i`$ (độ biến thiên tổng hiện tại).
     - `his_add` $`= \max_{0 \le j \le k} \sum_{i=1}^j \delta_i`$ (tổng tiền tố lớn nhất của các độ biến thiên kể từ lần `pushdown` gần nhất, luôn $`\ge 0`$).
   - **Phép hợp nhãn** (đẩy nhãn cha `(add_p, his_add_p)` xuống con `(add_c, his_add_c)`):

     ```math
     \text{his\_add}_c \leftarrow \max(\text{his\_add}_c,\ \text{add}_c + \text{his\_add}_p)
     ```

     ```math
     \text{add}_c \leftarrow \text{add}_c + \text{add}_p
     ```

     ```math
     \text{his\_mx}_c \leftarrow \max(\text{his\_mx}_c,\ \text{mx}_c + \text{his\_add}_p), \qquad \text{mx}_c \leftarrow \text{mx}_c + \text{add}_p
     ```

   - **Thứ tự bắt buộc:** Các trường lịch sử (`his_add_c`, `his_mx_c`) PHẢI được cập nhật dựa trên giá trị **cũ** của `add_c` và `mx_c` **trước khi** cập nhật `add_c` và `mx_c`.
2. **Cập nhật đoạn `add` + Cập nhật đoạn `chmin` + Cực đại lịch sử (`his_mx`) + Truy vấn đoạn tổng (Luogu P6242):**
   - Nhận xét cốt lõi từ OI Wiki và bài báo của Ji Ruyi: khi `chmin(v)` thỏa mãn `se < v < mx`, nó **chỉ** tác động lên các phần tử lớn nhất, trừ đi `(mx - v)` khỏi chúng — tức là nó đơn giản trở thành một **độ biến thiên cộng trên lớp phần tử lớn nhất** trong khi lớp phần tử không lớn nhất nhận độ biến thiên `0`!
   - Do đó, phân hoạch các phần tử trong mỗi nút thành hai kênh — **phần tử lớn nhất** (`a[i] == mx`) và **phần tử không lớn nhất** (`a[i] < mx`) — và duy trì **4 nhãn cộng**:
     - `add1`, `his_add1`: nhãn cộng hiện tại và nhãn cộng cực đại lịch sử cho nhóm phần tử **lớn nhất**.
     - `add2`, `his_add2`: nhãn cộng hiện tại và nhãn cộng cực đại lịch sử cho nhóm phần tử **không lớn nhất**.
   - Trong `pushdown(u)`: đặt $`M = \max(\text{lc.mx}, \text{rc.mx})`$.
     - Nếu `lc.mx == M`, nút con `lc` nhận `(u.add1, u.his_add1, u.add2, u.his_add2)`.
     - Ngược lại (`lc.mx < M`), không có phần tử nào của `lc` là cực đại của cha, nên `lc` nhận `(u.add2, u.his_add2, u.add2, u.his_add2)` cho **cả hai** kênh!
     - Hoàn toàn tương tự với `rc`.
   - Cách này quy gọn `chmin + add + his_mx + sum` về đúng 4 nhãn cộng mà không cần xử lý phép hợp nhãn `chmin` riêng biệt!
3. **Cộng đoạn + Gán đoạn + Cực đại lịch sử (Luogu P4314 / CPU 监控):**
   - Sử dụng **nhãn hợp nhất `(add, cov)`** hoặc phép biến đổi tổng quát trên nửa vành $`(\max, +)`$ có dạng $`f(x) = \max(x + a, b)`$ (trong đó `add(d)` là $`(d, -\infty)`$ và `assign(v)` là $`(-\infty, v)`$):
     - Phép hợp: $`(a_2, b_2) \circ (a_1, b_1) = (a_1 + a_2,\ \max(b_1 + a_2, b_2))`$.
     - Cực đại lịch sử của hai phép biến đổi: $`\max((a_1, b_1), (a_2, b_2)) = (\max(a_1, a_2),\ \max(b_1, b_2))`$.
   - Góc nhìn đại số này hợp nhất `add`, `assign`, `chmax` và `his_mx` trong một nửa vành $`(\max, +)`$ duy nhất!
4. **Tổng phiên bản lịch sử đoạn (区间历史版本和):**
   - Duy trì ma trận $`3 \times 3`$ (hoặc nhãn lười 4 số vô hướng tương đương) theo dõi `(sum, hist_sum, len)` qua các bước thời gian, hoặc theo dõi `(add_tag, hist_add_sum)` khi mỗi mốc thời gian $t$ cộng các giá trị hiện tại vào `hist_sum`. Với `chmin` + `his_sum`, tách `a[i]` thành hai kênh `mx` và `non-mx` hoàn toàn tương tự.

#### F. Họ Cây phân đoạn thế năng tổng quát (广义势能线段树)

OI Wiki và tài liệu OI Trung Quốc xếp nhiều dạng Cây phân đoạn (Segment Tree) cắt tỉa theo thế năng không dùng `chmin` vào chung mô hình **势能线段树**:

- **Chia lấy dư đoạn (`a[i] %= x`, Codeforces 438D):** Cắt tỉa nếu `mx < x`. Mỗi phép chia lấy dư có hiệu lực làm giảm $`a_i`$ xuống $`< a_i / 2`$, nên mỗi phần tử giảm tối đa $`\log_2 V`$ lần; tổng thời gian $`O((n + q) \log n \log V)`$ (với cập nhật điểm làm tăng thế năng tối đa $`\log_2 V`$ mỗi lần).
- **Đếm ước / Tổng chữ số / Căn bậc hai đoạn (`a[i] = f(a[i])`, Codeforces 920F, Codeforces 1791F, SP GSS4):** Cắt tỉa khi `mx <= fixed_point` (`<= 2` với $d(x)$, `<= 9` với tổng chữ số, `<= 1` với $`\lfloor\sqrt{x}\rfloor`$). Mỗi phần tử hội tụ sau $`O(\log \log V)`$ hoặc $O(1)$ bước $`\implies O((n \log \log V + q) \log n)`$.
- **Căn bậc hai đoạn + Cộng đoạn (UOJ #228) & Chia lấy sàn đoạn + Cộng đoạn (LOJ #6029):**
  - Khi `mx - floor(mx / d) == mn - floor(mn / d)` (hoặc `mx - floor(sqrt(mx)) == mn - floor(sqrt(mn))`), mọi phần tử trong nút đều giảm đi **cùng một hằng số chính xác** $`\Delta`$, nên phép toán phi tuyến suy biến thành một nhãn lười **trừ đoạn**!
  - Hàm thế năng $`\Phi = \sum_u \log(\text{mx}_u - \text{mn}_u + 1)`$ chứng minh thời gian khấu hao $`O((n + q) \log n \log V)`$.
- **Bitwise AND / OR đoạn + Truy vấn đoạn cực đại / tổng:**
  - Duy trì giá trị bitwise `and_v` và `or_v` ở mỗi nút. Bit $b$ đồng nhất trên toàn nút khi và chỉ khi bit $b$ của `(or_v ^ and_v)` bằng `0`.
  - Với `a[i] &= x`: nếu `((or_v ^ and_v) & ~x) == 0`, mọi bit sắp bị xóa đều giống nhau ở tất cả phần tử trong nút, nên phép AND bit quy về phép trừ đoạn (nhãn đồng nhất)!
  - Hàm thế năng $`\Phi = \sum_u \text{popcount}(\text{or\_v}_u \oplus \text{and\_v}_u)`$ cho độ phức tạp $`O((n \log V + q) \log n)`$ (hoặc $`O((n + q) \log n \log V)`$ khi có thêm cộng đoạn).

---

## 2. Các bài báo Đội tuyển Quốc gia Trung Quốc & Nền tảng lý thuyết (国家集训队论文)

1. **Ji Ruyi (吉如一 / `jiry_2`, 杭州学军中学), 2016 — 《区间最值操作与历史最值问题》 (*Interval Most-Value Operations and Historical Most-Value Problems*, IOI 2016 中国国家候选队论文集 / 2016年国家集训队论文)**
   - **Nền tảng lý thuyết gốc của Segment Tree Beats (Cây phân đoạn thế năng / 吉司机线段树).**
   - Hình thức hóa thuật toán cắt tỉa 3 nhánh (`v >= mx` dừng, `se < v < mx` gắn nhãn, `v <= se` đệ quy) cho bài toán cập nhật đoạn `chmin`/`chmax` + truy vấn đoạn tổng.
   - Chứng minh độ phức tạp khấu hao $`O((n + m) \log n)`$ cho thuần `chmin`/`chmax` + tổng thông qua hàm thế năng gộp lớp nhãn.
   - Chứng minh độ phức tạp khấu hao $`O((n + m) \log^2 n)`$ khi kết hợp cộng đoạn bằng hàm thế năng có trọng số độ sâu $`\Phi = \sum_{u \text{ có nhãn}} \text{depth}(u)`$.
   - Giới thiệu khái niệm **vòng đời của nhãn (标记的生存周期)**, cặp kênh nhãn cộng cực đại/không cực đại (`add1, his_add1, add2, his_add2`), và phép hợp nhãn $`(\max, +)`$ cho truy vấn cực đại lịch sử, cực tiểu lịch sử và tổng phiên bản lịch sử.
   - Các bài toán chuẩn OI Trung Quốc được phân tích/phổ biến cùng bài báo:
     - **HDU 5306** (*Gorgeous Sequence*): cập nhật đoạn `chmin`, truy vấn đoạn max, truy vấn đoạn tổng — bài mẫu gốc.
     - **UOJ #164** (清华集训 2015 *V*): cộng đoạn, trừ đoạn chặn dưới ở 0 ($`\max(a_i - x, 0)`$), gán đoạn, truy vấn điểm, truy vấn cực đại lịch sử — nhãn hợp nhất $`(\max, +)`$ dạng `(a, b)`.
     - **UOJ #169** (UR #11 *元旦老人与数列*): cộng đoạn, cập nhật đoạn `chmax`, truy vấn đoạn min, truy vấn đoạn cực tiểu lịch sử.
     - **BZOJ 4695 / Luogu P10639** (*最佳女选手*): cộng đoạn, cập nhật đoạn `chmin`, cập nhật đoạn `chmax`, truy vấn đoạn tổng, max, min.
     - **Luogu P4314 / BZOJ 3064** (*CPU 监控*): cộng đoạn, gán đoạn, truy vấn đoạn max, truy vấn đoạn cực đại lịch sử.
     - **Luogu P6242** (*【模板】线段树 3（区间最值操作、区间历史最值）*): cộng đoạn, cập nhật đoạn `chmin`, truy vấn đoạn tổng, max, cực đại lịch sử (5 thao tác).
     - **UOJ #228** (*基础数据结构练习题*): cộng đoạn + lấy $`\lfloor\sqrt{a_i}\rfloor`$ đoạn + truy vấn đoạn tổng.
     - **LOJ #6029** (雅礼集训 2017 Day1 *市场*): cộng đoạn + chia lấy sàn $`\lfloor a_i / d \rfloor`$ đoạn + truy vấn đoạn min + tổng.

2. **Zhang Kunwei (张昆玮 / zkw), 2010 — 《统计的力量——线段树全接触》 (*The Power of Statistics: Complete Contact with Segment Trees*, NOI Winter Camp / Tsinghua Lecture Monograph)**
   - Tài liệu tiền đề kinh điển về đại số cập nhật lười (Lazy Propagation), thứ tự hợp nhãn và tối ưu hằng số cho Cây phân đoạn (Segment Tree), được trích dẫn xuyên suốt các bài viết về Cây phân đoạn của OI Wiki.

---

## 3. Tài nguyên chính thức từ Codeforces & Danh mục bài tập đã kiểm chứng

### 3.1 Bài blog Codeforces uy tín (Trình bày gốc bằng tiếng Anh của tác giả)

- **Ji Ruyi (`jiry_2`), 2018 — *"A simple introduction to 'Segment tree beats'"***: `https://codeforces.com/blog/entry/57319`
  - Bản chuyển thể tiếng Anh của bài báo Đội tuyển Quốc gia IOI 2016 của Ji Ruyi, bao gồm:
    - Bài toán 1: Cập nhật đoạn `chmin` + truy vấn đoạn max + tổng ($`O((n + q) \log n)`$).
    - Bài toán 2: Cập nhật đoạn `chmin` + `chmax` + `add` + truy vấn đoạn tổng (cận trên $`O((n + q) \log^2 n)`$; nêu giả thuyết mở rằng cận chặt thực sự có thể là $`O((n + q) \log n)`$).
    - Bài toán 3: Truy vấn cực đại / cực tiểu / tổng lịch sử qua cơ chế hai kênh nhãn.
    - Mở rộng: Cập nhật đoạn chia lấy dư, GCD và phép toán bit dựa trên thế năng.

### 3.2 Các bài luyện tập Codeforces chưa giải (Loại trừ nghiêm ngặt `solved_problem_ids`)

Mọi mã bài dưới đây đã được đối chiếu với `solved_problem_ids` trong `data/cf_profile.json` của `Raiden_Shougun` (**không trùng lặp**).

| Cấp độ | Mã bài | Tên bài | URL | Rating | Giới hạn | Biến thể / Kỹ thuật nhánh được kiểm tra |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **Nền tảng / Khởi động** | `1791F` | Range Update Point Query | `https://codeforces.com/problemset/problem/1791/F` | 1500 | $`\sum n, \sum q \le 2 \times 10^5`$, $`a_i \le 10^9`$ | Cắt tỉa thế năng nhập môn: tổng chữ số hội tụ về $`\le 9`$ sau $`\le 3`$ bước (cắt tỉa khi `mx <= 9`) |
| **Trọng tâm mục tiêu (1800–2000)** | `914D` | Bash and a Tough Math Puzzle | `https://codeforces.com/problemset/problem/914/D` | 1900 | $`n \le 5 \times 10^5`$, $`q \le 4 \times 10^5`$, $`a_i \le 10^9`$ | Đệ quy có cận dừng sớm kiểu Beats trên Cây phân đoạn GCD (cắt tỉa nếu `gcd % x == 0`, dừng ngay khi `bad > 1`) |
| **Trọng tâm mục tiêu (1800–2000)** | `920F` | SUM and REPLACE | `https://codeforces.com/problemset/problem/920/F` | 2000 | $`n, m \le 3 \times 10^5`$, $`a_i \le 10^6`$ | Cập nhật đoạn hàm đếm ước $`d(a_i)`$ cắt tỉa theo thế năng (điểm bất động $`\le 2`$ sau $`\le 6`$ bước; cắt tỉa khi `mx <= 2`) |
| **Nâng cao / Cấp độ Olympic (> 2000)** | `444C` | DZY Loves Colors | `https://codeforces.com/problemset/problem/444/C` | 2400 | $`n, m \le 10^5`$ | Cây phân đoạn thế năng đồng màu: đệ quy cho tới khi nút chỉ có một màu, sau đó quy độ lệch màu về cộng đoạn |
| **Nâng cao / Cấp độ Olympic (> 2000)** | `1638E` | Colorful Operations | `https://codeforces.com/problemset/problem/1638/E` | 2400 | $`n, q \le 10^6`$ | Cắt tỉa thế năng đoạn đơn sắc / quản lý độ lệch màu theo nhãn lười |
| **Nâng cao / Cấp độ Olympic (> 2000)** | `1439C` | Greedy Shopping | `https://codeforces.com/problemset/problem/1439/C` | 2600 | $`n, q \le 2 \times 10^5`$, $`a_i, y \le 10^9`$ | Cập nhật tiền tố `chmax` trên mảng đơn điệu (gán đoạn qua tìm kiếm nhị phân) + duyệt tham lam trên Cây phân đoạn |
| **Nâng cao / Cấp độ Olympic (> 2000)** | `793F` | Julia the snail | `https://codeforces.com/problemset/problem/793/F` | 3000 | $`n, m, q \le 10^5`$ | Quét ngoại tuyến theo đầu mút phải + `chmax` có điều kiện bằng Segment Tree Beats (`if a[i] >= l then a[i] = r`) |
| **Nâng cao / Cấp độ Olympic (> 2000)** | `679E` | Bear and Bad Powers of 42 | `https://codeforces.com/problemset/problem/679/E` | 3100 | $`n, q \le 10^5`$, $`x \le 10^9`$ | Cây phân đoạn thế năng lưu khoảng cách tới lũy thừa tiếp theo của 42 (`min_dist`); cộng/gán đoạn kết hợp vòng lặp cộng lặp |
| **Nâng cao / Cấp độ Olympic (> 2000)** | `855F` | Nagini | `https://codeforces.com/problemset/problem/855/F` | 3100 | $`q \le 5 \times 10^4`$, $`x \le 10^5`$ | Segment Tree Beats hai lớp (`chmin` trên hai tia dương & âm + kích hoạt chỉ số hoạt động) |
| **Nâng cao / Cấp độ Olympic (> 2000)** | `1572F` | Stations | `https://codeforces.com/problemset/problem/1572/F` | 3100 | $`n, q \le 2 \times 10^5`$ | Segment Tree Beats `chmin` ghép với Cây phân đoạn cộng/tổng đoạn phụ (cập nhật số lượng phủ sóng khi `mx` đổi) |
| **Nâng cao / Cấp độ Olympic (> 2000)** | `1824D` | LuoTianyi and the Function | `https://codeforces.com/problemset/problem/1824/D` | 3100 | $`n, q \le 10^6`$ | Quét ngoại tuyến + Cây phân đoạn tổng phiên bản lịch sử trên các đoạn đơn điệu của vị trí xuất hiện cuối |
| **Nâng cao / Cấp độ Olympic (> 2000)** | `1290E` | Cartesian Tree | `https://codeforces.com/problemset/problem/1290/E` | 3300 | $`n \le 1.5 \times 10^5`$ | Bài Segment Tree Beats kinh điển cấp độ Olympic: chèn dần hoán vị và duy trì biên trái/phải qua `chmin` + `add` |

### 3.3 Các bài `Raiden_Shougun` đã giải (BẮT BUỘC LOẠI TRỪ khỏi lộ trình luyện tập)

- **`438D`** (*The Child and Sequence*, 2300 — Cây phân đoạn chia lấy dư đoạn cắt tỉa theo thế năng): **đã giải**, không đề xuất.
- **`997E`** (*Good Subsegments*, 3000 — Cây phân đoạn tổng số lượng cực tiểu lịch sử): **đã giải**, không đề xuất.
- **`526F`** (*Pudding Monsters*, 3000 — Cây phân đoạn cộng đoạn + đếm cực tiểu): **đã giải**, không đề xuất.

*(Ghi chú: `Raiden_Shougun` đã giải cả `438D` và `997E` — hai bài kinh điển về Beats/tổng lịch sử — dù bộ đếm thẻ `segment trees` trên Codeforces hiển thị 0 vì Codeforces gắn thẻ các bài này dưới `data structures` thay vì `segment trees`. Đây là một nhận định cá nhân hóa rất giá trị cho báo cáo!)*

---

## 4. Đối chiếu quốc tế (Bổ sung)

- **USACO Guide — Segment Tree Beats:** `https://usaco.guide/adv/seg_beats` (tác giả Benjamin Qi & Dustin Miao)
  - Đối chiếu lại chứng minh thế năng năm 2016 của Ji Ruyi ($`O((n + q) \log n)`$ cho `chmin`/`chmax` + tổng, $`O((n + q) \log^2 n)`$ khi có cộng đoạn), trừu tượng hóa `break_condition` / `tag_condition`, và mã mẫu C++ cho `chmin + chmax + add + sum`.
- **CP-Algorithms — Segment Tree:** `https://cp-algorithms.com/data_structures/segment_tree.html`
  - Xác nhận nền tảng cập nhật lười (Lazy Propagation) tiêu chuẩn; **không có bài viết riêng về Segment Tree Beats**, củng cố lý do OI Wiki (`https://oi-wiki.org/ds/seg-beats/`) và bài báo Đội tuyển Quốc gia năm 2016 của Ji Ruyi là các tài liệu tham khảo chính thống hàng đầu.
- **Yosupo Library Checker (Bài kiểm chuẩn):** `https://judge.yosupo.jp/problem/range_chmin_chmax_add_range_sum`
  - Bộ kiểm chuẩn tiêu chuẩn cho kiểm thử sinh test ngẫu nhiên (stress test) đầy đủ `chmin` + `chmax` + `add` + `sum` ($`N, Q \le 2 \times 10^5`$, $`|a_i|, |b| \le 10^{12}`$, kiểm tra an toàn tràn số 64-bit `int64_t` / `__int128` và bất biến nút 1 giá trị / 2 giá trị).
