# Các Cách Tiếp cận Phi Cổ điển ("Lạ") cho những Bài toán Lập trình Thi đấu Kinh điển

- **Ngày biên soạn:** 2026-12-04
- **Tài khoản mục tiêu:** `Raiden_Shougun` (Rating `1764`, Expert; Dải luyện tập khuyến nghị `1800–2000`; Ngôn ngữ ưu tiên `C++23`)
- **Ghi chú nghiên cứu nguồn gốc:** [some-other-weird-approachs-of-classical-problems.md](../research/some-other-weird-approachs-of-classical-problems.md)

---

## 1. Bối cảnh Tổng quan & Cá nhân hóa

### Tại sao các Mô hình Tư duy Phi Cổ điển Quan trọng với `Raiden_Shougun`

Hồ sơ Codeforces của bạn (`1764` Expert, tăng `+524` rating trong năm vòng gần nhất, với các bài đã AC đạt tới ngưỡng `2400–3100` ở mảng toán học và xây dựng) thể hiện một sự bất đối xứng cấu trúc rất rõ rệt:

- **Trần tư duy toán học & ad-hoc rất cao:** Các tag bạn giải nhiều nhất là `greedy` (29), `math` (25), `constructive algorithms` (18), `data structures` (14), `brute force` (13), và `dp` (11).
- **Hạ tầng thuật toán cốt lõi còn ít luyện tập:** Các tag nền tảng yếu nhất của bạn gồm `segment trees` (0), `shortest paths` (1), `bitmasks` (2), `dsu` (2), `divide and conquer` (2), `implementation` (3), `strings` (3), và `graphs` (5).
- **Hồ sơ phán quyết:** `WRONG_ANSWER` chiếm `52` trên `126` lượt nộp (`41.3%`), vượt xa `TIME_LIMIT_EXCEEDED` (`4`) và `RUNTIME_ERROR` (`4`).

Trong dải `1800–2400`, rất nhiều bài toán được ngụy trang như các bài cấu trúc dữ liệu hay đồ thị kinh điển nặng nề (Persistent Segment Tree, Cây 2D, Dynamic Connectivity, Edmonds' Blossom, Dynamic Suffix Automaton, hoặc Quy hoạch động/đồ thị $`O(n^2)`$). Cài đặt những cấu trúc cổ điển đó dưới áp lực phòng thi vừa chậm vừa là nguồn phát sinh chính của lỗi `WRONG_ANSWER`.

**Các cách tiếp cận phi cổ điển ("lạ")** biến trực tiếp thế mạnh toán học của bạn thành vũ khí lấp đầy các tag yếu: chúng xoay trục mô hình hóa của bài toán kinh điển sang một chiều khác (trục thời gian, thứ tự bậc, song song hóa từng word bit, đối ngẫu lồi, hoặc đại số tuyến tính), thay thế các cấu trúc 120 dòng bằng 15–45 dòng mã `C++23` sạch sẽ.

### Bản đồ So sánh Tư duy Cổ điển vs. Phi Cổ điển

| Bài toán Kinh điển | Cách tiếp cận Cổ điển Nặng | Cách tiếp cận Phi Cổ điển ("Lạ") | Dịch chuyển Độ phức tạp | Tag Yếu được Củng cố |
| --- | --- | --- | --- | --- |
| Tìm nhỏ thứ $`k`$ động / đa ngưỡng | Cây 2D / Persistent SegTree | **Tìm kiếm Nhị phân Song song (整体二分)** | Bộ nhớ $`O(N \log^2 N) \to O(N)`$ | `divide and conquer` |
| Thứ tự bộ phận 3D / DP 1D-1D | Fenwick / SegTree lồng nhau | **Chia để trị CDQ** | Bộ nhớ $`O(N \log^2 N) \to O(N)`$ | `divide and conquer` |
| Liên thông động / hai phía động | LCT / Euler Tour Tree online | **Segment Tree trên Thời gian + Rollback DSU** | Online phức tạp $`\to O((Q + M \log T)\log N)`$ offline | `segment trees`, `dsu`, `graphs` |
| Gộp cửa sổ trượt không khả nghịch (`gcd`, ma trận, DP) | Segment Tree / Sparse Table | **Hàng đợi Hai Ngăn xếp (SWAG)** | $`O(N \log N) \to O(N)`$ | `data structures`, `implementation` |
| Đếm tam giác ($`C_3`$) & chu trình 4 ($`C_4`$) | $`O(n^3)`$ hoặc $`O(nm)`$ | **DAG Định hướng theo Bậc** | $`O(nm) \to O(m \sqrt{m})`$ | `graphs` |
| MST đồ thị đầy đủ ẩn (vd: Xor-MST) | Kruskal $`O(n^2 \log n)`$ | **Borůvka + Đệ quy 0-1 Trie** | $`O(n^2 \log n) \to O(n \log n \log A)`$ | `dsu`, `bitmasks`, `graphs` |
| Đường đi ngắn nhất có cạnh đoạn | Trải $`O(n^2)`$ cạnh | **Dựng Đồ thị Tối ưu bằng Segment Tree** | $`O(n^2) \to O((n + m \log n)\log n)`$ | `segment trees`, `shortest paths` |
| Ghép cặp cực đại đồ thị tổng quát | Edmonds' Blossom | **Ma trận Tutte + Schwartz–Zippel** | 120 dòng Blossom $`\to`$ 15 dòng tính hạng $`O(n^3)`$ | `graphs`, `math` |
| Chọn đúng $`k`$ phần tử / DP $`L_1`$ 2D | DP $`O(nk)`$ hoặc $`O(n^2)`$ | **WQS Binary Search / Slope Trick** | $`O(nk) \to O(n \log V)`$ / $`O(n \log n)`$ | `dp`, `binary search` |
| Subset Sum / LCS / Khớp xâu Động | $`O(NS)`$, $`O(NM)`$, Dynamic SAM | **Bitset Tách Nhị phân / Hyyrö LCS / Shift-And** | Song song hóa word $`1/w`$ ($`w = 64`$) | `bitmasks`, `strings`, `dp` |

---

## 2. Trực giác Dẫn dắt (Gợi ý Từng bước để Chuyển đổi Góc nhìn)

Trước khi bước vào các chứng minh hình thức, hãy rèn phản xạ nhận diện thời điểm một "bức tường cổ điển" sụp đổ dưới một cách nhìn khác.

### Tình huống 1: Kiểm tra Đồ thị Hai phía Động có Xóa cạnh (`CF 813F` / `Luogu P5787`)

- **Bài toán:** Duy trì một đồ thị vô hướng qua các thao tác thêm cạnh và xóa cạnh; sau mỗi cập nhật, cho biết đồ thị hiện tại có phải là đồ thị hai phía hay không.
- **Bức tường cổ điển:** DSU dễ dàng kiểm tra tính hai phía khi chỉ có thao tác thêm cạnh (dùng DSU có trọng số chẵn lẻ hoặc DSU nhân đôi 2 bản sao), nhưng DSU không thể xóa một cạnh bất kỳ.
- **Gợi ý 1 (Đổi trục quan sát):** Thay vì hỏi "những cạnh nào tồn tại tại thời điểm $`t`$?", hãy hỏi "cạnh $`e`$ tồn tại trên khoảng thời gian $`[l_e, r_e]`$ nào?"
- **Gợi ý 2 (Phân rã Thời gian, không Phân rã Đồ thị):** Mọi đoạn thời gian $`[l_e, r_e]`$ đều phân rã thành tối đa $`2\lceil \log_2 T \rceil`$ nút trên một Segment Tree dựng trên các mốc thời gian $`1 \dots T`$.
- **Bước nhảy tư duy:** Một phép DFS trên Segment Tree thời gian chỉ bao giờ *thêm* cạnh khi đi xuống và *hoàn tác đúng cạnh vừa thêm gần nhất* (thứ tự ngăn xếp LIFO) khi quay lui lên. Thao tác xóa tùy ý biến mất hoàn toàn và trở thành thao tác hoàn tác ngăn xếp đơn giản!

### Tình huống 2: Đoạn con Liên tiếp Dài nhất có `gcd > 1` (`CF 1548B`)

- **Bài toán:** Cho dãy $`a_1, \dots, a_n`$, tìm đoạn con liên tiếp dài nhất sao cho mọi phần tử trong đoạn có cùng số dư khi chia cho một số $`m \ge 2`$ nào đó (tương đương đoạn con dài nhất của dãy hiệu $`d_i = |a_{i+1} - a_i|`$ có $`\gcd > 1`$).
- **Bức tường cổ điển:** Hai con trỏ thu hẹp từ đầu trái, nhưng `gcd` không có phần tử nghịch đảo — bạn không thể "chia bỏ" $`d_l`$ khỏi $`\gcd(d_l, \dots, d_r)`$, nên đa số thí sinh mặc định dùng Sparse Table hoặc Segment Tree (thời gian $`O(n \log n)`$, nhân thêm $`\log A`$ của GCD).
- **Gợi ý 1 (Tách cửa sổ tại một chốt):** Nếu cửa sổ $`[l, r]`$ được tách tại một điểm chốt nội bộ $`p`$ thành $`[l, p]`$ và $`[p+1, r]`$, thì $`\gcd(d_l, \dots, d_r) = \gcd(\text{suffix\_gcd}(l..p),\ \text{prefix\_gcd}(p+1..r))`$.
- **Gợi ý 2 (Tái dựng chốt khấu hao):** Duy trì $`[p+1, r]`$ trong ngăn xếp sau `S_in` và $`[l, p]`$ trong ngăn xếp trước `S_out`. Bỏ phần tử $`l`$ chỉ cần pop `S_out`. Chỉ khi `S_out` rỗng ta mới đổ toàn bộ `S_in` sang `S_out`, dời chốt tới $`r`$.
- **Bước nhảy tư duy:** Mỗi phần tử di chuyển từ `S_in` sang `S_out` tối đa đúng một lần. Bạn nhận được cửa sổ trượt tốn $`O(n)`$ phép gộp cho *mọi* nửa nhóm có tính kết hợp (GCD, nhân ma trận, vector DP cái túi 0/1, cơ sở tuyến tính).

### Tình huống 3: Xor-MST trên Đồ thị Đầy đủ (`CF 888G`)

- **Bài toán:** Cho $`n \le 2 \cdot 10^5`$ số nguyên $`a_i < 2^{30}`$, tìm MST của đồ thị đầy đủ mà cạnh $`(u, v)`$ có trọng số $`a_u \oplus a_v`$.
- **Bức tường cổ điển:** Có tới $`\binom{n}{2} \approx 2 \cdot 10^{10}`$ cạnh; Kruskal và Prim thậm chí không thể liệt kê hết các cạnh.
- **Gợi ý 1 (Đổi thuật toán MST):** Thuật toán Borůvka không bao giờ sắp xếp toàn bộ tập cạnh — nó chỉ yêu cầu mỗi thành phần liên thông tìm duy nhất cạnh nhẹ nhất đi ra ngoài thành phần đó, lặp tối đa $`\lceil \log_2 n \rceil`$ vòng.
- **Gợi ý 2 (Tách lát cắt theo bit):** Chèn toàn bộ $`a_i`$ vào một 0-1 Trie. Tại bit cao nhất $`b`$ mà cả nhánh `0` ($`L`$) lẫn nhánh `1` ($`R`$) đều khác rỗng, *mọi* cạnh nội bộ trong $`L`$ hoặc trong $`R`$ đều có trọng số $`< 2^b`$, trong khi *mọi* cạnh bắc ngang giữa $`L`$ và $`R`$ đều có trọng số $`\ge 2^b`$.
- **Bước nhảy tư duy:** Theo Tính chất Lát cắt (Cut Property) của MST, cây khung tối ưu bắt buộc phải nối thông nội bộ $`L`$, nối thông nội bộ $`R`$, và thêm **đúng một** cạnh bắc ngang nhẹ nhất giữa $`L`$ và $`R`$. Truy vấn cây con nhỏ hơn vào Trie của cây con lớn hơn giải trọn bài MST trong $`O(n \log n \log A)`$ mà thậm chí không cần chạy các vòng DSU tường minh!

### Tình huống 4: Ràng buộc Đúng $`k`$ Phần tử & Quy hoạch động Song song hóa Word

- **Tìm kiếm Nhị phân WQS (Aliens Trick):** Khi một bài DP bắt buộc "chọn *đúng* $`k`$ đoạn" ($`O(nk)`$), hãy hỏi: *chi phí tối ưu $`g(k)`$ có lồi theo $`k`$ không?* Nếu có, hãy bỏ chiều $`k`$ và đánh thuế $`\lambda`$ lên mỗi đoạn được chọn. Tìm kiếm nhị phân theo $`\lambda`$ đưa DP $`O(nk)`$ về $`O(n \log V)`$.
- **Song song hóa Bit (Bit-Parallelism):** Khi bảng DP chỉ mang giá trị boolean hoặc sai phân kề thuộc $`\{0, 1\}`$ (Subset Sum, LCS, Khớp xâu Động), hãy nén 64 trạng thái vào một `uint64_t` và để các lệnh bit/số học của CPU (bao gồm cả lan truyền bit nhớ/mượn nhị phân!) chuyển 64 trạng thái trong một chu kỳ xung nhịp.

---

## 3. Lý thuyết Hình thức & Chứng minh

### 3.1 Khử Chiều & Triệt tiêu Thao tác Xóa bằng Kỹ thuật Offline

#### A. Tìm kiếm Nhị phân Song song (Parallel Binary Search / 整体二分)

> **Nguồn gốc:** OI Wiki (`misc/parallel-binsearch/`); 许昊然 (2013), *《浅谈数据结构题的几个非经典解法》* (Tuyển tập Luận văn Đội tuyển Quốc gia Trung Quốc IOI 2013).

**Định nghĩa.** Cho một chuỗi các phép cập nhật và $`Q`$ truy vấn offline có đáp án nằm trong miền giá trị $`[L, R]`$, Tìm kiếm Nhị phân Song song giải đồng thời mọi truy vấn qua thủ tục đệ quy `solve(L, R, ops)`, trong đó `ops` chứa tập con các thao tác và truy vấn có đáp án chắc chắn nằm trong $`[L, R]`$.

**Định lý 3.1 (Năm Điều kiện Cần — 许昊然 2013 / OI Wiki).** Tìm kiếm Nhị phân Song song hợp lệ khi và chỉ khi:
1. Vị từ quyết định của từng truy vấn là đơn điệu trên $`[L, R]`$.
2. Đóng góp của các phép cập nhật khác nhau vào vị từ của một truy vấn là độc lập lẫn nhau.
3. Đóng góp của mỗi phép cập nhật là đại lượng cố định, không phụ thuộc vào giá trị đoán hiện tại `mid`.
4. Các đóng góp có tính giao hoán và kết hợp (tính cộng).
5. Các truy vấn có thể trả lời offline.

**Chứng minh Độ phức tạp & Bất biến Sống còn.** Xét lời gọi `solve(L, R, ops)` với `mid = (L + R) / 2`. Ta duyệt `ops` theo đúng thứ tự thời gian:
- Các phép cập nhật có giá trị $`\le \text{mid}`$ được áp dụng lên Fenwick Tree 1D và đẩy vào `left_ops`; các cập nhật còn lại đẩy vào `right_ops`.
- Các truy vấn được kiểm tra trên Fenwick Tree; những truy vấn thỏa mãn đi vào `left_ops`, còn những truy vấn chưa thỏa mãn trừ đi đóng góp của nửa trái khỏi mục tiêu $`k`$ rồi đi vào `right_ops`.
- **Bất biến Hoàn tác Bắt buộc:** Trước khi đệ quy, chỉ hoàn tác *đúng* các cập nhật đã áp dụng trong lời gọi này (tuyệt đối không `memset` toàn bộ Fenwick Tree kích thước $`N`$!).

Gọi $`S = |\text{ops}|`$ tại một nút đệ quy. Khối lượng công việc tại nút đó là $`O(S \log N)`$. Do mọi thao tác/truy vấn được phân hoạch chặt vào đúng một trong hai tập `left_ops` hoặc `right_ops`, tổng giá trị $`S`$ trên tất cả các nút ở bất kỳ độ sâu đệ quy $`d`$ nào đều không vượt quá $`N + Q`$. Với độ sâu đệ quy $`\lceil \log_2(V + 1) \rceil`$ (trong đó $`V = R - L + 1`$), tổng thời gian là:

```math
T(N, Q, V) = \sum_{d=0}^{\lceil \log_2 V \rceil} O\bigl((N + Q) \log N\bigr) = O\bigl((N + Q) \log V \log N\bigr)
```

và bộ nhớ chặt là $`O(N + Q)`$ (so với $`O(N \log^2 N)`$ của Fenwick-of-Segment-Trees 2D).

#### B. Chia để trị CDQ (CDQ Divide & Conquer / CDQ 分治)

> **Nguồn gốc:** OI Wiki (`misc/cdq-divide/`); 陈丹琦 (2008), *《从《Cash》谈一类分治算法的应用》*.

**Cơ chế.** Để tính đóng góp của các cặp $`(i, j)`$ thỏa mãn $`x_i \le x_j, y_i \le y_j, z_i \le z_j`$ (sau khi sắp xếp theo $`x`$ và gộp các điểm trùng nhau):
1. Chia đoạn $`[l, r]`$ tại $`m = \lfloor (l + r) / 2 \rfloor`$.
2. Với **chuyển trạng thái Quy hoạch động** ($`j`$ phụ thuộc vào $`dp[i]`$ đã chốt xong), bắt buộc tuân thủ duyệt **trung thứ tự**: giải $`[l, m]`$ $`\to`$ tính đóng góp chéo $`[l, m] \to [m+1, r]`$ $`\to`$ giải $`[m+1, r]`$. (Với bài toán đếm thứ tự bộ phận 3D tĩnh, duyệt hậu thứ tự kết hợp merge-sort theo $`y`$ giúp tránh sắp xếp lại.)
3. Ở bước đóng góp chéo, sắp xếp $`[l, m]`$ và $`[m+1, r]`$ theo $`y`$, quét hai con trỏ, chèn $`z_i`$ vào Fenwick Tree 1D, truy vấn tiền tố $`\le z_j`$, rồi hoàn tác các phần tử đã chèn.

**Độ phức tạp.** Hệ thức truy hồi là $`T(n) = 2T(n/2) + O(n \log n)`$, giải theo Định lý Thợ (Master Theorem) cho thời gian $`O(n \log^2 n)`$ và không gian $`O(n)`$.

#### C. Chia để trị trên Cây Phân đoạn theo Thời gian + Rollback DSU

> **Nguồn gốc:** OI Wiki (`ds/seg-offline/`); 黄佳旭 (2024), *《浅谈一类基于线段树分治的信息维护算法》* (Tuyển tập Luận văn Đội tuyển Quốc gia Trung Quốc IOI 2024); CP-Algorithms (`deleting_from_ds.html`).

**Bổ đề 3.2 (Phân rã Đoạn).** Mọi khoảng thời gian hoạt động $`[l_e, r_e] \subseteq [1, T]`$ đều phân rã thành tối đa $`2\lceil \log_2 T \rceil`$ nút chuẩn của một Segment Tree nhị phân dựng trên $`[1, T]`$.

**Bổ đề 3.3 (Chặn Chiều cao Rollback DSU).** Một Disjoint Set Union sử dụng **gộp theo kích thước (union-by-size)** (gắn cây nhỏ hơn dưới gốc cây lớn hơn) và **không nén đường đi** luôn duy trì chiều cao cây $`h \le \lfloor \log_2 N \rfloor`$.
- *Chứng minh:* Mỗi lần độ sâu của một đỉnh tăng thêm $`1`$, kích thước thành phần liên thông chứa nó tăng ít nhất gấp đôi. Vì kích thước thành phần không thể vượt quá $`N`$, độ sâu bị chặn bởi $`\lfloor \log_2 N \rfloor`$. Mỗi lệnh `unite(u, v)` chỉ sửa tối đa hai ô mảng (cha và kích thước) rồi đẩy một bản ghi vào ngăn xếp lịch sử, nên `find`, `unite`, và `rollback` đều chạy trong thời gian trường hợp xấu nhất $`O(\log N)`$ (riêng `rollback` mất $`O(1)`$ cho mỗi lần hoàn tác một phép gộp).

**Định lý 3.4 (Liên thông Động / Hai phía Động Offline).** Thực hiện đúng một lần DFS trên Segment Tree thời gian — áp dụng danh sách cạnh của nút khi đi vào, trả lời truy vấn tại nút lá, và hoàn tác ngăn xếp DSU khi thoát ra — xử lý $`M`$ khoảng tồn tại cạnh và $`Q`$ truy vấn trong:

```math
O\bigl((Q + M \log T) \log N\bigr) \text{ time}, \qquad O(N + M \log T) \text{ space}.
```

*Mở rộng kiểm tra Đồ thị Hai phía:* Biểu diễn mỗi đỉnh $`u \in \{1, \dots, N\}`$ bằng DSU mở rộng 2 bản sao ($`u`$ và $`u + N`$, gộp $`(u, v + N)`$ và $`(v, u + N)`$ cho mỗi cạnh $`(u, v)`$, và phát hiện chu trình lẻ khi và chỉ khi `find(u) == find(v)`) hoặc lưu bit chẵn lẻ cạnh `dist[u]` so với `par[u]`. Cách mã hóa 2 bản sao triệt tiêu lỗi XOR chẵn lẻ với chi phí chỉ $`2N`$ nút.

#### D. Hàng đợi Hai Ngăn xếp (Sliding Window Aggregation / SWAG)

> **Nguồn gốc:** OI Wiki (`ds/queue/`); CP-Algorithms (`stack_queue_minimum.html`).

Cho $`(S, \oplus)`$ là một nửa nhóm kết hợp (không cần phần tử nghịch đảo, ví dụ $`\gcd`$, nhân ma trận, tích chập min-plus). Duy trì hai ngăn xếp:
- `S_in`: lưu các phần tử vừa đẩy vào $`(x, \text{agg}_{\text{in}})`$ với $`\text{agg}_{\text{in}} = x_1 \oplus x_2 \oplus \dots \oplus x_k`$ (từ trái sang phải).
- `S_out`: lưu các phần tử sẵn sàng lấy ra $`(y, \text{agg}_{\text{out}})`$ với $`\text{agg}_{\text{out}} = y_m \oplus y_{m-1} \oplus \dots \oplus y_1`$ (từ đỉnh xuống đáy khớp đúng thứ tự thời gian từ trái sang phải).

**Định lý 3.5 (Chi phí Khấu hao $`O(1)`$ Phép Gộp Nửa nhóm).** Định nghĩa hàm thế năng $`\Phi = |S_{\text{in}}|`$.
- `push_back(x)`: thực hiện $`1`$ phép gộp và tăng $`\Phi`$ thêm $`1`$. Chi phí khấu hao: $`1 + 1 = 2 = O(1)`$.
- `pop_front()`:
  - Nếu `S_out` khác rỗng: $`0`$ phép gộp, $`\Delta \Phi = 0`$. Chi phí khấu hao: $`O(1)`$.
  - Nếu `S_out` rỗng và $`|S_{\text{in}}| = k`$: chuyển toàn bộ $`k`$ phần tử sang `S_out` bằng $`k - 1`$ phép gộp, rồi bật phần tử đỉnh. Chi phí thực tế là $`k`$ thao tác, trong khi $`\Delta \Phi = -k`$. Chi phí khấu hao: $`k + (-k) = 0 = O(1)`$.
- `query()`: kết hợp `S_out.top().agg ⊕ S_in.top().agg` bằng tối đa $`1`$ phép gộp ($`O(1)`$).

Do đó, $`N`$ thao tác cửa sổ trượt chỉ gọi tối đa tổng cộng $`3N`$ phép gộp nửa nhóm!

---

### 3.2 Lý thuyết Đồ thị: Định hướng theo Bậc, Borůvka, Đồ thị Segment Tree, và Ma trận Tutte

#### A. Đếm Chu trình 3 đỉnh ($`C_3`$) và 4 đỉnh ($`C_4`$) bằng Định hướng theo Bậc

> **Nguồn gốc:** OI Wiki (`graph/rings-count/`).

Cho đơn đồ thị vô hướng $`G = (V, E)`$ với $`|V| = n, |E| = m`$, định nghĩa một thứ tự toàn phần ngặt $`\prec`$ trên tập đỉnh:

```math
u \prec v \iff \bigl(\deg(u) < \deg(v)\bigr) \lor \bigl(\deg(u) = \deg(v) \land u < v\bigr)
```

Định hướng mọi cạnh vô hướng $`\{u, v\} \in E`$ thành cung có hướng $`u \to v`$ khi $`u \prec v`$, thu được đồ thị có hướng $`D = (V, A)`$.

**Bổ đề 3.6 (Tính DAG & Chặn Bậc ra).** $`D`$ không có chu trình, và mọi đỉnh $`u \in V`$ thỏa mãn $`\deg^+(u) \le \sqrt{2m}`$.
- *Chứng minh:* Tính không chu trình suy ra ngay vì mỗi cung có hướng làm tăng ngặt thứ hạng theo $`\prec`$. Với mọi $`u \in V`$, mọi đỉnh kề ra $`v`$ của $`u`$ đều thỏa mãn $`\deg(v) \ge \deg(u) \ge \deg^+(u)`$. Cộng bậc vô hướng trên toàn bộ các đỉnh kề ra của $`u`$:

```math
\bigl(\deg^+(u)\bigr)^2 \le \sum_{u \to v} \deg(v) \le \sum_{w \in V} \deg(w) = 2m \implies \deg^+(u) \le \sqrt{2m}.
```

**Định lý 3.7 (Đếm Tam giác & Chu trình 4 trong $`O(m \sqrt{m})`$):**
- **Chu trình 3 đỉnh ($`C_3`$):** Mọi tam giác vô hướng $`\{u, v, w\}`$ với $`u \prec v \prec w`$ trở thành duy nhất cấu hình có hướng $`u \to v, u \to w, v \to w`$. Với mỗi $`u`$, đánh dấu tất cả các đỉnh kề ra $`v`$ của $`u`$, sau đó duyệt $`u \to v`$ và $`v \to w`$ để đếm số đỉnh $`w`$ đã đánh dấu. Tổng số vòng lặp trong cùng:

```math
\sum_{u \in V} \sum_{u \to v} \deg^+(v) = \sum_{(u, v) \in A} \deg^+(v) \le m \sqrt{2m} = O(m \sqrt{m}).
```

- **Chu trình 4 đỉnh ($`C_4`$):** Mọi chu trình 4 đỉnh có duy nhất một đỉnh $`u`$ đạt thứ hạng lớn nhất theo $`\prec`$, đối diện đỉnh $`w \prec u`$, nối qua hai đường đi phân biệt $`u - v_1 - w`$ và $`u - v_2 - w`$ với $`v_1, v_2 \prec u`$. Duyệt từng $`u \in V`$, các đỉnh kề vô hướng $`v`$ thỏa $`v \prec u`$, và các đỉnh kề ra có hướng $`v \to w`$ thỏa $`w \prec u`$ sẽ thăm mọi bộ ba $`(u, v, w)`$ trong $`\sum_{u} \sum_{v: \{u,v\}\in E} \deg^+(v) \le 2m \sqrt{2m} = O(m \sqrt{m})`$. Duy trì mảng đếm `cnt[w]` cho từng $`u`$ sẽ cộng $`\binom{\text{cnt}[w]}{2}`$ vào tổng số $`C_4`$ (mỗi chu trình 4 đỉnh được đếm đúng một lần tại đỉnh hạng lớn nhất duy nhất $`u`$, bằng cách liệt kê đúng các đường đi $`u - v \to w`$ với $`w \prec u`$ trong đó $`u`$ là đỉnh lớn nhất của chu trình!).

#### B. Thuật toán Borůvka & Đệ quy 0-1 Trie cho Xor-MST

> **Nguồn gốc:** OI Wiki (`graph/mst/`).

**Định lý 3.8 (Chặn Số vòng & Tính Không Chu trình của Borůvka).** Giả sử trọng số các cạnh được làm phân biệt ngặt bằng cách phá hòa tất định theo bộ $`(w(u, v), \min(u, v), \max(u, v))`$. Ở mỗi vòng, mọi thành phần liên thông chọn ra cạnh nhỏ nhất đi ra ngoài thành phần đó.
1. **Không chu trình:** Theo Tính chất Lát cắt (Cut Property) của MST, mọi cạnh được chọn đều thuộc về cây khung nhỏ nhất duy nhất; do đó hợp của các cạnh được chọn không chứa chu trình.
2. **Chặn số vòng:** Mỗi thành phần liên thông đều gộp với ít nhất một thành phần khác trong từng vòng (mỗi cây gộp $`c \ge 2`$ thành phần làm giảm số thành phần đi $`c - 1 \ge c / 2`$). Vì vậy số thành phần giảm ít nhất một nửa sau mỗi vòng, kết thúc sau tối đa $`\lceil \log_2 n \rceil`$ vòng.

**Hệ quả 3.9 (Đệ quy Từ trên xuống trên 0-1 Trie cho Xor-MST).** Trong đồ thị đầy đủ có $`w(u, v) = a_u \oplus a_v`$, xét bất kỳ nút nào ở tầng bit $`b`$ của 0-1 Trie có cả cây con `0` là $`L`$ lẫn cây con `1` là $`R`$ đều khác rỗng. Mọi cạnh nội bộ trong từng cây con có trọng số $`< 2^b`$, còn mọi cạnh bắc ngang giữa $`L`$ và $`R`$ có trọng số $`\ge 2^b`$. Do đó mọi đỉnh trong $`L`$ (và trong $`R`$) sẽ hợp nhất hoàn toàn trước khi xét bất kỳ cạnh bắc ngang nào; MST chứa **đúng một** cạnh bắc ngang giữa $`L`$ và $`R`$, chính là $`\min_{x \in L, y \in R} (x \oplus y)`$. Truy vấn từng phần tử của cây con nhỏ hơn vào Trie của cây con lớn hơn tốn $`O(\min(|L|, |R|) \cdot b)`$. Theo nguyên lý gộp nhỏ-vào-lớn (small-to-large), mỗi phần tử bị truy vấn tối đa $`\log_2 n`$ lần, cho tổng thời gian $`O(n \log n \log A)`$.

#### C. Tối ưu hóa Dựng Đồ thị bằng Cây Phân đoạn (线段树优化建图)

> **Nguồn gốc:** OI Wiki (`ds/seg/`).

Để hỗ trợ các cạnh có hướng $`u \to [l, r]`$ (trọng số $`w`$), $`[l, r] \to u`$ (trọng số $`w`$), và $`[l_1, r_1] \to [l_2, r_2]`$ (trọng số $`w`$) trên $`n`$ đỉnh:
- Dựng hai Segment Tree dùng chung $`n`$ đỉnh gốc làm nút lá:
  - **Cây ra (hướng xuống):** thêm cạnh trọng số $`0`$ dạng `parent -> left_child` và `parent -> right_child`.
  - **Cây vào (hướng lên):** thêm cạnh trọng số $`0`$ dạng `left_child -> parent` và `right_child -> parent`.
- Một cạnh điểm-đoạn $`u \to [l, r]`$ thêm $`O(\log n)`$ cạnh trọng số $`w`$ từ $`u`$ đến các nút chuẩn của cây ra phủ đúng $`[l, r]`$.
- Một cạnh đoạn-đoạn $`[l_1, r_1] \to [l_2, r_2]`$ tạo **một** đỉnh ảo phụ trợ $`v_{\text{aux}}`$, nối $`O(\log n)`$ nút chuẩn trên cây vào của $`[l_1, r_1]`$ tới $`v_{\text{aux}}`$ với trọng số $`w`$, và nối $`v_{\text{aux}}`$ tới $`O(\log n)`$ nút chuẩn trên cây ra của $`[l_2, r_2]`$ với trọng số $`0`$.

**Độ phức tạp:** $`m`$ thao tác cạnh đoạn sinh ra $`O(n + m)`$ đỉnh và $`O(n + m \log n)`$ cạnh, giảm Dijkstra từ $`O(n^2)`$ xuống $`O((n + m \log n) \log n)`$.

#### D. Ghép cặp Cực đại trên Đồ thị Tổng quát bằng Ma trận Tutte

> **Nguồn gốc:** OI Wiki (`graph/graph-matching/general-match/`); 陈胤伯 (2015), *《浅谈图的匹配算法及其应用》*; 杨家齐 (2017), *《基于线性代数的一般图匹配》*.

**Định nghĩa.** Với đồ thị vô hướng $`G = (V, E)`$ gồm $`n`$ đỉnh, **Ma trận Tutte** $`T(G)`$ là ma trận phản đối xứng $`n \times n`$ trên các biến hình thức $`\{x_{i, j}\}_{i < j}`$:

```math
T_{i, j} = \begin{cases} x_{i, j} & \text{if } (i, j) \in E \text{ and } i < j \\ -x_{j, i} & \text{if } (i, j) \in E \text{ and } i > j \\ 0 & \text{otherwise} \end{cases}
```

**Định lý 3.10 (Tutte 1947; Lovász 1979).** Kích thước ghép cặp cực đại $`\nu(G)`$ của một đồ thị tổng quát (có thể không hai phía) $`G`$ thỏa mãn:

```math
\nu(G) = \frac{1}{2} \operatorname{rank}\bigl(T(G)\bigr)
```

trong đó hạng được lấy trên trường hàm hữu tỷ $`\mathbb{Q}(\{x_{i, j}\})`$.

**Định lý 3.11 (Đánh giá Ngẫu nhiên Schwartz–Zippel).** Chọn một số nguyên tố lớn $`p`$ (ví dụ $`p = 998244353`$) và gán từng $`x_{i, j}`$ độc lập, ngẫu nhiên đều trên $`\mathbb{F}_p`$. Gọi $`M`$ là ma trận con chính không suy biến kích thước $`2\nu(G) \times 2\nu(G)`$ của $`T(G)`$; định thức $`\det(M)`$ là một đa thức nhiều biến khác không có bậc tổng $`2\nu(G) \le n`$. Theo Bổ đề Schwartz–Zippel:

```math
\Pr\bigl[\operatorname{rank}(T_{\mathbb{F}_p}(G)) < 2\nu(G)\bigr] \le \Pr\bigl[\det(M_{\mathbb{F}_p}) = 0\bigr] \le \frac{2\nu(G)}{p} \le \frac{n}{p}.
```

Với $`n \le 500`$ và $`p \approx 10^9`$, xác suất sai nhỏ hơn $`5 \cdot 10^{-7}`$ (và $`< 10^{-13}`$ nếu chạy độc lập 2 lần). Nhờ vậy, tính chính xác kích thước ghép cặp cực đại của mọi đồ thị tổng quát quy về đúng 15 dòng khử Gauss modulo trong $`O(n^3)`$! Như trình bày trong 杨家齐 (2017), duy trì $`T^{-1}`$ qua các cập nhật hạng 1 Sherman–Morrison / theo khối còn cho phép truy vết ra một bộ ghép cặp cực đại cụ thể trong $`O(n^3)`$ mà không phải cài Edmonds' Blossom.

---

### 3.3 Tính Lồi & Đối ngẫu trong Quy hoạch Động

#### A. Tìm kiếm Nhị phân WQS (Aliens Trick / 带权二分)

> **Nguồn gốc:** OI Wiki (`dp/opt/wqs/`); 王钦石 (2012), *《浅析一类二分方法》* (Bài tập Đội tuyển Quốc gia Trung Quốc IOI 2012).

**Định lý 3.12 (Đối ngẫu Lồi Lagrange).** Gọi $`g(x)`$ là chi phí nhỏ nhất của một phương án sử dụng đúng $`x`$ phần tử, và giả sử $`g(x)`$ lồi rời rạc:

```math
g(x + 1) - g(x) \ge g(x) - g(x - 1) \quad \forall x.
```

Xét bài toán không ràng buộc có phạt độ dốc (thưởng/phạt trên mỗi phần tử) $`\lambda`$:

```math
h(\lambda) = \min_{x} \bigl(g(x) - \lambda x\bigr).
```

Về mặt hình học, $`h(\lambda)`$ là tung độ gốc của đường thẳng tựa có hệ số góc $`\lambda`$ tiếp xúc với bao lồi dưới của tập điểm $`(x, g(x))`$. Vì $`g`$ lồi, tập các số lượng tiếp xúc tối ưu $`X^*(\lambda) = \arg\min_x (g(x) - \lambda x)`$ là một đoạn nguyên liên tiếp $`[x_{\min}(\lambda), x_{\max}(\lambda)]`$ dịch chuyển đơn điệu sang phải khi $`\lambda`$ tăng.

**Khôi phục Chính xác trên Đoạn Cộng tuyến (王钦石 2012).** Ngay cả khi $`(k, g(k))`$ nằm chặt bên trong một đoạn thẳng hàng sao cho $`x_{\min}(\lambda^*) < k < x_{\max}(\lambda^*)`$, mọi điểm trên đoạn đó đều nằm trên **cùng một đường tiếp tuyến** $`y = \lambda^* x + h(\lambda^*)`$. Vì thế:
1. Phá hòa nhất quán trong bài toán DP không ràng buộc (ví dụ luôn ưu tiên $`x`$ **nhỏ nhất** khi bằng chi phí đã phạt, trả về $`x_{\min}(\lambda)`$).
2. Tìm kiếm nhị phân theo giá trị $`\lambda^*`$ lớn nhất sao cho $`x_{\min}(\lambda^*) \le k`$.
3. Khôi phục đáp án chính xác bằng chính mục tiêu $`k`$ (tuyệt đối không dùng $`x_{\min}(\lambda^*)`$!):

```math
g(k) = h(\lambda^*) + \lambda^* \cdot k.
```

*(Khi $`g(x)`$ nhận giá trị nguyên, chỉ cần hệ số góc nguyên $`\lambda \in \mathbb{Z}`$ là đủ vì do tính lồi rời rạc, mọi điểm $`k`$ đều có ít nhất một tiếp tuyến tựa mang hệ số góc nguyên $`\lambda \in [g(k) - g(k-1),\ g(k+1) - g(k)]`$.)*

#### B. Slope Trick (维护分段线性凸函数)

> **Nguồn gốc:** OI Wiki (`dp/opt/slope-trick/`).

Xét bài toán DP kinh điển biến một mảng thành không giảm với chi phí $`L_1`$ nhỏ nhất:

```math
f_i(x) = \min_{y \le x} f_{i-1}(y) + |x - a_i|.
```

**Bất biến.** Mỗi hàm $`f_i(x)`$ là một hàm lồi tuyến tính từng khúc liên tục với các hệ số góc nguyên. Phép lấy cực tiểu tiền tố $`\tilde{f}_{i-1}(x) = \min_{y \le x} f_{i-1}(y)`$ kẹp toàn bộ các đoạn độ dốc dương về $`0`$, nên $`\tilde{f}_{i-1}(x)`$ có độ dốc không dương ở mọi nơi và đạt độ dốc $`0`$ tại điểm cực tiểu phải nhất $`x^*`$.

Biểu diễn $`\tilde{f}_i(x)`$ bởi `(min_val, L)` với `L` là max-heap lưu đa tập các điểm gãy mà tại đó độ dốc tăng thêm $`+1`$ (suy ra $`x^* = \max(L)`$). Cộng thêm $`|x - a_i|`$ làm giảm độ dốc đi $`1`$ với $`x < a_i`$ và tăng độ dốc thêm $`1`$ với $`x > a_i`$:
- Nếu $`a_i \ge \max(L)`$: đẩy $`a_i`$ vào `L` giữ nguyên `min_val` và dịch điểm cực tiểu tới $`a_i`$.
- Nếu $`a_i < \max(L)`$: đẩy $`a_i`$ **hai lần** vào `L` tạo ra độ dốc dương $`+1`$ ở bên phải $`t = \max(L)`$. Bước lấy cực tiểu tiền tố lập tức loại bỏ điểm gãy phải nhất $`t = \max(L)`$ khỏi `L` và tăng `min_val` thêm $`t - a_i`$.

Tổng độ phức tạp: thời gian $`O(N \log N)`$ và bộ nhớ $`O(N)`$.

#### C. Mở rộng Lý thuyết: Bảng Young & Định lý Greene cho $`k`$-LIS

> **Nguồn gốc:** 袁方舟 (2019), *《浅谈杨氏矩阵在信息学竞赛中的应用》* (Luận văn Dự tuyển Đội tuyển Quốc gia Trung Quốc IOI 2019).

Qua tương ứng **Robinson–Schensted–Knuth (RSK)**, chèn một hoán vị $`\pi`$ vào Bảng Young $`P`$ sinh ra các độ dài hàng $`\lambda_1 \ge \lambda_2 \ge \dots`$. Theo **Định lý Greene**, $`\sum_{i=1}^k \lambda_i`$ bằng kích thước lớn nhất của hợp $`k`$ dãy con tăng ($`k`$-LIS), còn $`\sum_{i=1}^k \lambda_i'`$ (độ dài các cột) bằng kích thước lớn nhất của hợp $`k`$ dãy con giảm. Vì mọi ô $`(r, c)`$ của Bảng Young $`n`$ ô đều thỏa mãn $`\min(r, c) \le \sqrt{n}`$, việc chỉ duy trì $`\lceil \sqrt{n} \rceil`$ hàng đầu của $`P`$ (bằng RSK tăng) và $`\lceil \sqrt{n} \rceil`$ hàng đầu của $`P^T`$ (bằng RSK giảm) tính được *toàn bộ* hình dạng bảng — tức là tính đồng thời $`k`$-LIS cho mọi $`k \in [1, n]`$ — trong thời gian $`O(n \sqrt{n} \log n)`$!

---

### 3.4 Song song hóa Bit & Khớp xâu bằng Đa thức

#### A. Bitset Subset Sum Tách Nhị phân khi $`\sum a_i = S`$

> **Nguồn gốc:** OI Wiki (`dp/knapsack/`, `lang/bitset/`).

**Định lý 3.13 (Subset Sum trong $`O(S \sqrt{S} / w)`$).** Cho các số nguyên dương $`a_1, \dots, a_n`$ có $`\sum_{i=1}^n a_i = S`$. Gom các giá trị bằng nhau để giá trị $`v`$ xuất hiện $`c_v`$ lần, rồi tách nhị phân từng $`c_v`$ thành $`\lfloor \log_2 c_v \rfloor + 1`$ vật phẩm. Khi đó tổng số vật phẩm sau khi tách $`K`$ thỏa mãn $`K = O(\sqrt{S})`$ (chặt hơn cận ngây thơ $`O(\sqrt{S} \log S)`$!).

*Chứng minh:* Chia các giá trị phân biệt $`v`$ thành hai nhóm:
- **Giá trị lớn ($`v > \sqrt{S}`$):** Vì $`\sum_{v > \sqrt{S}} v \cdot c_v \le S`$, tổng số vật phẩm *chưa tách* có $`v > \sqrt{S}`$ vốn đã không vượt quá $`S / \sqrt{S} = \sqrt{S}`$.
- **Giá trị nhỏ ($`v \le \sqrt{S}`$):** Mỗi giá trị $`v`$ đóng góp tối đa $`1 + \log_2 c_v`$ vật phẩm sau tách. Theo tính lõm của $`\log_2`$ (bất đẳng thức Jensen) trên $`m \le \sqrt{S}`$ giá trị $`1 \dots \lfloor \sqrt{S} \rfloor`$:

```math
\sum_{v=1}^{\lfloor \sqrt{S} \rfloor} (1 + \log_2 c_v) \le \sqrt{S} + \sum_{v=1}^{\lfloor \sqrt{S} \rfloor} \log_2\!\left(\frac{S}{v}\right)
```

Chặt hơn nữa: từ $`\sum_{v=1}^{\sqrt{S}} v c_v \le S`$, áp dụng AM-GM cho $`v c_v`$ ta có $`\prod_{v=1}^m c_v \le \frac{1}{m!} (S / m)^m`$, kết hợp xấp xỉ Stirling $`m! \ge (m/e)^m`$ cho $`\sum_{v=1}^m \log_2 c_v \le m \log_2\bigl(\frac{e S}{m^2}\bigr)`$. Với $`m \le \sqrt{S}`$, hàm $`f(m) = m \log_2(e S / m^2)`$ đạt cực đại tại $`m = \sqrt{S / e}`$, suy ra:

```math
K \le \sqrt{S} + \sqrt{S} + O(\sqrt{S}) = O(\sqrt{S}).
```

Chạy `dp |= (dp << weight)` trên `std::bitset<S + 1>` cho từng vật phẩm trong số $`O(\sqrt{S})`$ vật phẩm đó do vậy tốn chặt $`O(S \sqrt{S} / w)`$ thời gian ($`w = 64`$).

#### B. LCS Song song hóa Bit (Hyyrö 2004)

> **Nguồn gốc:** Heikki Hyyrö (2004), *Bit-Parallel LCS-length Computation Revisited* (AWOCA 2004); OI Wiki (`lang/bitset/`).

Đặt $`L[i][j] = \text{LCS}(A[1..i], B[1..j])`$. Định nghĩa bit sai phân ngang $`S_i[j] = L[i][j] - L[i][j-1] \in \{0, 1\}`$ (nên $`L[i][m] = \operatorname{popcount}(S_i)`$), và phần bù $`V_i = \neg S_i`$. Tiền xử lý với từng ký tự $`c`$ mặt nạ bit $`P[c]`$ có bit $`j`$ bằng `1` khi và chỉ khi $`B[j] = c`$.

Khi xử lý $`A[i]`$, đặt $`U = S_{i-1} \mid P[A[i]]`$. Vị trí $`j`$ có $`S_i[j] = 1`$ khi và chỉ khi nó là bit `1` *đầu tiên* của $`U`$ nằm chặt sau mỗi bit `1` của $`S_{i-1}`$ (hoặc là bit `1` đầu tiên của toàn bộ $`U`$). Phép trừ nhị phân thực hiện chính xác thao tác "tìm bit `1` kế tiếp và lan truyền bit mượn qua chuỗi bit `0`" ngay ở mức phần cứng:

```math
S_i = U \mathbin{\&} \neg\bigl(U - ((S_{i-1} \ll 1) \mid 1)\bigr).
```

Tương đương, Hyyrö (2004) chỉ ra rằng làm việc trực tiếp trên vector bù $`V_i = \neg S_i`$ (khởi tạo toàn bộ bit `1`) rút gọn truy hồi xuống đúng **4 phép toán bit/số học trên mỗi word 64-bit**:

```math
X = V_{i-1} \mathbin{\&} P[A[i]], \qquad V_i = (V_{i-1} + X) \mid (V_{i-1} - X).
```

*(Lưu ý: Vì $`X \subseteq V_{i-1}`$, phép trừ $`V_{i-1} - X`$ không bao giờ mượn chéo sang word kế tiếp, chỉ còn duy nhất bit nhớ của phép cộng $`V_{i-1} + X`$ cần lan truyền giữa các word 64-bit!)* Cuối cùng, $`\text{LCS}(A, B) = m - \operatorname{popcount}(V_n)`$, chạy trong thời gian $`O(nm / w)`$.

#### C. Khớp xâu có Ký tự Đại diện (Wildcard) bằng FFT

> **Nguồn gốc:** OI Wiki (`math/poly/fft/`); CP-Algorithms (`algebra/fft.html`).

KMP cổ điển thất bại khi mẫu $`P`$ hoặc văn bản $`S`$ chứa ký tự đại diện (`*` / `?`) vì quan hệ khớp ký tự mất tính bắc cầu. Ánh xạ `'a'..'z'` sang $`1 \dots 26`$ và ký tự đại diện sang $`0`$. Định nghĩa hàm sai khác không âm tại vị trí căn lề $`k`$:

```math
C(k) = \sum_{j=0}^{m-1} (S_{k+j} - P_j)^2 \, S_{k+j} P_j.
```

Mọi số hạng đều $`\ge 0`$, và bằng $`0`$ khi và chỉ khi $`S_{k+j} = 0`$, $`P_j = 0`$, hoặc $`S_{k+j} = P_j`$. Do đó $`C(k) = 0`$ khi và chỉ khi $`P`$ khớp với $`S[k \dots k+m-1]`$. Đảo ngược $`P`$ thành $`P'_t = P_{m-1-t}`$ khai triển $`C(k)`$ thành ba phép tích chập:

```math
C(k) = \bigl(S^3 * P' - 2 S^2 * P'^2 + S * P'^3\bigr)[k + m - 1]
```

tính được trong $`O((n + m) \log(n + m))`$ nhờ 3 lần biến đổi FFT/NTT.

---

## 4. Biến thể, Mở rộng & Tối ưu Hằng số

1. **Subset Sum Trộn Ngẫu nhiên & Quy hoạch động Cân bằng của Pisinger (1999):**
   - Với Subset Sum có trọng số $`w_i \le C`$ và mục tiêu $`T`$ rất lớn, Pisinger (1999) chứng minh thuật toán tất định **Balanced DP** $`O(n C)`$ bằng cách xuất phát từ vật phẩm ngắt tham lam và duy trì cửa sổ trạng thái bề rộng $`2C`$.
   - Phương án ngẫu nhiên chỉ 10 dòng: gọi `std::shuffle` trộn đều ngẫu nhiên $`n`$ vật phẩm. Theo bất đẳng thức Hoeffding (lấy mẫu không hoàn lại), tổng tiền tố của tập con tối ưu có tổng $`T`$ nằm trong khoảng $`O(\sqrt{n} \cdot C)`$ quanh đường nội suy tuyến tính $`\frac{i}{n} T`$ với xác suất cao. Giới hạn cửa sổ DP trong $`[\frac{i}{n}T - \Delta, \frac{i}{n}T + \Delta]`$ với $`\Delta \approx 2 C \sqrt{n}`$ giải Subset Sum trong $`O(n \sqrt{n} C / w)`$ bằng bitset!

2. **Phân nhóm Nhị phân (二进制分组 — 许昊然 2013) & Queue-like Undo (黄佳旭 2024):**
   - *Phân nhóm Nhị phân (Binary Grouping):* Biến bất kỳ cấu trúc truy vấn tĩnh phân rã được nào (như Aho-Corasick Automaton, Bao lồi) thành cấu trúc động **chỉ thêm online** bằng cách duy trì $`O(\log N)`$ khối có kích thước lũy thừa của 2 ($`2^{k_1}, 2^{k_2}, \dots`$), gộp các khối cùng kích thước giống phép cộng nhớ nhị phân (phụ phí chèn khấu hao $`O(\log N)`$, hệ số truy vấn $`O(\log N)`$).
   - *Queue-like Undo (黄佳旭 2024):* Nâng cấp bất kỳ cấu trúc hoàn tác LIFO nào (như Rollback DSU) để hỗ trợ **xóa FIFO online** (xóa phần tử cũ nhất) với phụ phí khấu hao $`O(\log N)`$ mà không cần Chia để trị Cây Phân đoạn offline, bằng cách gắn nhãn `A`/`B` cho các phần tử trong ngăn xếp và chỉ tái cấu trúc khi khối `B` cũ nhất bị rút cạn.

3. **Hàm sinh (`ln` + `exp`) cho Cái túi Vô hạn (`Luogu P4389`):**
   - Đếm số cách tạo mọi tổng $`s \in [1, m]`$ từ $`n`$ loại vật phẩm trọng số $`v_i`$ có hàm sinh thường $`F(x) = \prod_{i=1}^n (1 - x^{v_i})^{-1}`$. Lấy logarit hình thức biến tích thành tổng điều hòa:

```math
\ln F(x) = \sum_{v=1}^m c_v \sum_{k=1}^{\lfloor m/v \rfloor} \frac{x^{kv}}{k} \pmod{x^{m+1}}
```

   - Tính $`\ln F(x)`$ chỉ tốn thời gian điều hòa $`O(m \log m)`$, và đúng một phép $`\exp`$ đa thức (bằng phương pháp Newton + NTT) khôi phục toàn bộ $`m`$ đáp án cái túi trong tổng thời gian $`O(m \log m)`$!

4. **Tối ưu Hằng số & Bộ nhớ Đệm trên `C++23`:**
   - **Bitset Động Nhân đôi Template:** Thay vì lúc nào cũng cấp phát `std::bitset<1000001>` khi $`S`$ nhỏ, hãy điều phối qua template đệ quy (`if constexpr (B < MAX_B) if (S < B) solve<B>(); else dispatch<B * 2>();`), giúp thời gian chạy tỷ lệ trực tiếp với $`S`$ thay vì $`S_{\max}`$.
   - **Danh sách kề CSR phẳng cho Đếm $`C_3 / C_4`$ Định hướng Bậc:** Thay `vector<vector<int>>` bằng mảng phẳng kèm mảng offset cải thiện tính cục bộ cache L1/L2 gấp 2–3 lần trên đồ thị $`m = 2 \cdot 10^5`$.
   - **Word `uint64_t` thủ công cho Hyyrö LCS:** `std::bitset` không hỗ trợ phép cộng `+` hoặc trừ `-`; hãy dùng `std::vector<uint64_t>` với lan truyền `carry` tường minh và `std::popcount` trong `<bit>`.

---

## 5. Cài đặt Tham chiếu Chuẩn (`C++23`) & Danh sách Phòng tránh Lỗi

Bốn khuôn mẫu `C++23` độc lập dưới đây nhắm thẳng vào các tag yếu ưu tiên cao nhất của bạn (`segment trees`, `dsu`, `bitmasks`, `graphs`, `dp`) và đã được kiểm chứng biên dịch sạch với `-std=c++23`.

### 5.1 Hàng đợi Hai Ngăn xếp (SWAG) — Nửa nhóm Cửa sổ Trượt $`O(N)`$ (Mẫu `CF 1548B`)

```cpp
#include <algorithm>
#include <cstdint>
#include <numeric>
#include <utility>
#include <vector>

template <typename T, typename Op>
struct TwoStackQueue {
    struct Node {
        T val;
        T agg;
    };

    std::vector<Node> in_st, out_st;
    Op op;
    T id;

    explicit TwoStackQueue(Op op_fn, T identity) : op(std::move(op_fn)), id(identity) {}

    void push_back(T x) {
        T new_agg = in_st.empty() ? x : op(in_st.back().agg, x);
        in_st.push_back({x, new_agg});
    }

    void pop_front() {
        if (out_st.empty()) {
            while (!in_st.empty()) {
                T x = in_st.back().val;
                in_st.pop_back();
                T new_agg = out_st.empty() ? x : op(x, out_st.back().agg);
                out_st.push_back({x, new_agg});
            }
        }
        if (!out_st.empty()) out_st.pop_back();
    }

    [[nodiscard]] T query() const {
        if (in_st.empty() && out_st.empty()) return id;
        if (in_st.empty()) return out_st.back().agg;
        if (out_st.empty()) return in_st.back().agg;
        return op(out_st.back().agg, in_st.back().agg);
    }

    [[nodiscard]] bool empty() const { return in_st.empty() && out_st.empty(); }
};

// Vi du: Doan con dai nhat cua a[0..n-1] co GCD cac hieu lien tiep > 1 (CF 1548B)
inline int longest_gcd_friends(const std::vector<int64_t>& a) {
    int n = static_cast<int>(a.size());
    if (n <= 1) return n;
    auto gcd_op = [](int64_t x, int64_t y) { return std::gcd(x, y); };
    TwoStackQueue<int64_t, decltype(gcd_op)> q(gcd_op, 0LL);

    int best = 1;
    int l = 0;
    for (int r = 0; r < n - 1; ++r) {
        int64_t diff = std::abs(a[r + 1] - a[r]);
        q.push_back(diff);
        while (l <= r && q.query() == 1) {
            q.pop_front();
            ++l;
        }
        best = std::max(best, (r - l + 1) + 1);
    }
    return best;
}
```

### 5.2 Chia để trị Cây Phân đoạn theo Thời gian + Rollback Bipartite DSU (`CF 813F` / `Luogu P5787`)

```cpp
#include <utility>
#include <vector>

struct RollbackBipartiteDSU {
    std::vector<int> par; // am = -kich thuoc thanh phan lien thong
    std::vector<std::pair<int, int>> history;
    int n;

    explicit RollbackBipartiteDSU(int n_nodes) : par(2 * n_nodes, -1), n(n_nodes) {}

    [[nodiscard]] int find(int x) const {
        // BAT BUOC: KHONG nen duong di trong Rollback DSU!
        while (par[x] >= 0) x = par[x];
        return x;
    }

    void unite_raw(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return;
        if (par[a] > par[b]) std::swap(a, b); // dam bao a co kich thuoc lon hon (am hon)
        history.emplace_back(b, par[b]);
        par[a] += par[b];
        par[b] = a;
    }

    // Them canh vo huong (u, v) (0-indexed); tra ve false neu tao chu trinh le.
    bool add_edge(int u, int v) {
        if (find(u) == find(v)) return false;
        unite_raw(u, v + n);
        unite_raw(v, u + n);
        return true;
    }

    [[nodiscard]] int snapshot() const { return static_cast<int>(history.size()); }

    void rollback(int snap) {
        while (static_cast<int>(history.size()) > snap) {
            auto [b, old_sz] = history.back();
            history.pop_back();
            int a = par[b];
            par[a] -= old_sz;
            par[b] = old_sz;
        }
    }
};

struct TimeSegTree {
    int T;
    std::vector<std::vector<std::pair<int, int>>> tree;
    RollbackBipartiteDSU dsu;
    std::vector<bool> ans;

    TimeSegTree(int n_nodes, int time_slots)
        : T(time_slots), tree(4 * time_slots + 4), dsu(n_nodes), ans(time_slots + 1, false) {}

    void add_interval(int node, int l, int r, int ql, int qr, int u, int v) {
        if (ql > r || qr < l) return;
        if (ql <= l && r <= qr) {
            tree[node].emplace_back(u, v);
            return;
        }
        int mid = l + (r - l) / 2;
        add_interval(node * 2, l, mid, ql, qr, u, v);
        add_interval(node * 2 + 1, mid + 1, r, ql, qr, u, v);
    }

    void dfs(int node, int l, int r) {
        int snap = dsu.snapshot();
        bool ok = true;
        for (auto [u, v] : tree[node]) {
            if (!dsu.add_edge(u, v)) {
                ok = false;
                break;
            }
        }
        if (ok) {
            if (l == r) {
                ans[l] = true;
            } else {
                int mid = l + (r - l) / 2;
                dfs(node * 2, l, mid);
                dfs(node * 2 + 1, mid + 1, r);
            }
        }
        dsu.rollback(snap);
    }
};
```

### 5.3 Đếm Tam giác ($`C_3`$) bằng Định hướng theo Bậc — $`O(m \sqrt{m})`$ (`Luogu P1989`)

```cpp
#include <cstdint>
#include <utility>
#include <vector>

inline int64_t count_triangles(int n, const std::vector<std::pair<int, int>>& edges) {
    std::vector<int> deg(n, 0);
    for (auto [u, v] : edges) {
        ++deg[u];
        ++deg[v];
    }

    // Dinh huong tu (deg, id) nho hon sang (deg, id) lon hon
    std::vector<std::vector<int>> dag(n);
    for (auto [u, v] : edges) {
        if (deg[u] < deg[v] || (deg[u] == deg[v] && u < v)) {
            dag[u].push_back(v);
        } else {
            dag[v].push_back(u);
        }
    }

    std::vector<int> vis(n, -1);
    int64_t triangles = 0;
    for (int u = 0; u < n; ++u) {
        for (int v : dag[u]) vis[v] = u;
        for (int v : dag[u]) {
            for (int w : dag[v]) {
                if (vis[w] == u) ++triangles;
            }
        }
    }
    return triangles;
}
```

### 5.4 LCS Song song hóa Bit Hyyrö ($`O(nm/w)`$) & Slope Trick ($`O(n \log n)`$)

```cpp
#include <bit>
#include <cstdint>
#include <queue>
#include <string_view>
#include <vector>

// Hyyro (2004): LCS song song hoa bit 4 phep toan cho xau chu thuong ASCII
inline int bit_parallel_lcs(std::string_view a, std::string_view b) {
    const int m = static_cast<int>(b.size());
    if (a.empty() || m == 0) return 0;

    const int W = (m + 63) / 64;
    const uint64_t last_mask = (m % 64 == 0) ? ~0ULL : ((1ULL << (m % 64)) - 1ULL);

    std::vector<std::vector<uint64_t>> P(26, std::vector<uint64_t>(W, 0));
    for (int j = 0; j < m; ++j) {
        P[b[j] - 'a'][j / 64] |= (1ULL << (j % 64));
    }

    // V = ~S, khoi tao toan bo bit 1 (che dung m bit hop le)
    std::vector<uint64_t> V(W, ~0ULL);
    V.back() &= last_mask;

    for (char ch : a) {
        const auto& mask = P[ch - 'a'];
        uint64_t carry = 0;
        for (int w = 0; w < W; ++w) {
            uint64_t v = V[w];
            uint64_t x = v & mask[w];
            uint64_t sum = v + x;
            uint64_t c1 = (sum < v) ? 1ULL : 0ULL;
            uint64_t sum2 = sum + carry;
            uint64_t c2 = (sum2 < sum) ? 1ULL : 0ULL;
            carry = c1 | c2;
            // Vi x la tap con cua v, (v - x) khong bao gio muon bit!
            V[w] = sum2 | (v - x);
        }
        V.back() &= last_mask;
    }

    int ones_in_V = 0;
    for (uint64_t word : V) ones_in_V += std::popcount(word);
    return m - ones_in_V;
}

// Slope Trick: chi phi L1 nho nhat de bien mang thanh tang ngat (CF 713C)
// Doi bien b[i] = a[i] - i de dua tang ngat -> khong giam!
inline int64_t min_cost_strictly_increasing(const std::vector<int64_t>& a) {
    std::priority_queue<int64_t> L;
    int64_t min_cost = 0;
    for (int i = 0; i < static_cast<int>(a.size()); ++i) {
        int64_t x = a[i] - i;
        L.push(x);
        if (L.top() > x) {
            min_cost += L.top() - x;
            L.pop();
            L.push(x);
        }
    }
    return min_cost;
}
```

### Danh sách Kiểm tra Phòng tránh Bẫy (Hiệu chỉnh theo `52` Lượt `WRONG_ANSWER`)

1. **Khôi phục Cộng tuyến trong WQS:** Luôn tính `ans = best_penalized_cost + lambda * k` bằng **mục tiêu** `k`, tuyệt đối không dùng `count(lambda)` mà DP trả về. Phá hòa chi phí bằng nhau một cách nhất quán (ưu tiên số lượng phần tử nhỏ nhất hoặc lớn nhất).
2. **Kỷ luật Hoàn tác Theo phạm vi (Parallel Binary Search & CDQ):** Tuyệt đối không gọi `std::fill` hay `memset` trên toàn bộ Fenwick Tree bên trong hàm đệ quy — chỉ hoàn tác đúng các thao tác đã áp dụng ở nút hiện tại, nếu không $`O(N \log^2 N)`$ sẽ suy biến thành $`O(N^2)`$ TLE.
3. **Bẫy Nén Đường đi trong Rollback DSU:** Thêm `par[x] = find(par[x])` vào Rollback DSU sẽ âm thầm làm hỏng lịch sử hoàn tác và gây `WRONG_ANSWER` / `RUNTIME_ERROR` chập chờn. Luôn khai báo `find()` là `const` để trình biên dịch cấm sửa `par`.
4. **Phá hòa trong Borůvka:** Nếu hai cạnh có cùng trọng số, các thành phần có thể chọn tạo thành chu trình có hướng gồm các cạnh bằng trọng số. Luôn so sánh theo bộ `(weight, min(u, v), max(u, v))` để mọi cạnh có thứ hạng duy nhất toàn cục.
5. **Bit Cao Dư thừa trong Song song hóa Bit:** Ở cả Hyyrö LCS và Bitset Shift-And, luôn che word cuối bằng `last_mask` sau các phép dịch/cộng; các bit `1` thừa phía trên bit $`m - 1`$ sẽ làm sai lệch `std::popcount`.
6. **Tràn số 64-bit:** Số lượng tam giác/chu trình 4 (`int64_t`), tổng trọng số Xor-MST, và độ dốc WQS (`int64_t` / `__int128` cho $`\lambda \cdot k`$) rất dễ tràn `int` 32-bit.
7. **Stress-Test Tất định:** Mọi thuật toán phi cổ điển đều có bản đối chứng trâu $`O(n^2)`$ hoặc $`O(n^3)`$ cực kỳ đơn giản. Trước khi nộp, hãy chạy sinh test ngẫu nhiên đối chiếu với lời giải trâu trên 1.000 test nhỏ ($`n \le 10`$) để loại sạch lỗi lệch chỉ số và phá hòa gây `WRONG_ANSWER`.

---

## 6. Bộ Bài tập Chọn lọc theo Chủ đề (Lộ trình Luyện tập Cá nhân hóa)

> **Xác minh theo hồ sơ:** Mọi mã bài Codeforces dưới đây đã được kiểm tra tự động bảo đảm **0 trùng lặp** với `solved_problem_ids` trong `data/cf_profile.json`.

### Tầng 1: Nền tảng / Khởi động (Khóa chặt Cơ chế Cốt lõi)

| Nền tảng & Mã bài | Bài tập & Liên kết | Rating / Độ khó | Biến thể / Kỹ thuật con Kiểm tra | Gợi ý Mở đầu 1 dòng (Không lộ lời giải) |
| --- | --- | --- | --- | --- |
| **Luogu P1989** | [【模板】无向图三元环计数](https://www.luogu.com.cn/problem/P1989) | 普及+/提高 (~1600 CF eq.) | DAG Định hướng theo Bậc ($`C_3`$ trong $`O(m\sqrt{m})`$) | Định hướng mọi cạnh từ đỉnh bậc nhỏ sang đỉnh bậc lớn và chứng minh bậc ra tối đa $`\le \sqrt{2m}`$. |
| **CF 1695C** | [Zero Path](https://codeforces.com/problemset/problem/1695/C) | 1700 | Tính Liên tục + Chẵn lẻ thay cho Bitset DP | Thay vì lưu toàn bộ tập tổng đạt được, hãy kiểm tra xem hai đường đi kề nhau có thể bỏ sót giá trị cùng tính chẵn lẻ hay không. |
| **CF 1548B** | [Integers Have Friends](https://codeforces.com/problemset/problem/1548/B) | 1800 | Hàng đợi Hai Ngăn xếp (SWAG) cho GCD cửa sổ trượt $`O(n)`$ | Viết lại điều kiện đồng dư trên mảng hiệu kề nhau và duy trì cửa sổ hai con trỏ không khả nghịch bằng hai ngăn xếp. |

### Tầng 2: Dải Mục tiêu Chính (`1800–2300`, Lấp Khoảng trống Tag Yếu)

| Nền tảng & Mã bài | Bài tập & Liên kết | Rating / Độ khó | Biến thể / Kỹ thuật con Kiểm tra | Gợi ý Mở đầu 1 dòng (Không lộ lời giải) |
| --- | --- | --- | --- | --- |
| **CF 1830B** | [The BOSS Can Count Pairs](https://codeforces.com/problemset/problem/1830/B) | 2000 | Chặn ngưỡng Căn bậc hai trên $`\min(a_i, a_j)`$ | Vì $`b_i + b_j \le 2n`$, hãy chặn trên giá trị nhỏ hơn trong hai số $`a_i, a_j`$ và gom cặp theo giá trị nhỏ đó. |
| **Luogu P5787** | [【模板】线段树分治 / 二分图](https://www.luogu.com.cn/problem/P5787) | 提高+/省选- (~2100 CF eq.) | Segment Tree trên Thời gian + Rollback Bipartite DSU | Ánh xạ khoảng hoạt động $`[l, r]`$ của từng cạnh lên $`O(\log k)`$ nút cây thời gian rồi DFS với Rollback DSU 2 bản sao. |
| **CF 888G** | [Xor-MST](https://codeforces.com/problemset/problem/888/G) | 2300 | Borůvka + Đệ quy Từ trên xuống trên 0-1 Trie | Tại mỗi nút Trie có cả hai nhánh con khác rỗng, hãy hỏi có tối đa bao nhiêu cạnh của MST được phép bắc ngang giữa nhánh `0` và nhánh `1`. |
| **CF 755F** | [PolandBall and Gifts](https://codeforces.com/problemset/problem/755/F) | 2300 | Bitset Subset Sum Tách Nhị phân ($`O(n\sqrt{n}/w)`$) | Phân rã hoán vị thành các chu trình rời nhau có tổng độ dài bằng $`n`$, rồi kiểm tra tổng đúng $`k`$ bằng bitset DP tách nhị phân theo nhóm. |

### Tầng 3: Bứt phá / Tầm cỡ Olympiad (`2400+` CF, Luogu 省选/NOI, QOJ ICPC)

| Nền tảng & Mã bài | Bài tập & Liên kết | Rating / Độ khó | Biến thể / Kỹ thuật con Kiểm tra | Gợi ý Mở đầu 1 dòng (Không lộ lời giải) |
| --- | --- | --- | --- | --- |
| **CF 713C** | [Sonya and Problem Without a Legend](https://codeforces.com/problemset/problem/713/C) | 2400 | Slope Trick (Một Max-Heap $`O(n \log n)`$) | Đổi biến $`b_i = a_i - i`$ để chuyển tăng ngặt thành không giảm, rồi theo dõi các điểm gãy của đường cong DP lồi. |
| **CF 914F** | [Substrings in a String](https://codeforces.com/problemset/problem/914/F) | 2400 | Khớp xâu Động bằng Bitset Shift-And | Lưu 26 bitset vị trí xuất hiện ký tự và lấy giao các mặt nạ đã dịch theo từng ký tự của xâu mẫu. |
| **CF 813F** | [Bipartite Checking](https://codeforces.com/problemset/problem/813/F) | 2500 | Kiểm tra Hai phía Động Offline (Time SegTree + Rollback DSU) | Ghép cặp thời điểm thêm và thời điểm xóa (hoặc $`q`$) của mỗi cạnh thành các đoạn thời gian trước khi dựng Segment Tree thời gian. |
| **CF 786B** | [Legacy](https://codeforces.com/problemset/problem/786/B) | 2600 | Dựng Đồ thị Tối ưu bằng Segment Tree + Dijkstra | Dựng một Segment Tree hướng xuống và một hướng lên dùng chung $`n`$ nút lá để mỗi cạnh đoạn chỉ tách thành $`O(\log n)`$ cung. |
| **Luogu P3527** | [[POI2011] MET-Meteors](https://www.luogu.com.cn/problem/P3527) | 省选/NOI- (~2500 CF eq.) | Tìm kiếm Nhị phân Song song (整体二分) + Fenwick Tree | Tìm kiếm nhị phân đồng thời thời điểm hoàn thành của mọi quốc gia trong khi quét các trận mưa sao băng bằng BIT cộng đoạn. |
| **Luogu P4389** | [付公主的背包](https://www.luogu.com.cn/problem/P4389) | 省选/NOI- (~2600 CF eq.) | Hàm sinh $`\ln`$ + $`\exp`$ (NTT) cho Cái túi Vô hạn | Lấy logarit hình thức của $`\prod (1 - x^{v_i})^{-1}`$ để biến tích cái túi thành tổng chuỗi điều hòa. |
| **QOJ #10706** | [Red-Blue MST](https://qoj.ac/problem/10706) | Universal Cup / ICPC (~2600+ CF eq.) | WQS Binary Search / Phân hoạch Matroid | Cộng thêm một khoản phạt đồng nhất $`\lambda`$ vào mọi cạnh cùng một màu và chứng minh trọng số MST thu được lồi theo số cạnh màu đó. |
| **QOJ #7739** | [Knapsack](https://qoj.ac/problem/7739) | ICPC Nanjing 2023 (~2500+ CF eq.) | Tham lam Cấu trúc + Tách Cái túi | Sắp xếp vật phẩm theo trọng lượng và nhận xét rằng nghiệm tối ưu tách gọn thành cái túi trên tiền tố cộng hậu tố các vật phẩm giá trị lớn nhất lấy miễn phí. |

---

## 7. Trích dẫn Nguồn Gốc

### 7.1 OI Wiki (`https://oi-wiki.org/`)

1. Tìm kiếm Nhị phân Song song (整体二分): `https://oi-wiki.org/misc/parallel-binsearch/`
2. Chia để trị CDQ (CDQ 分治): `https://oi-wiki.org/misc/cdq-divide/`
3. Chia để trị Cây Phân đoạn theo Thời gian (线段树分治): `https://oi-wiki.org/ds/seg-offline/`
4. Hàng đợi Hai Ngăn xếp / Gộp Cửa sổ Trượt (双栈模拟队列): `https://oi-wiki.org/ds/queue/`
5. Đếm Chu trình 3 đỉnh & 4 đỉnh Định hướng Bậc (三元环 / 四元环计数): `https://oi-wiki.org/graph/rings-count/`
6. Thuật toán Borůvka & Cây khung Nhỏ nhất: `https://oi-wiki.org/graph/mst/`
7. Tối ưu hóa Dựng Đồ thị bằng Cây Phân đoạn (线段树优化建图): `https://oi-wiki.org/ds/seg/`
8. Ghép cặp Cực đại Đồ thị Tổng quát & Ma trận Tutte: `https://oi-wiki.org/graph/graph-matching/general-match/`
9. Tìm kiếm Nhị phân WQS / Aliens Trick (WQS 二分): `https://oi-wiki.org/dp/opt/wqs/`
10. Slope Trick (维护分段线性凸函数): `https://oi-wiki.org/dp/opt/slope-trick/`
11. Bitset & Song song hóa Bit: `https://oi-wiki.org/lang/bitset/`
12. Quy hoạch động Cái túi & Tối ưu Tách Nhị phân: `https://oi-wiki.org/dp/knapsack/`
13. Khớp xâu & Shift-And: `https://oi-wiki.org/string/match/`
14. Biến đổi Fourier Nhanh & Khớp xâu Ký tự Đại diện: `https://oi-wiki.org/math/poly/fft/`

### 7.2 Luận văn Đội tuyển Quốc gia Trung Quốc (国家集训队论文 / NOI & IOI Trung Quốc)

1. **许昊然 (2013)**, *《浅谈数据结构题的几个非经典解法》* (*On Several Non-Classical Solutions to Data Structure Problems*), Tuyển tập Luận văn Đội tuyển Quốc gia Trung Quốc IOI 2013.
2. **王钦石 (2012)**, *《浅析一类二分方法》* (*Brief Analysis of a Class of Binary Search Methods*), Bài tập Đội tuyển Quốc gia Trung Quốc IOI 2012.
3. **陈丹琦 (2008)**, *《从《Cash》谈一类分治算法的应用》* (*On Applications of a Class of Divide-and-Conquer Algorithms from "Cash"*), Đội tuyển Quốc gia Trung Quốc IOI 2008.
4. **陈胤伯 (2015)**, *《浅谈图的匹配算法及其应用》* (*On Graph Matching Algorithms and Their Applications*), Tuyển tập Luận văn Đội tuyển Quốc gia Trung Quốc IOI 2015.
5. **杨家齐 (2017)**, *《基于线性代数的一般图匹配》* (*General Graph Matching Based on Linear Algebra*), Luận văn Dự tuyển Đội tuyển Quốc gia Trung Quốc IOI 2017.
6. **袁方舟 (2019)**, *《浅谈杨氏矩阵在信息学竞赛中的应用》* (*On Applications of Young Tableaux in Competitive Programming*), Luận văn Dự tuyển Đội tuyển Quốc gia Trung Quốc IOI 2019.
7. **黄佳旭 (2024)**, *《浅谈一类基于线段树分治的信息维护算法》* (*On a Class of Information Maintenance Algorithms Based on Segment Tree Divide & Conquer*), Tuyển tập Luận văn Đội tuyển Quốc gia Trung Quốc IOI 2024.

### 7.3 Đối chiếu Quốc tế & Tài liệu Học thuật

1. **CP-Algorithms — Deleting from a Data Structure in $`O(T(n) \log n)`$:** `https://cp-algorithms.com/data_structures/deleting_from_ds.html`
2. **CP-Algorithms — Minimum Stack / Minimum Queue:** `https://cp-algorithms.com/data_structures/stack_queue_minimum.html`
3. **CP-Algorithms — Fast Fourier Transform & String Matching:** `https://cp-algorithms.com/algebra/fft.html`
4. **Heikki Hyyrö (2004)**, *Bit-Parallel LCS-length Computation Revisited*, Proceedings of the 15th Australasian Workshop on Combinatorial Algorithms (AWOCA 2004).
5. **David Pisinger (1999)**, *Linear Time Algorithms for Knapsack Problems with Bounded Weights*, Journal of Algorithms, 33(1), 1–14.

### 7.4 Ghi chú Nghiên cứu trong Kho lưu trữ

- Toàn văn ghi chú nghiên cứu nguồn gốc đã kiểm chứng: [some-other-weird-approachs-of-classical-problems.md](../research/some-other-weird-approachs-of-classical-problems.md)
