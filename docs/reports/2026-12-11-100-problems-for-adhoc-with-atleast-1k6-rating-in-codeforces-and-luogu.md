# Làm Chủ Giải Toán Ad-Hoc Rating Cao: Lý Thuyết, Chứng Minh & Lộ Trình 100 Bài Kinh Điển (`>= 1600`, Codeforces & Luogu)

- **Cá nhân hóa cho:** `Raiden_Shougun` (Rating Codeforces `1764` — Expert; Dải luyện tập khuyến nghị `1800–2000`; Ngôn ngữ ưu tiên `C++23`)
- **Ghi chú nghiên cứu nguồn gốc:** [100-problems-for-adhoc-with-atleast-1k6-rating-in-codeforces-and-luogu.md](../research/100-problems-for-adhoc-with-atleast-1k6-rating-in-codeforces-and-luogu.md)
- **Phạm vi bộ bài tổng hợp:** 100 bài toán ad-hoc chưa giải đã xác minh (**60 Codeforces** có rating chính thức `>= 1600` + **40 Luogu** có mức độ khó chính thức `>= 普及+/提高`), hoàn toàn không trùng lặp với `solved_problem_ids`, được tổ chức theo 8 dạng bài kinh điển và 4 bậc độ khó chuẩn hóa.

---

## 1. Bối Cảnh Tổng Quan & Cá Nhân Hóa

### 1.1 Chẩn Đoán Hồ Sơ cho `Raiden_Shougun`

Quỹ đạo Codeforces gần đây của bạn cho thấy đà tăng trưởng rất mạnh: năm kỳ thi tăng điểm liên tiếp (từ Round 1131 đến Round 1137) đã đưa rating từ `1240` lên `1764` (Expert), nổi bật với hạng `154` tại Codeforces Round 1137 (Div. 2). Hồ sơ các tag đã giải xác nhận bạn có trực giác nền tảng tốt ở các nhóm tư duy cốt lõi:

- **Điểm mạnh nổi bật:** `greedy` (29 bài), `math` (25), `constructive algorithms` (18), `data structures` (14), `brute force` (13), và `dp` (11), bao gồm cả những bài giải lẻ vươn tới dải `2400–3199`.
- **Nút thắt chính (Phân bố Verdict):** Trong `126` lần nộp bài được phân tích, bạn có `61 OK` so với `52 WRONG_ANSWER` (cùng `4 RUNTIME_ERROR` và `4 TIME_LIMIT_EXCEEDED`). Gần một nửa số lần nộp kết thúc bằng `WRONG_ANSWER`. Ở ngưỡng `1800–2100` (Div. 2 D/E và Div. 1 A/B), `WRONG_ANSWER` gần như luôn bắt nguồn từ **cảm tính tham lam chưa được chứng minh, bỏ sót trường hợp biên của điều kiện cần, hàm so sánh vi phạm tính bắc cầu, hoặc các trường hợp góc trong kiến thiết chưa được kiểm thử** (`n = 1, 2`, ngoại lệ chẵn lẻ, tràn số).
- **Các tag cốt lõi còn ít luyện tập có giao thoa mạnh với Ad-Hoc:** `bitmasks` (2 bài, rating cao nhất `1500`), `dsu` (2 bài, cao nhất `1800`), `implementation` (3 bài, cao nhất `1000`, kèm 1 bài chưa AC là `796A`), `strings` (3 bài, cao nhất `1800`), và `graphs` (5 bài).

### 1.2 Vì Sao Cần Lộ Trình 100 Bài Ad-Hoc Codeforces + Luogu (`>= 1600`)?

"Ad-hoc" ở mức rating `>= 1600` không phải là đoán mò vô cấu trúc. Như đã được hệ thống hóa trong OI Wiki và Tuyển tập luận văn Đội tuyển Quốc gia Trung Quốc (国家集训队论文), các bài toán ad-hoc rating cao được xây dựng từ một bộ công cụ hữu hạn, hoàn toàn có thể học bài bản gồm các **nguyên thủy cấu trúc**: bất biến, đơn biến, phân hoạch Dirichlet, phân rã cạnh ngược trên cây DFS, sắp xếp đổi chỗ hai phần tử kề, điều chỉnh tham lam hoàn tác, tách độc lập theo bit, và quy giản lý thuyết trò chơi tổ hợp.

Việc kết hợp **60 bài Codeforces (`>= 1600`)** với **40 bài Luogu (`>= 普及+/提高`, NOIP / CSP-S / Tuyển chọn Tỉnh / NOI)** tạo ra hai trục rèn luyện bổ trợ lẫn nhau:

1. **Codeforces (60 bài):** Rèn tốc độ quan sát dưới áp lực thời gian qua các bài tương tác, đại số bit/XOR, trò chơi chiến lược bắt chước, và kiến thiết gọn gàng — đánh trực diện vào các tag yếu của bạn là `bitmasks`, `dsu`, `strings`, và `graphs`.
2. **Luogu (40 bài):** Xây dựng sự chặt chẽ trong chứng minh hình thức và sức bền cài đặt `C++23` sạch sẽ qua các bài kiến thiết đệ quy nhiều trường hợp (`P7115`, `P8866`), tham lam hoàn tác với danh sách liên kết (`P1484`, `P1792`, `P3620`), chứng minh đổi chỗ đảm bảo thứ tự yếu nghiêm ngặt (`P1080`, `P2123`), duyệt đồ thị một chu trình (`P5022`, `P5049`), và quy giản Sprague-Grundy / Staircase / Anti-Nim (`P2575`, `P4279`, `P5363`).

### 1.3 Nhịp Độ Thực Thi Khuyến Nghị Trong 12 Tuần

| Giai đoạn | Tuần | Bậc mục tiêu | Khối lượng | Mục tiêu chính |
| --- | --- | --- | --- | --- |
| Giai đoạn 1: Kỷ luật Chứng minh & Cài đặt | Tuần 1–3 | Bậc 1 Nền tảng (`1600–1799` / `普及+/提高`) | 25 bài | Xóa bỏ thói quen WA: viết chứng minh 3 dòng và chạy stress-test trên test nhỏ trước khi nộp. |
| Giai đoạn 2: Cốt lõi Candidate Master | Tuần 4–8 | Bậc 2 Dải mục tiêu cốt lõi (`1800–2099` / `提高+/省选−`) | 45 bài | Làm chủ cả 8 dạng bài nằm trọn trong dải luyện tập `1800–2000` của bạn. |
| Giai đoạn 3: Bứt phá Master | Tuần 9–11 | Bậc 3 Nâng cao (`2100–2499` / `省选/NOI−`) | 25 bài | Kết hợp quy giản ad-hoc với cây DFS, DSU, đại số bit, và heap hoàn tác. |
| Giai đoạn 4: Tổng hợp Olympic | Tuần 12 | Bậc 4 Thử thách Olympic (`2500+` / `NOI/NOI+/CTSC`) | 5 bài | Chứng minh kiến thiết và lý thuyết trò chơi nhiều tầng sâu (`CF 1368E`, `CF 1515F`, `P7078`). |

---

## 2. Trực Giác Từng Bước (Quy Trình Giải Ad-Hoc Theo Lối Gợi Ý Trước)

Trước khi viết dòng mã `C++23` đầu tiên, hãy đưa mọi bài ad-hoc `>= 1600` đi qua vòng lặp khám phá năm bước được tổng hợp từ OI Wiki ([构造](https://oi-wiki.org/basic/constructive/), [贪心](https://oi-wiki.org/basic/greedy/)) và các luận văn Đội tuyển Quốc gia Trung Quốc (方奇 2002, 蒋凌宇 2021, 邓明扬 2021):

1. **Thăm dò trường hợp nhỏ & biên cực trị:** Tự giải tay $`n \in \{1, 2, 3, 4\}`$ và các đầu vào cực trị (mọi phần tử bằng nhau, đơn điệu ngặt, đồ thị sao, đồ thị đầy đủ). Tự hỏi: *Khi nào bài toán vô nghiệm?* Các điều kiện cần gần như luôn làm lộ ra bất biến ẩn.
2. **Săn tìm bất biến hoặc đơn biến:** Theo dõi đại lượng *không đổi* (tính chẵn lẻ, tổng modulo $`k`$, đa tập các cặp đầu mút, tổng XOR, số thành phần liên thông) hoặc đại lượng biến thiên đơn điệu ngặt (hàm thế năng $`\Phi(S)`$, số phần tử khác 0 đang hoạt động, bậc còn lại).
3. **Nén & Tái biểu diễn cấu trúc:** Chuyển thao tác thành cạnh đồ thị, phân hoạch hai phía, dịch mảng cộng dồn, mảng hiệu, hoặc các mặt phẳng bit độc lập. Loại bỏ trạng thái dư thừa (周源 2005).
4. **Kiểm tra điều chỉnh cục bộ / hoàn tác:** Nếu một lựa chọn tham lam có vẻ đúng gần như mọi lúc, hãy hỏi: *Hoán đổi hai phần tử kề nhau có làm hàm mục tiêu tệ đi không?* Nếu một lựa chọn tham lam có thể tự bẫy mình về sau, hãy hỏi: *Liệu có thể đẩy một "lượng bù hoàn tác" vào hàng đợi ưu tiên để đảo ngược nó sau này không?*
5. **Khép kín điều kiện cần thành điều kiện đủ:** Khi đã có một điều kiện cần đẹp (ví dụ $`\sum a_i \ge (n-1)x`$ trong `CF 1515F`), hãy thử chứng minh bằng quy nạp hoặc kiến thiết trực tiếp rằng chính điều kiện đó đã đủ.

### Phân Tích Mẫu Theo Lối Gợi Ý Trước (3 Dạng Bài Cốt Lõi)

#### Ví dụ A: Nguyên Lý Dirichlet + Quy Nạp Ngược — [CF 1994D (Funny Game)](https://codeforces.com/problemset/problem/1994/D) (`1900`, `constructive`, `dsu`, `number theory`)

- **Gợi ý 1 (Chiều thời gian):** Ở thao tác $`x`$ (từ `1` đến $`n-1`$), bạn phải nối hai thành phần liên thông phân biệt bằng một cạnh có hai đầu mút thỏa mãn $`x \mid |a_u - a_v|`$. Tại sao đi *xuôi* từ $`x = 1`$ lại nguy hiểm, còn đi *ngược* từ $`x = n-1`$ về `1` lại gọn gàng hơn nhiều?
- **Gợi ý 2 (Đếm thành phần liên thông so với số dư):** Giả sử bạn xử lý các thao tác theo thứ tự ngược: $`x = n-1, n-2, \dots, 1`$. Tại bước $`x`$, sau khi đã thêm $`(n - 1) - x`$ cạnh, còn lại đúng bao nhiêu thành phần liên thông?
- **Gợi ý 3 (Khép kín bằng Dirichlet):** Hiện có đúng $`x + 1`$ thành phần liên thông nhưng chỉ có $`x`$ số dư khả dĩ theo modulo $`x`$. Chọn một đỉnh đại diện từ mỗi thành phần. Theo nguyên lý Dirichlet, tồn tại ít nhất hai đại diện $`u, v`$ thỏa mãn $`a_u \equiv a_v \pmod x`$. Gộp hai thành phần của chúng bằng DSU và ghi nhận cạnh $`(u, v)`$ cho thao tác $`x`$.
- **Cơ chế đầy đủ:** Mọi đầu vào **luôn** có nghiệm (`YES`). Chạy ngược từ $`x = n-1`$ về `1` với mảng xô kích thước $`x`$ và DSU tốn thời gian $`O(n^2)`$ (với $`n \le 2000`$), hoàn toàn không cần quay lui.

#### Ví dụ B: Tham Lam Hoàn Tác Không Kề Nhau — [Luogu P1484 (种树)](https://www.luogu.com.cn/problem/P1484) (`提高+/省选−`, ~2000, `反悔贪心`, `链表`, `堆`)

- **Gợi ý 1 (Vì sao tham lam ngây thơ sai):** Bạn cần chọn tối đa $`k`$ phần tử không kề nhau từ mảng $`a_1, \dots, a_n`$ sao cho tổng lớn nhất. Với `[9, 10, 9]` và $`k = 2`$, tham lam ngây thơ chọn `10` trước và khóa cả hai số `9`, chỉ đạt `10` thay vì `18`.
- **Gợi ý 2 (Lựa chọn nhị phân quanh cực đại):** Gọi $`i`$ là phần tử lớn nhất hiện tại. Trong một nghiệm tối ưu kích thước $`k`$, hoặc $`i`$ được chọn (khóa $`l_i`$ và $`r_i`$), hoặc $`i`$ *không* được chọn và *cả hai* láng giềng $`l_i, r_i`$ đều được chọn thay thế. Tại sao một nghiệm tối ưu không thể chỉ chọn đúng một trong hai phần tử $`\{l_i, r_i\}`$ mà bỏ qua $`i`$? Bởi vì thay phần tử kề duy nhất đó bằng $`i`$ luôn làm tổng tốt hơn hoặc giữ nguyên!
- **Gợi ý 3 (Phép biến đổi hoàn tác):** Sau khi tham lam lấy $`a_i`$, xóa $`l_i`$ và $`r_i`$ khỏi danh sách liên kết đôi và thay $`i`$ bằng một "nút hoàn tác" gộp có giá trị $`a_{l_i} + a_{r_i} - a_i`$. Việc chọn nút hoàn tác này ở một bước sau sẽ tăng tổng số phần tử đã chọn thêm `+1` và làm tổng thay đổi đúng bằng $`a_{l_i} + a_{r_i} - a_i`$, hoàn toàn tương đương về mặt đại số với việc *bỏ chọn* $`i`$ và *chọn* cả $`l_i`$ lẫn $`r_i`$.
- **Cơ chế đầy đủ:** Duy trì mọi nút đang hoạt động trong max-heap kết hợp danh sách liên kết đôi có hai nút canh biên mang giá trị $`-\infty`$ (để các phần tử biên không thể "hoàn tác" vượt ra ngoài mảng). Lặp tối đa $`k`$ lần, dừng sớm nếu đỉnh heap $`\le 0`$. Độ phức tạp: $`O((n + k) \log n)`$.

#### Ví dụ C: Lưỡng Phân Cấu Trúc Cây DFS — [CF 1364D (Ehab's Last Corollary)](https://codeforces.com/problemset/problem/1364/D) (`2100`, `constructive`, `dfs`, `graphs`)

- **Gợi ý 1 (Dùng cây DFS vô hướng):** Dựng cây DFS gốc tại đỉnh `1`. Trong đồ thị vô hướng, mọi cạnh ngoài cây đều là **cạnh ngược (back-edge)** nối một hậu duệ với một tổ tiên (không bao giờ có cạnh chéo giữa hai cây con độc lập).
- **Gợi ý 2 (Hai trường hợp qua cạnh ngược ngắn nhất):** Xét cạnh ngược $`(u, v)`$ (với $`\mathrm{dep}[u] > \mathrm{dep}[v]`$) tối thiểu hóa độ dài chu trình $`\mathrm{dep}[u] - \mathrm{dep}[v] + 1`$. Nếu độ dài nhỏ nhất này $`\le k`$, bạn lập tức thu được một chu trình đơn hợp lệ có độ dài $`\le k`$.
- **Gợi ý 3 (Điều gì xảy ra nếu mọi chu trình đều dài hơn k?):** Nếu hoàn toàn *không có* cạnh ngược nào, đồ thị là một cây, tức là đồ thị hai phía — lớp màu lớn hơn có kích thước $`\ge \lceil n / 2 \rceil \ge \lceil k / 2 \rceil`$. Còn nếu có cạnh ngược, nhưng chu trình ngắn nhất có độ dài $`> k`$? Hãy lấy chu trình không dây cung độ dài nhỏ nhất $`L > k`$: chọn cách một đỉnh dọc theo chu trình này sẽ tạo ra một tập độc lập có kích thước $`\lfloor L / 2 \rfloor \ge \lceil k / 2 \rceil`$!
- **Cơ chế đầy đủ:** Tìm cạnh ngược có $`\mathrm{dep}[u] - \mathrm{dep}[v]`$ nhỏ nhất (đảm bảo chu trình thu được không có dây cung). Nếu $`\mathrm{dep}[u] - \mathrm{dep}[v] + 1 \le k`$, in ra đường đi trên cây từ $`u`$ tới $`v`$. Ngược lại, nếu có cạnh ngược, lấy các đỉnh cách nhau 2 bước trên chu trình không dây cung ngắn nhất đó; nếu không có cạnh ngược, in ra lớp chẵn/lẻ độ sâu lớn hơn của cây DFS. Tổng thời gian: $`O(n + m)`$.

---

## 3. Lý Thuyết Hình Thức & Chứng Minh (OI Wiki + Luận Văn Đội Tuyển Quốc Gia Trung Quốc)

### 3.1 Quy Giản Từ Điều Kiện Cần Sang Điều Kiện Đủ & Phép Tính Bất Biến

**Nguồn gốc:** 方奇 (2002), 《浅谈必要条件的应用》; 杨旻旻 (2002), 《构造法——解题的最短路径》; [OI Wiki — 构造](https://oi-wiki.org/basic/constructive/).

Gọi $`\mathcal{S}`$ là không gian trạng thái của bài toán và $`T \subseteq \mathcal{S} \times \mathcal{S}`$ là tập các phép biến đổi hợp lệ.

- Một **bất biến (invariant)** là hàm $`I : \mathcal{S} \to X`$ sao cho $`(s, s') \in T \implies I(s) = I(s')`$. Nếu $`I(s_{\text{init}}) \neq I(s_{\text{target}})`$, ta chứng minh được trạng thái đích không thể đạt tới.
- Một **đơn biến / hàm thế năng (monovariant / potential function)** là hàm $`\Phi : \mathcal{S} \to \mathbb{Z}_{\ge 0}`$ sao cho $`(s, s') \in T \implies \Phi(s') < \Phi(s)`$ (hoặc $`\le`$). Đơn biến giảm ngặt chặn trên số bước dừng bởi $`\Phi(s_{\text{init}})`$.

**Định lý 3.1 (Nguyên lý Cần–Đủ, 方奇 2002).**
Trong các bài toán kiến thiết, nếu một vị từ cấu trúc $`P(s)`$ là điều kiện cần để bài toán khả thi và mọi trạng thái thỏa mãn $`P(s)`$ hoặc là trường hợp cơ sở hoặc cho phép một bước chuyển $`s \to s'`$ bảo toàn $`P(s')`$ đồng thời giảm ngặt một đại lượng có thứ tự tốt $`\Phi(s)`$, thì $`P(s)`$ là **điều kiện vừa cần vừa đủ**.

*Ví dụ (`CF 1515F`, Phoenix and Earthquake, `2600`):*
Đặt $`P(G)`$ là điều kiện $`\sum_{v \in V} a_v \ge (|V| - 1) x`$. Tính cần là hiển nhiên vì mỗi lần co trong số $`|V| - 1`$ lần co cạnh đều tiêu tốn $`x`$ nhựa đường. Để chứng minh tính đủ, xét một cây khung bất kỳ $`T`$ của $`G`$ và chọn một lá bất kỳ $`u`$ có cha là $`p`$:
- Nếu $`a_u \ge x`$, co ngay cạnh $`(u, p)`$; cây còn lại có $`|V| - 1`$ đỉnh và tổng nhựa đường $`\sum a_v - x \ge (|V| - 2)x`$.
- Nếu $`a_u < x`$, tạm bỏ lá $`u`$ và hoãn cạnh $`(u, p)`$ xuống *cuối cùng* của chuỗi thao tác co cạnh. Tập $`|V| - 1`$ đỉnh còn lại có tổng nhựa đường $`\sum_{v \neq u} a_v = \sum a_v - a_u > (|V| - 1)x - x = (|V| - 2)x`$. Theo quy nạp, cây còn lại co được thành một siêu đỉnh duy nhất giữ lượng nhựa đường $`\sum_{v \neq u} a_v - (|V| - 2)x`$; hợp nhất siêu đỉnh này với $`u`$ thu được tổng $`\sum a_v - (|V| - 2)x \ge x`$, nên cạnh bị hoãn $`(u, p)`$ chắc chắn thực hiện thành công ở bước cuối.

---

### 3.2 Nguyên Lý Dirichlet & Chọn Lớp Cực Trị

**Nguồn gốc:** 蒋凌宇 (2021), 《信息学竞赛中构造题的常用解题方法》; [OI Wiki — 抽屉原理](https://oi-wiki.org/math/combinatorics/pigeonhole-principle/).

**Định lý 3.2 (Hệ quả Trung Bình / Phân Hoạch Lớp Màu Dirichlet).**
Nếu một tập hữu hạn $`U`$ có tổng trọng số $`W = \sum_{u \in U} w(u)`$ được phân hoạch thành $`k`$ lớp rời nhau $`U_0, U_1, \dots, U_{k-1}`$, thì:

```math
\min_{0 \le c < k} \sum_{u \in U_c} w(u) \le \left\lfloor \frac{W}{k} \right\rfloor \quad \text{and} \quad \max_{0 \le c < k} \sum_{u \in U_c} w(u) \ge \left\lceil \frac{W}{k} \right\rceil
```

*Chứng minh:* Nếu mọi lớp đều có tổng trọng số lớn hơn hẳn $`\lfloor W/k \rfloor`$, thì tổng trên cả $`k`$ lớp sẽ vượt quá $`W`$, mâu thuẫn. Bất đẳng thức đối ngẫu được chứng minh hoàn toàn tương tự. $`\blacksquare`$

*Ứng dụng kinh điển trong bộ 100 bài:*
- **`CF 1450C2` (Errich-Tac-Toe Hard, `2300`):** Phân hoạch các ô lưới thành 3 lớp theo $`(i + j) \bmod 3`$. Mọi bộ ba ô liên tiếp theo hàng ngang hoặc cột dọc đều đi qua đủ cả ba lớp đồng dư. Gọi $`X_c, O_c`$ là số quân `X` và `O` trong lớp $`c`$, với $`\sum_{c=0}^2 (X_c + O_c) = k`$. Xét 3 cặp chi phí lật rời nhau: $`(X_0 + O_1)`$, $`(X_1 + O_2)`$, và $`(X_2 + O_0)`$. Tổng của chúng đúng bằng $`k`$, nên theo Định lý 3.2 tồn tại ít nhất một cặp có thứ tự $`(c_1, c_2)`$ với $`c_1 \neq c_2`$ sao cho $`X_{c_1} + O_{c_2} \le \lfloor k/3 \rfloor`$. Đổi toàn bộ `X` ở lớp $`c_1`$ thành `O` và toàn bộ `O` ở lớp $`c_2`$ thành `X` sẽ phá vỡ mọi bộ ba cùng màu!
- **`CF 1534D` (Lost Tree, `1900`):** Hỏi đỉnh `1` để nhận được $`\mathrm{dist}(1, v)`$ với mọi $`v`$. Phân hoạch $`\{2, \dots, n\}`$ theo tính chẵn lẻ của $`\mathrm{dist}(1, v)`$. Theo Định lý 3.2, lớp chẵn/lẻ nhỏ hơn có kích thước $`\le \lfloor (n-1)/2 \rfloor`$, do đó hỏi toàn bộ đỉnh trong lớp này khôi phục đủ $`n - 1`$ cạnh cây trong tối đa $`1 + \lfloor (n-1)/2 \rfloor \le \lceil n/2 \rceil`$ truy vấn.

---

### 3.3 Phương Pháp Điều Chỉnh (调整法), Đổi Chỗ Phần Tử Kề & Thứ Tự Yếu Nghiêm Ngặt

**Nguồn gốc:** 邓明扬 (2021), 《一类调整算法在信息学竞赛中的应用》; [OI Wiki — 贪心](https://oi-wiki.org/basic/greedy/).

#### A. Đổi Chỗ Phần Tử Kề & Sự Phá Vỡ Thứ Tự Yếu Nghiêm Ngặt (`P1080` so với `P2123`)

Trong `Luogu P1080` (国王游戏), đặt đại thần $`i`$ ngay trước $`j`$ với tích tiền tố $`P = \prod_{t < i} a_t`$ cho phần thưởng cực đại cục bộ là $`\max(P / b_i, P a_i / b_j)`$. So sánh với việc đặt $`j`$ trước $`i`$:

```math
\max\left(\frac{P}{b_i}, \frac{P a_i}{b_j}\right) \le \max\left(\frac{P}{b_j}, \frac{P a_j}{b_i}\right) \iff \max(b_j, a_i b_i) \le \max(b_i, a_j b_j) \iff a_i b_i \le a_j b_j
```

Ở đây, khóa $`f(i) = a_i b_i`$ ánh xạ mỗi phần tử sang một số thực có thứ tự toàn phần, tự động thỏa mãn thứ tự yếu nghiêm ngặt.

Tuy nhiên, trong **`Luogu P2123` (皇后游戏)**, công thức truy hồi $`c_i = \max(c_{i-1}, \sum_{t \le i} a_t) + b_i`$ dẫn tới điều kiện đổi chỗ kề nhau:

```math
\min(a_i, b_j) < \min(a_j, b_i)
```

**Cạm bẫy chí mạng (Vi phạm thứ tự yếu nghiêm ngặt):** Định nghĩa $`i \prec j \iff \min(a_i, b_j) < \min(a_j, b_i)`$, và quan hệ không so sánh được $`i \sim j \iff \min(a_i, b_j) = \min(a_j, b_i)`$. Xét ba cặp: $`X = (2, 5)`$, $`Y = (1, 1)`$, $`Z = (5, 2)`$:
- $`\min(2, 1) = 1 = \min(1, 5)`$, nên $`X \sim Y`$.
- $`\min(1, 2) = 1 = \min(5, 1)`$, nên $`Y \sim Z`$.
- Thế nhưng $`\min(2, 2) = 2 < 5 = \min(5, 5)`$, nên $`X \prec Z`$!

Quan hệ không so sánh được $`\sim`$ **không có tính bắc cầu**, vi phạm yêu cầu `Compare` của C++ đối với `std::sort` và gây ra **Hành vi Không Xác Định (UB) / `WRONG_ANSWER`**!

**Cách giải quyết (Định lý 3.3, Phân Hoạch 3 Nhóm Kiểu Johnson):** Phân hoạch mọi phần tử theo $`d_i = \mathrm{sgn}(a_i - b_i) \in \{-1, 0, +1\}`$:
1. Nhóm $`d_i = -1`$ ($`a_i < b_i`$): sắp xếp tăng dần theo $`a_i`$.
2. Nhóm $`d_i = 0`$ ($`a_i = b_i`$): thứ tự tùy ý.
3. Nhóm $`d_i = +1`$ ($`a_i > b_i`$): sắp xếp giảm dần theo $`b_i`$.

*Chứng minh:* Mọi cặp phần tử kề nhau trong thứ tự toàn phần này đều thỏa mãn $`\min(a_i, b_j) \le \min(a_j, b_i)`$, và vì hàm so sánh chỉ là so sánh từ điển trên một bộ khóa tất định $`(d_i, \text{key}_i)`$, nó đảm bảo tuyệt đối thứ tự yếu nghiêm ngặt. $`\blacksquare`$

#### B. Tham Lam Hoàn Tác Qua Đường Tăng Luân Phiên (`P1484`, `P1792`, `P3620`)

**Định lý 3.4 (Tính Đúng Đắn Của Tham Lam Hoàn Tác Không Kề Nhau, 邓明扬 2021).**
Gọi $`S_t`$ là một tập độc lập tối ưu kích thước $`t`$ trên đồ thị đường thẳng (hoặc chu trình) có trọng số đỉnh $`a_1, \dots, a_n`$. Khi đó tồn tại một tập độc lập tối ưu $`S_{t+1}`$ kích thước $`t+1`$ sao cho hiệu đối xứng $`S_t \triangle S_{t+1}`$ là đúng một đường đi luân phiên độ dài lẻ bắt đầu và kết thúc tại các đỉnh nằm ngoài $`S_t`$.

*Phác thảo chứng minh:* Xét đồ thị hai phía tạo bởi $`S_t \triangle S_{t+1}^*`$ với một nghiệm tối ưu $`S_{t+1}^*`$ bất kỳ. Mọi đỉnh đều có bậc $`\le 2`$, nên các thành phần liên thông là các chu trình luân phiên và các đường đi luân phiên. Vì $`|S_{t+1}^*| = |S_t| + 1`$, tồn tại ít nhất một thành phần là đường đi luân phiên có số đỉnh thuộc $`S_{t+1}^*`$ nhiều hơn $`S_t`$ đúng 1 đỉnh. Mọi thành phần khác buộc phải có độ tăng trọng số ròng bằng `0` (nếu không việc đảo trạng thái thành phần đó sẽ cải thiện $`S_t`$ hoặc $`S_{t+1}^*`$), do đó ta có thể chỉ giữ lại duy nhất đường đi luân phiên có độ tăng lớn nhất đó. Phép co bộ ba $`(l_i, i, r_i)`$ thành một nút duy nhất có trọng số $`v_{\text{regret}} = a_{l_i} + a_{r_i} - a_i`$ bằng quy nạp sẽ nén mọi đường đi luân phiên thành thao tác chọn đúng một đỉnh trong đồ thị thu gọn! $`\blacksquare`$

---

### 3.4 Định Lý Cấu Trúc Cây DFS Cho Đồ Thị Vô Hướng

**Nguồn gốc:** 蒋凌宇 (2021), 《信息学竞赛中构造题的常用解题方法》.

**Định lý 3.5 (Không Tồn Tại Cạnh Chéo Trong Cây DFS Vô Hướng).**
Gọi $`T`$ là một cây khung DFS bất kỳ của đồ thị vô hướng liên thông $`G = (V, E)`$. Với mọi cạnh $`(u, v) \in E \setminus E(T)`$, một đầu mút là tổ tiên của đầu mút kia trong $`T`$.

*Chứng minh:* Không mất tính tổng quát, giả sử $`u`$ được thăm trước $`v`$ trong quá trình DFS. Khi DFS thăm $`u`$, cạnh $`(u, v)`$ được duyệt trước khi lời gọi DFS tại $`u`$ kết thúc. Do đó $`v`$ bắt buộc phải được thăm trước khi $`u`$ thoát khỏi DFS, nghĩa là $`v`$ nằm trong cây con gốc $`u`$ của $`T`$. $`\blacksquare`$

*Hệ quả:*
- Xóa một đỉnh $`u`$ bất kỳ sẽ tách rời các cây con DFS của nó một cách sạch sẽ trừ khi có cạnh ngược nhảy qua $`u`$ (đỉnh khớp, cầu, phân rã đồ thị xương rồng / đồ thị một chu trình).
- Mọi cạnh ngược có khoảng cách độ sâu nhỏ nhất $`(u, v)`$ xác định một **chu trình đơn không dây cung** có độ dài $`\mathrm{dep}[u] - \mathrm{dep}[v] + 1`$, là chìa khóa của `CF 1364D` và `CF 1817B`.

---

### 3.5 Lý Thuyết Trò Chơi Tổ Hợp: Anti-Nim (Định Lý SJ) & Staircase Nim

**Nguồn gốc:** 贾志豪 (2009), 《组合游戏略述——浅谈SG游戏的若干拓展及变形》; [OI Wiki — 博弈论简介](https://oi-wiki.org/math/game-theory/).

#### A. Anti-Nim / Định Lý SJ (`Luogu P4279`)

Trong **Anti-Nim** (Misère Nim), người bốc viên sỏi *cuối cùng* là người **thua**.

**Định lý 3.6 (Định Lý Anti-Nim Bouton–Jia, 贾志豪 2009).**
Cho các đống sỏi $`a_1, \dots, a_n`$, người đi trước thắng khi cả hai chơi tối ưu khi và chỉ khi:

```math
\left(\bigoplus_{i=1}^n a_i \neq 0 \land \max_i a_i > 1\right) \lor \left(\bigoplus_{i=1}^n a_i = 0 \land \max_i a_i \le 1\right)
```

*Chứng minh:* Đặt $`S = \bigoplus_{i=1}^n a_i`$ và $`M = \max_i a_i`$.
1. **Trường hợp** $`M \le 1`$ **(mọi đống có kích thước 0 hoặc 1):** Mỗi nước đi loại bỏ đúng một đống kích thước 1. Người đi trước thắng khi và chỉ khi số đống kích thước 1 là **chẵn**, tức $`S = 0`$.
2. **Trường hợp** $`M > 1`$ **và** $`S = 0`$ **(trạng thái thua):** Có ít nhất hai đống kích thước $`> 1`$ (nếu chỉ có duy nhất một đống $`> 1`$ thì không thể triệt tiêu XOR bởi các đống kích thước 1). Mọi nước đi đều đổi $`S`$ thành $`S' \neq 0`$ và vẫn để lại ít nhất một đống $`> 1`$, buộc phải rơi vào trạng thái thắng của đối thủ.
3. **Trường hợp** $`M > 1`$ **và** $`S \neq 0`$ **(trạng thái thắng):**
   - Nếu có ít nhất hai đống kích thước $`> 1`$, thực hiện nước đi Nim chuẩn để đưa về $`S' = 0`$; vẫn còn ít nhất một đống $`> 1`$, dồn đối thủ vào Trường hợp 2.
   - Nếu có *đúng một* đống kích thước $`> 1`$, giảm đống đó về `0` hoặc `1` sao cho còn lại số **lẻ** các đống kích thước 1 (ép về $`S' = 1`$ với $`M' \le 1`$, là trạng thái thua ở Trường hợp 1). $`\blacksquare`$

#### B. Staircase Nim (`Luogu P2575`, `Luogu P5363`)

Trong **Staircase Nim**, các viên sỏi nằm trên các bậc thang $`1, 2, \dots, m`$; mỗi nước đi chuyển $`k \ge 1`$ viên sỏi từ bậc $`i`$ xuống bậc $`i - 1`$ (sỏi rơi xuống bậc `0` bị loại khỏi trò chơi).

**Định lý 3.7 (Sự Tương Đương Của Staircase Nim).**
Staircase Nim tương đương với trò chơi Nim chuẩn chơi **duy nhất trên các bậc chỉ số lẻ** $`a_1, a_3, a_5, \dots`$: người đi trước thắng khi và chỉ khi $`\bigoplus_{i \text{ odd}} a_i \neq 0`$.

*Chứng minh:* Nếu người chơi hiện tại đứng trước $`\bigoplus_{i \text{ odd}} a_i \neq 0`$, họ thực hiện một nước đi Nim thắng trên một bậc lẻ $`2j+1`$, đẩy sỏi xuống bậc chẵn $`2j`$. Bất cứ khi nào đối thủ đẩy $`k`$ viên sỏi từ bậc chẵn $`2j`$ xuống bậc lẻ $`2j-1`$, người thắng lập tức bắt chước bằng cách đẩy đúng $`k`$ viên sỏi đó từ $`2j-1`$ xuống $`2j-2`$, khôi phục tổng XOR các bậc lẻ về `0` trong khi giảm ngặt tổng thế năng $`\sum i \cdot a_i`$. $`\blacksquare`$

---

### 3.6 Nén Trạng Thái & Thế Năng Khấu Hao (`CF 1707B`, `P7323`)

**Nguồn gốc:** 周源 (2005), 《压去冗余缩得精华——浅谈信息学竞赛中的“压缩法”》; [OI Wiki — 模拟](https://oi-wiki.org/basic/simulate/).

Trong `CF 1707B` (Difference Array, `1900`), việc lặp lại thao tác thay mảng đã sắp xếp $`a`$ bằng các hiệu kề $`a_{i+1} - a_i`$ rồi sắp xếp lại tốn $`O(n^2 \log n)`$ nếu làm ngây thơ. Nén toàn bộ các số 0 ở đầu thành một biến đếm nguyên duy nhất `zero_cnt` giảm tổng thời gian xuống $`O(n \log n + V \log V)`$ với $`V = \max a_i`$:

*Chứng minh khấu hao:* Gọi $`S_t`$ là tổng các phần tử sau $`t`$ bước, và $`k_t`$ là số phần tử dương. Sau một bước, mọi hiệu khác 0 đều triệt tiêu dạng lồng nhau (telescoping), nên $`S_{t+1} = \max(a^{(t)}) - \min(a^{(t)}) \le \max(a^{(t)})`$. Hơn nữa, nếu tồn tại $`k_t`$ phần tử dương, thì ít nhất $`k_t - 1`$ cặp kề nhau có hiệu không âm với tổng $`\le S_t`$, và phép sắp xếp đảm bảo sau bước 1 ta có $`S_1 \le V`$. Tại mọi bước $`t \ge 1`$, $`k_{t+1} \le k_t`$ và mỗi cặp giá trị trùng nhau sinh ra một số `0` được nén bỏ ngay lập tức; tổng kích thước hoạt động $`\sum_{t \ge 1} k_t`$ bị chặn bởi $`O(n + V)`$ vì ở mỗi bước hoặc $`S_t`$ giảm đi hoặc $`k_t`$ sụp xuống $`\le S_t`$.

---

## 4. Biến Thể, Mở Rộng & Tối Ưu Hằng Số

1. **Tham lam hoàn tác trên đường thẳng so với trên vòng tròn (`P1484` vs. `P1792` vs. `P3620`):**
   - Trên **đường thẳng** (`P1484` tìm tổng lớn nhất, `P3620` tìm tổng nhỏ nhất), gắn hai nút canh biên `0` và `n+1` mang giá trị $`-\infty`$ (với bài toán cực đại) hoặc $`+\infty`$ (với bài toán cực tiểu) để khi gộp một nút biên, hệ thống tự động cấm việc chọn láng giềng không tồn tại bên ngoài mảng.
   - Trên **vòng tròn** (`P1792`), nối `nxt[n] = 1` và `prv[1] = n` không dùng nút canh biên; điều kiện khả thi là $`2m \le n`$.
2. **Tách độc lập theo bit so với Quy giản đồ thị trên $`\mathbb{F}_2`$ (`CF 1466F`, `CF 1615D`, `CF 1715D`, `CF 1874B`):**
   - Bất cứ khi nào phép toán hoặc ràng buộc không tạo nhớ giữa các bit (`AND`, `OR`, `XOR`), hãy tách thành $`30`$ bài toán 1-bit độc lập (`CF 1715D`, `CF 1416C`).
   - Bất cứ khi nào các vector nhị phân trong $`\mathbb{F}_2^m`$ có trọng số Hamming $`\le 2`$ (`CF 1466F`), **đừng** chạy khử Gauss $`O(m^3 / w)`$: hãy mô hình hóa vector trọng số 2 dạng $`e_u \oplus e_v`$ thành cạnh $`(u, v)`$ và vector trọng số 1 dạng $`e_u`$ thành cạnh $`(0, u)`$ nối tới đỉnh giả `0`. Độc lập tuyến tính khi đó tương đương với tính không có chu trình trong rừng DSU với thời gian $`O((n + m) \alpha(m))`$!
3. **Nâng cấp đồ thị một chu trình (基环树) từ $`O(n^2)`$ lên $`O(n \log n)`$ (`P5022` lên `P5049`):**
   - Trong `P5022` ($`n \le 5000`$), thử xóa từng cạnh trên chu trình rồi chạy DFS theo danh sách kề đã sắp xếp tốn $`O(n^2)`$.
   - Trong `P5049` ($`n \le 5 \times 10^5`$), chỉ cần duyệt chu trình một lần: tại một đỉnh chu trình $`u`$ có láng giềng chu trình chưa thăm kế tiếp là $`v`$, bạn được phép quay lui *tối đa một lần* (bỏ qua cạnh $`(u, v)`$) khi và chỉ khi $`u`$ không còn đỉnh con chưa thăm nào sau $`v`$ và $`v`$ lớn hơn hẳn nhánh chưa thăm kế tiếp của tổ tiên gần nhất.
4. **Băm cấu trúc ngẫu nhiên hóa (`P8819` 星战):**
   - Kiểm tra xem mọi đỉnh có bậc ra bằng `1` dưới các thao tác bật/tắt nhóm cạnh được quy về kiểm tra $`\sum_{v=1}^n \mathrm{outdeg}(v) \cdot w_v = \sum_{v=1}^n w_v`$ với các trọng số 64-bit ngẫu nhiên $`w_v`$ sinh bởi `std::mt19937_64`. Duy trì tổng trọng số cạnh vào hiện tại của từng đỉnh trong $`O(1)`$ mỗi truy vấn; xác suất đụng độ $`\le 2^{-64}`$.
5. **Ngân sách truy vấn tương tác & Phòng thủ trình chấm thích nghi (`CF 1503B`, `CF 1370F2`, `CF 1815B`):**
   - Luôn đẩy bộ đệm bằng `'\n' << std::flush` (tránh dùng `std::endl` trong vòng lặp dày, dù truy vấn tương tác thường ít) và đọc ngay phản hồi của trình chấm.
   - Trước trình chấm thích nghi (`CF 1503B`), không bao giờ cố định trước một cấu hình đích cụ thể; thay vào đó hãy duy trì một **bất biến toàn cục** (ví dụ hai lớp màu chẵn lẻ trên bàn cờ) luôn đúng bất chấp mọi phản hồi hợp lệ của đối thủ.
6. **Rào chắn tối ưu hằng số `C++23`:**
   - Dùng `<bit>` (`std::popcount`, `std::bit_width`, `std::countr_zero`) thay cho vòng lặp bit thủ công.
   - Không bao giờ dùng `std::unordered_map<int, ...>` mặc định trên Codeforces (rất dễ dính test anti-hash gây `TIME_LIMIT_EXCEEDED`); hãy dùng `std::sort` + nén tọa độ, mảng phẳng, hoặc hàm băm tùy biến `splitmix64`.
   - Cấp phát trước vector (`reserve`) và dùng danh sách kề phẳng CSR/vector để tối ưu bộ nhớ đệm (cache-friendly).

---

## 5. Cài Đặt Tham Khảo Chuẩn Mực (`C++23`) & Rào Chắn Tránh Lỗi

Bộ công cụ `C++23` tự đầy đủ dưới đây cài đặt bốn mô-đun sẵn sàng thi đấu, bao phủ các dạng bài cốt lõi của lộ trình 100 bài:
1. **Mô-đun Tham Lam Hoàn Tác Không Kề Nhau** (`Luogu P1484` / `P1792` / `P3620`)
2. **Mô-đun Lập Lịch Đổi Chỗ Đảm Bảo Thứ Tự Yếu Nghiêm Ngặt** (`Luogu P2123` Queen's Game)
3. **Mô-đun Kiến Thiết Dirichlet + DSU Ngược** (`CF 1994D` Funny Game)
4. **Mô-đun Lưỡng Phân Chu Trình / Tập Độc Lập Cây DFS** (`CF 1364D` Ehab's Last Corollary)

```cpp
#include <algorithm>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <limits>
#include <numeric>
#include <queue>
#include <ranges>
#include <utility>
#include <vector>

using i64 = std::int64_t;

// -----------------------------------------------------------------------------
// Mô-đun 1: Tham lam hoàn tác không kề nhau (Danh sách liên kết đôi + Max-Heap)
// Giải Luogu P1484 (tổng lớn nhất <= k phần tử không kề nhau) trong O((n+k) log n).
// -----------------------------------------------------------------------------
i64 solve_regret_non_adjacent(const std::vector<i64>& a, int k) {
    const int n = static_cast<int>(a.size());
    if (n == 0 || k <= 0) return 0;

    constexpr i64 NEG_INF = std::numeric_limits<i64>::min() / 4;
    // Đánh chỉ số từ 1 với hai nút canh biên tại 0 và n + 1
    std::vector<i64> val(n + 2, NEG_INF);
    std::vector<int> prv(n + 2, 0), nxt(n + 2, 0);
    std::vector<bool> dead(n + 2, false);

    using Node = std::pair<i64, int>;
    std::priority_queue<Node> pq;

    for (int i = 1; i <= n; ++i) {
        val[i] = a[i - 1];
        prv[i] = i - 1;
        nxt[i] = i + 1;
        pq.emplace(val[i], i);
    }
    nxt[0] = 1;
    prv[n + 1] = n;
    dead[0] = dead[n + 1] = true;  // Các nút canh biên không bao giờ được chọn trực tiếp

    i64 total = 0;
    for (int step = 0; step < k; ++step) {
        while (!pq.empty() && dead[pq.top().second]) {
            pq.pop();
        }
        if (pq.empty() || pq.top().first <= 0) break;

        auto [best, u] = pq.top();
        pq.pop();
        total += best;

        int L = prv[u];
        int R = nxt[u];

        // Thay (L, u, R) bằng nút hoàn tác duy nhất u có giá trị val[L] + val[R] - val[u]
        val[u] = val[L] + val[R] - val[u];
        dead[L] = true;
        dead[R] = true;

        int LL = prv[L];
        int RR = nxt[R];
        prv[u] = LL;
        nxt[u] = RR;
        if (LL >= 0) nxt[LL] = u;
        if (RR <= n + 1) prv[RR] = u;

        pq.emplace(val[u], u);
    }
    return total;
}

// -----------------------------------------------------------------------------
// Mô-đun 2: Hàm so sánh đổi chỗ đảm bảo thứ tự yếu nghiêm ngặt (Luogu P2123)
// Phân hoạch theo sgn(a - b) thuộc {-1, 0, +1} để tránh UB không bắc cầu khi sort.
// -----------------------------------------------------------------------------
struct Minister {
    i64 a;
    i64 b;
};

i64 solve_queens_game(std::vector<Minister> m) {
    auto group = [](const Minister& x) -> int {
        if (x.a < x.b) return -1;
        if (x.a == x.b) return 0;
        return 1;
    };

    std::ranges::sort(m, [&](const Minister& x, const Minister& y) {
        int gx = group(x), gy = group(y);
        if (gx != gy) return gx < gy;
        if (gx == -1) return x.a < y.a;   // a < b: sắp xếp tăng dần theo a
        if (gx == 1) return x.b > y.b;    // a > b: sắp xếp giảm dần theo b
        return false;                     // a == b: tương đương (thứ tự yếu nghiêm ngặt!)
    });

    i64 pref_a = 0;
    i64 cur_c = 0;
    for (const auto& [a, b] : m) {
        pref_a += a;
        cur_c = std::max(cur_c, pref_a) + b;
    }
    return cur_c;
}

// -----------------------------------------------------------------------------
// Mô-đun 3: Kiến thiết Dirichlet + DSU ngược (CF 1994D Funny Game)
// Nối n đỉnh theo các bước x = n-1 về 1 sao cho x | |a[u] - a[v]|.
// -----------------------------------------------------------------------------
struct DSU {
    std::vector<int> p, sz;
    explicit DSU(int n) : p(n), sz(n, 1) { std::iota(p.begin(), p.end(), 0); }
    int find(int x) { return p[x] == x ? x : p[x] = find(p[x]); }
    bool unite(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return false;
        if (sz[a] < sz[b]) std::swap(a, b);
        p[b] = a;
        sz[a] += sz[b];
        return true;
    }
};

std::vector<std::pair<int, int>> solve_funny_game(const std::vector<int>& a) {
    const int n = static_cast<int>(a.size());
    DSU dsu(n);
    std::vector<std::pair<int, int>> edges(n - 1);

    for (int x = n - 1; x >= 1; --x) {
        std::vector<int> bucket(x, -1);
        bool merged = false;
        for (int i = 0; i < n; ++i) {
            if (dsu.find(i) != i) continue;  // Lấy đúng một đại diện mỗi thành phần
            int r = ((a[i] % x) + x) % x;
            if (bucket[r] != -1) {
                int u = bucket[r];
                int v = i;
                dsu.unite(u, v);
                edges[x - 1] = {u + 1, v + 1};  // Đánh chỉ số từ 1
                merged = true;
                break;
            }
            bucket[r] = i;
        }
        assert(merged);  // Đảm bảo bởi nguyên lý Dirichlet (x+1 thành phần, x xô)
    }
    return edges;
}

// -----------------------------------------------------------------------------
// Mô-đun 4: Lưỡng phân Chu trình / Tập độc lập trên Cây DFS (CF 1364D)
// Trả về {loại, danh sách đỉnh}: loại 2 = chu trình <= k; loại 1 = tập độc lập >= ceil(k/2).
// -----------------------------------------------------------------------------
std::pair<int, std::vector<int>> solve_dfs_dichotomy(
    int n, int k, const std::vector<std::pair<int, int>>& edge_list) {
    std::vector<std::vector<int>> adj(n + 1);
    for (auto [u, v] : edge_list) {
        adj[u].push_back(v);
        adj[v].push_back(u);
    }

    std::vector<int> dep(n + 1, 0), parent(n + 1, 0);
    int best_u = -1, best_v = -1, best_len = n + 5;

    auto dfs = [&](auto&& self, int u, int p) -> void {
        parent[u] = p;
        dep[u] = dep[p] + 1;
        for (int v : adj[u]) {
            if (v == p) continue;
            if (dep[v] == 0) {
                self(self, v, u);
            } else if (dep[v] < dep[u]) {
                int cyc_len = dep[u] - dep[v] + 1;
                if (cyc_len < best_len) {
                    best_len = cyc_len;
                    best_u = u;
                    best_v = v;
                }
            }
        }
    };

    dfs(dfs, 1, 0);

    const int need = (k + 1) / 2;
    if (best_u != -1) {
        std::vector<int> cyc;
        for (int cur = best_u; cur != best_v; cur = parent[cur]) {
            cyc.push_back(cur);
        }
        cyc.push_back(best_v);

        if (static_cast<int>(cyc.size()) <= k) {
            return {2, cyc};
        }
        // Chu trình cạnh ngược ngắn nhất không có dây cung và có độ dài > k:
        // chọn cách một đỉnh cho ta tập độc lập kích thước >= ceil(k/2).
        std::vector<int> indep;
        indep.reserve(need);
        for (int i = 0; i < static_cast<int>(cyc.size()) &&
                        static_cast<int>(indep.size()) < need;
             i += 2) {
            indep.push_back(cyc[i]);
        }
        return {1, indep};
    }

    // Không có cạnh ngược -> đồ thị là cây -> tô 2 màu theo tính chẵn lẻ độ sâu.
    std::vector<int> parity[2];
    for (int i = 1; i <= n; ++i) {
        parity[dep[i] & 1].push_back(i);
    }
    auto& larger = (parity[0].size() >= parity[1].size()) ? parity[0] : parity[1];
    larger.resize(need);
    return {1, larger};
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    // Tự kiểm thử 1: Tham lam hoàn tác (bẫy kinh điển [9, 10, 9], k = 2 -> 18)
    assert(solve_regret_non_adjacent({9, 10, 9}, 2) == 18);
    assert(solve_regret_non_adjacent({-5, -2, -1}, 2) == 0);
    assert(solve_regret_non_adjacent({3, 5, 1, 2, 1}, 2) == 7);

    // Tự kiểm thử 2: Thứ tự yếu nghiêm ngặt cho Queen's Game
    assert(solve_queens_game({{1, 2}, {2, 2}}) == 5);
    assert(solve_queens_game({{2, 5}, {1, 1}, {5, 2}}) == 10);

    // Tự kiểm thử 3: CF 1994D Funny Game (kiểm tra tính chia hết & cây khung)
    {
        std::vector<int> a = {7, 3, 12, 5, 9};
        auto edges = solve_funny_game(a);
        assert(edges.size() == a.size() - 1);
        DSU check(static_cast<int>(a.size()));
        for (int x = 1; x < static_cast<int>(a.size()); ++x) {
            auto [u, v] = edges[x - 1];
            assert(std::abs(a[u - 1] - a[v - 1]) % x == 0);
            assert(check.unite(u - 1, v - 1));
        }
    }

    // Tự kiểm thử 4: CF 1364D Lưỡng phân Cây DFS (chu trình 4 đỉnh với k = 3 -> tập độc lập 2 đỉnh)
    {
        auto [tp, res] = solve_dfs_dichotomy(4, 3, {{1, 2}, {2, 3}, {3, 4}, {4, 1}});
        assert(tp == 1 && res.size() == 2);
        auto [tp2, res2] = solve_dfs_dichotomy(4, 4, {{1, 2}, {2, 3}, {3, 4}, {4, 1}});
        assert(tp2 == 2 && res2.size() == 4);
    }

    std::cout << "All 4 C++23 ad-hoc engines passed deterministic self-tests.\n";
    return 0;
}
```

### Rào Chắn Tránh Lỗi Thiết Kế Riêng Theo Lịch Sử Verdict Của `Raiden_Shougun`

Vì `WRONG_ANSWER` (`52`) chiếm áp đảo trong các lần nộp không AC của bạn (`85%` tổng số lỗi), hãy áp dụng nghiêm ngặt năm rào chắn sau cho mọi bài trong lộ trình 100 bài:

1. **Kiểm tra Thứ Tự Yếu Nghiêm Ngặt (`WA` / `RE`):** Tuyệt đối không truyền hàm so sánh đổi chỗ không bắc cầu (như `min(a.x, b.y) < min(b.x, a.y)`) vào `std::sort`. Luôn xác minh `comp(x, x) == false` và quan hệ tương đương có tính bắc cầu (phân hoạch thành các nhóm đơn điệu tường minh như trong Mô-đun 2).
2. **Danh sách kiểm tra biên & trường hợp suy biến (`WA`):** Trước khi nộp bất kỳ lời giải kiến thiết hay lý thuyết trò chơi nào, hãy kiểm tra tay:
   - $`n = 1`$, $`n = 2`$, $`n = 3`$.
   - Mọi phần tử bằng nhau, toàn số 0, hoặc giá trị âm (ví dụ dừng sớm khi `pq.top() <= 0` trong Mô-đun 1).
   - Đồ thị không liên thông hoặc cây có đường kính `1` hay `2`.
3. **Kỷ luật 64-Bit & Dịch Bit (`WA`):** Dùng `i64` (`int64_t`) cho mảng cộng dồn, tích $`a_i b_i`$, và bình phương khoảng cách; luôn viết `1LL << k` (không bao giờ viết `1 << k` khi $`k \ge 31`$).
4. **Thói quen Stress-Test 3 Phút (Hiệu quả cao nhất để giảm `WRONG_ANSWER`):** Với mọi bài kiến thiết, tham lam, hoặc hoán vị trong dải `1800–2200`, hãy viết một bộ chấm vét cạn 20 dòng cho $`n \le 7`$ và chạy 5.000 test ngẫu nhiên trên máy cục bộ. Gần 90% lỗi `WRONG_ANSWER` của bài ad-hoc đều lộ ra ở $`n \le 6`$.
5. **Fast I/O, Flush Tương Tác & Giới Hạn Ngăn Xếp (`TLE` / `RE`):** Giữ `std::ios::sync_with_stdio(false); std::cin.tie(nullptr);` cho bài chấm theo lô; đẩy bộ đệm bằng `'\n' << std::flush` cho bài tương tác; không bao giờ dùng `std::unordered_map` không có seed trên Codeforces; và kiểm tra độ sâu ngăn xếp đệ quy trên cây sâu ($`n \le 5 \times 10^5`$ trên Luogu).

---

## 6. Bộ Bài Luyện Tập Tuyển Chọn — Lộ Trình Tổng Hợp 100 Bài Ad-Hoc

Mọi bài toán dưới đây đều đã được xác minh **chưa giải** so với `data/cf_profile.json` (`0` bài trùng lặp với toàn bộ `61` `solved_problem_ids`). Toàn bộ 60 bài Codeforces có rating chính thức `>= 1600`, và toàn bộ 40 bài Luogu có mức độ khó chính thức `>= 普及+/提高`.

### Bảng Tổng Hợp Bao Phủ Trên 8 Dạng Bài & 4 Bậc Độ Khó

| Dạng bài | Codeforces | Luogu | Tổng | Các tag yếu được củng cố |
| --- | --- | --- | --- | --- |
| 1. Bất biến, Tính chẵn lẻ & Đơn biến | 9 | 5 | 14 | `strings`, `dsu`, `graphs`, `implementation` |
| 2. Kiến thiết (Dirichlet, Đệ quy, Quy nạp) | 9 | 5 | 14 | `dsu`, `graphs`, `strings`, `implementation` |
| 3. Tham lam, Đổi chỗ & Điều chỉnh hoàn tác | 5 | 9 | 14 | `implementation`, `sortings` |
| 4. Tư duy Đồ thị & Cây / Cây DFS | 8 | 4 | 12 | `graphs`, `dsu`, `dfs` |
| 5. Phép toán Bit, XOR & Đại số Ad-Hoc | 9 | 3 | 12 | `bitmasks`, `dsu`, `graphs` |
| 6. Tương tác & Giới hạn truy vấn | 8 | 0 | 8 | `bitmasks`, `graphs`, `implementation` |
| 7. Lý thuyết trò chơi, Đối xứng & Bắt chước | 5 | 7 | 12 | `bitmasks`, `graphs` |
| 8. Hoán vị, Sắp xếp, Đoạn & Lưới | 7 | 7 | 14 | `bitmasks`, `strings`, `implementation` |
| **Tổng cộng** | **60** | **40** | **100** | **Bao phủ toàn bộ tag yếu** |

---

### Bậc 1 — Nền Tảng / Khởi Đầu (`1600–1799` / Luogu `普及+/提高`) — 25 Bài (12 CF + 13 Luogu)

| # | Nền tảng & Mã bài | Tên bài | Rating / Độ khó | Dạng bài & Biến thể kiểm tra | Gợi ý khởi đầu 1 dòng (không tiết lộ lời giải) |
| --- | --- | --- | --- | --- | --- |
| 1 | [CF 1398C](https://codeforces.com/problemset/problem/1398/C) | Good Subarrays | `1600` | Bất biến / Dịch tiền tố | Trừ `1` ở mọi chữ số rồi hỏi một đoạn con tốt lúc này phải có tổng bằng bao nhiêu. |
| 2 | [CF 1555D](https://codeforces.com/problemset/problem/1555/D) | Say No to Palindromes | `1600` | Bất biến / Xâu tuần hoàn | Kiểm tra xem việc tránh xâu đối xứng độ dài 2 và 3 ép cấu trúc gì lên bảng chữ cái 3 ký tự. |
| 3 | [CF 1526C2](https://codeforces.com/problemset/problem/1526/C2) | Potions (Hard Version) | `1600` | Tham lam hoàn tác / Min-Heap | Uống tham lam từ trái sang phải; nếu máu tụt xuống âm, nên hoàn tác bình thuốc nào trước đó? |
| 4 | [CF 1702E](https://codeforces.com/problemset/problem/1702/E) | Split Into Two Sets | `1600` | Tư duy đồ thị / Đồ thị hai phía | Coi mỗi số là một đỉnh và mỗi quân domino là một cạnh; tính chất đồ thị nào cho phép tô 2 màu cạnh? |
| 5 | [CF 1835A](https://codeforces.com/problemset/problem/1835/A) | k-th equality | `1700` | Kiến thiết / Đếm đoạn | Cố định $a$ theo thứ tự tăng dần; tập các giá trị $b$ hợp lệ có hình dạng gì? |
| 6 | [CF 1283F](https://codeforces.com/problemset/problem/1283/F) | DIY Garland | `1700` | Tư duy cây / Tham lam ngược | Đọc ngược danh sách đầu vào: đỉnh nào bắt buộc phải được gắn làm lá ở mỗi bước? |
| 7 | [CF 1325D](https://codeforces.com/problemset/problem/1325/D) | Ehab the Xorcist | `1700` | Phép toán bit / Hằng đẳng thức XOR–Tổng | So sánh $`v - u`$ với $`2x`$ và kiểm tra khi nào ba số hạng có thể gộp lại thành hai. |
| 8 | [CF 1368D](https://codeforces.com/problemset/problem/1368/D) | AND, OR and square sum | `1700` | Phép toán bit / Bảo toàn bit | Theo dõi số lượng bit 1 ở từng vị trí bit trước và sau một thao tác. |
| 9 | [CF 1503B](https://codeforces.com/problemset/problem/1503/B) | 3-Coloring | `1700` | Tương tác / Chẵn lẻ bàn cờ | Tô màu lưới như bàn cờ vua và dành riêng một màu cho mỗi lớp chẵn lẻ trước. |
| 10 | [CF 1451D](https://codeforces.com/problemset/problem/1451/D) | Circle Game | `1700` | Lý thuyết trò chơi / Đối xứng đường chéo | Tìm điểm $`(tk, tk)`$ xa nhất trong hình tròn và phân tích thêm đúng một bước từ điểm đó. |
| 11 | [CF 1365D](https://codeforces.com/problemset/problem/1365/D) | Solve The Maze | `1700` | Tư duy lưới / Chặn cực trị | Những ô nào luôn an toàn để xây tường chặn mà không gây hại không cần thiết cho người tốt? |
| 12 | [CF 1430E](https://codeforces.com/problemset/problem/1430/E) | String Reversal | `1700` | Hoán vị / Đếm nghịch thế | Hai ký tự giống nhau có bao giờ cần đổi chỗ vượt qua nhau trong dãy hoán đổi tối ưu không? |
| 13 | [Luogu P1080](https://www.luogu.com.cn/problem/P1080) | [NOIP2012 提高组] 国王游戏 | `普及+/提高` (~1600) | Tham lam / Đổi chỗ kề | Hoán đổi hai đại thần kề nhau và rút gọn điều kiện để phần thưởng cực đại không tăng lên. |
| 14 | [Luogu P1248](https://www.luogu.com.cn/problem/P1248) | 加工生产调度 | `普及+/提高` (~1600) | Tham lam / Quy tắc Johnson | Tách các công việc có $`a_i \le b_i`$ khỏi nhóm $`a_i > b_i`$ rồi kiểm tra các đầu mút cực trị của chúng. |
| 15 | [Luogu P1288](https://www.luogu.com.cn/problem/P1288) | 取数游戏 II | `普及+/提高` (~1600) | Lý thuyết trò chơi / Chẵn lẻ chu trình | Hỏi xem điều gì xảy ra nếu người đi trước xóa sạch toàn bộ một cạnh ngay ở nước đi đầu tiên. |
| 16 | [Luogu P1966](https://www.luogu.com.cn/problem/P1966) | [NOIP2013 提高组] 火柴排队 | `普及+/提高` (~1600) | Sắp xếp / Bất đẳng thức hoán vị | Khai triển $`\sum (a_i - b_i)^2`$ và xác định thứ hạng nào của $a$ phải đi cùng thứ hạng nào của $b$. |
| 17 | [Luogu P11232](https://www.luogu.com.cn/problem/P11232) | [CSP-S 2024] 超速检测 | `普及+/提高` (~1600) | Đoạn / Động học + Phủ điểm | Ánh xạ đoạn đường vượt tốc liên tục của mỗi xe thành một đoạn rời rạc các chỉ số camera. |
| 18 | [Luogu P9869](https://www.luogu.com.cn/problem/P9869) | [NOIP2023] 三值逻辑 | `普及+/提高` (~1700) | Bất biến / Đồ thị phụ thuộc có dấu | Theo dõi biểu thức phụ thuộc cuối cùng của mỗi biến vào giá trị ban đầu và kiểm tra chu trình phủ định. |
| 19 | [Luogu P4753](https://www.luogu.com.cn/problem/P4753) | River Jumping | `普及+/提高` (~1700) | Kiến thiết / Phân hoạch xen kẽ | Phân chia các viên đá cho lượt đi và lượt về sao cho mọi bước nhảy liên tiếp đều đủ rộng. |
| 20 | [Luogu P2949](https://www.luogu.com.cn/problem/P2949) | [USACO09OPEN] Work Scheduling G | `普及+/提高` (~1700) | Tham lam hoàn tác / Heap hạn chót | Xử lý công việc theo hạn chót tăng dần và xem công việc đã chọn nào rẻ nhất để bỏ khi quá hạn. |
| 21 | [Luogu P2252](https://www.luogu.com.cn/problem/P2252) | [SHOI2002] 取石子游戏 | `普及+/提高` (~1700) | Lý thuyết trò chơi / Trò chơi Wythoff | Liệt kê năm cặp trạng thái thua đầu tiên $`(a_k, b_k)`$ và so sánh $`b_k - a_k`$ với tỷ lệ vàng. |
| 22 | [Luogu P4279](https://www.luogu.com.cn/problem/P4279) | [SHOI2008] 小约翰的游戏 | `普及+/提高` (~1700) | Lý thuyết trò chơi / Anti-Nim (SJ) | Tách trạng thái thành "mọi đống $`\le 1`$" so với "có ít nhất một đống $`> 1`$" rồi đối chiếu với Nim chuẩn. |
| 23 | [Luogu P4053](https://www.luogu.com.cn/problem/P4053) | [JSOI2007] 建筑抢修 | `普及+/提高` (~1700) | Tham lam hoàn tác / Hạn sửa chữa | Sắp xếp công trình theo hạn sụp đổ; khi tổng thời gian vượt hạn, bỏ công trình sửa lâu nhất trước đó. |
| 24 | [Luogu P7915](https://www.luogu.com.cn/problem/P7915) | [CSP-S 2021] 回文 | `普及+/提高` (~1700) | Hoán vị / Hai ngăn xếp từ Deque | Khi cố định lựa chọn đầu tiên (`L` hoặc `R`), bản sao của nó sẽ chia phần mảng còn lại thành hai ngăn xếp. |
| 25 | [Luogu P8818](https://www.luogu.com.cn/problem/P8818) | [CSP-S 2022] 策略游戏 | `普及+/提高` (~1700) | Lý thuyết trò chơi / Ứng viên cực trị | Nhận xét rằng Alice chỉ cần cân nhắc các giá trị dương và âm cực trị trong đoạn của mình. |

---

### Bậc 2 — Dải Mục Tiêu Cốt Lõi (`1800–2099` / Luogu `提高+/省选−`) — 45 Bài (29 CF + 16 Luogu)

| # | Nền tảng & Mã bài | Tên bài | Rating / Độ khó | Dạng bài & Biến thể kiểm tra | Gợi ý khởi đầu 1 dòng (không tiết lộ lời giải) |
| --- | --- | --- | --- | --- | --- |
| 26 | [CF 1290B](https://codeforces.com/problemset/problem/1290/B) | Irreducible Anagrams | `1800` | Kiến thiết / Điều kiện cần | Kiểm tra khi nào một xâu con độ dài $`\ge 2`$ có hai đầu mút giống nhau vẫn tránh được tiền tố trùng đa tập. |
| 27 | [CF 1381B](https://codeforces.com/problemset/problem/1381/B) | Unmerge | `1800` | Kiến thiết / Khối cực đại tiền tố | Tìm các vị trí xuất hiện cực đại tiền tố mới; các phần tử trong cùng một khối liệu có thể đến từ hai mảng khác nhau? |
| 28 | [CF 1380D](https://codeforces.com/problemset/problem/1380/D) | Berserk And Fireball | `1800` | Tham lam / Độc lập theo khoảng | Chia mảng tại các phần tử giữ lại và kiểm tra xem cực đại trong khoảng có thể bị xóa bằng Berserk hay không. |
| 29 | [CF 1475D](https://codeforces.com/problemset/problem/1475/D) | Cleaning the Phone | `1800` | Tham lam / Hai con trỏ tách nhóm | Tách ứng dụng chi phí 1 và chi phí 2, sắp xếp mỗi nhóm giảm dần, rồi trượt điểm chia giữa hai tiền tố. |
| 30 | [CF 1338B](https://codeforces.com/problemset/problem/1338/B) | Edge Weight Assignment | `1800` | Tư duy cây / Chẵn lẻ lá | Kiểm tra tính chẵn lẻ khoảng cách giữa mọi cặp lá cho giá trị nhỏ nhất; gom các lá cùng cha cho giá trị lớn nhất. |
| 31 | [CF 1995C](https://codeforces.com/problemset/problem/1995/C) | Squaring | `1800` | Đại số / Theo dõi số mũ | Thay vì lưu số khổng lồ, chỉ theo dõi số lần bình phương của từng phần tử tương đối so với phần tử kề trước. |
| 32 | [CF 1556D](https://codeforces.com/problemset/problem/1556/D) | Take a Guess | `1800` | Tương tác / Hằng đẳng thức tổng bit | Biểu diễn $`a + b`$ chỉ bằng phép `AND` và `OR`, sau đó giải một hệ phương trình tuyến tính 3 ẩn. |
| 33 | [CF 1396B](https://codeforces.com/problemset/problem/1396/B) | Stoned Game | `1800` | Lý thuyết trò chơi / Đống thống trị | Xem điều gì xảy ra nếu một đống lớn hơn nửa tổng số sỏi; ngược lại xét tính chẵn lẻ của tổng số sỏi. |
| 34 | [CF 1707B](https://codeforces.com/problemset/problem/1707/B) | Difference Array | `1900` | Bất biến / Nén số 0 | Nén các số 0 ở đầu thành một biến đếm duy nhất và quan sát tổng còn lại co lại nhanh đến mức nào. |
| 35 | [CF 1909D](https://codeforces.com/problemset/problem/1909/D) | Split Plus K | `1900` | Bất biến / Dịch affine + GCD | Dịch mọi phần tử bằng cách trừ $k$ và quan sát phép tách đơn giản hóa về mặt đại số ra sao. |
| 36 | [CF 1428D](https://codeforces.com/problemset/problem/1428/D) | Bouncing Boomerangs | `1900` | Kiến thiết / Ghép từ phải sang trái | Quét các cột từ phải sang trái và duy trì các nhóm cột `1` và `2`/`3` chưa được ghép. |
| 37 | [CF 1453D](https://codeforces.com/problemset/problem/1453/D) | Checkpoints | `1900` | Kiến thiết / Khối giá trị kỳ vọng | Tính số bước kỳ vọng của một khối `100...0` độ dài $d$, sau đó phân tích $k$ một cách tham lam. |
| 38 | [CF 1656D](https://codeforces.com/problemset/problem/1656/D) | K-good | `1900` | Kiến thiết / Phân tích 2-adic | Viết lại $`n \ge k(k+1)/2`$ và $`2n \equiv k(k+1) \pmod{2k}`$ bằng cách tách lũy thừa của 2 trong $`2n`$. |
| 39 | [CF 1994D](https://codeforces.com/problemset/problem/1994/D) | Funny Game | `1900` | Kiến thiết / Dirichlet + DSU | Xử lý các thao tác ngược từ $`n-1`$ về `1` và so sánh số thành phần liên thông với modulo $x$. |
| 40 | [CF 1363E](https://codeforces.com/problemset/problem/1363/E) | Tree Shuffling | `1900` | Tư duy cây / Min tiền tố + Triệt tiêu | Lan truyền chi phí tổ tiên rẻ nhất xuống dưới, sau đó ghép triệt tiêu các cặp lệch ngược dấu từ dưới lên. |
| 41 | [CF 1817B](https://codeforces.com/problemset/problem/1817/B) | Fish Graph | `1900` | Tư duy đồ thị / Chu trình không dây cung | Cố định một đỉnh tâm ứng viên có bậc $`\ge 4`$; nếu chu trình qua nó có dây cung nối lại tâm, hãy rút ngắn chu trình. |
| 42 | [CF 1842D](https://codeforces.com/problemset/problem/1842/D) | Tenzing and His Animal Friends | `1900` | Tư duy đồ thị / Hệ ràng buộc hiệu | Mô hình hóa mỗi ràng buộc tình bạn như cận trên của hiệu thời gian và chạy đường đi ngắn nhất từ bạn $n$. |
| 43 | [CF 1715D](https://codeforces.com/problemset/problem/1715/D) | 2+ doors | `1900` | Phép toán bit / Tham lam từng bit | Giải độc lập từng bit: ép các bit 0 bắt buộc trước, sau đó thử đặt bit bằng `0` từ trái sang phải. |
| 44 | [CF 1486C2](https://codeforces.com/problemset/problem/1486/C2) | Guessing the Greatest (Hard) | `1900` | Tương tác / Chặt nhị phân có neo | Tìm vị trí lớn nhì toàn cục $p$ một lần, xác định phía chứa cực đại, rồi chặt nhị phân từ $p$ ra ngoài. |
| 45 | [CF 1534D](https://codeforces.com/problemset/problem/1534/D) | Lost Tree | `1900` | Tương tác / Dirichlet hai phía | Hỏi đỉnh `1` để chia cây theo tính chẵn lẻ độ sâu, sau đó chỉ hỏi toàn bộ phía có ít đỉnh hơn. |
| 46 | [CF 1383B](https://codeforces.com/problemset/problem/1383/B) | GameGame | `1900` | Lý thuyết trò chơi / Bit lẻ cao nhất | Chỉ bit cao nhất có số lượng bit 1 lẻ mới quyết định người thắng; kiểm tra số lượng đó theo modulo `4`. |
| 47 | [CF 1404B](https://codeforces.com/problemset/problem/1404/B) | Tree Tag | `1900` | Lý thuyết trò chơi / Đường kính cây | Kiểm tra ba ngưỡng đơn giản so sánh $`d_a`$, $`d_b`$, khoảng cách ban đầu, và đường kính của cây. |
| 48 | [CF 1527B2](https://codeforces.com/problemset/problem/1527/B2) | Palindrome Game (hard) | `1900` | Lý thuyết trò chơi / Đối xứng đảo xâu | Khi xâu chưa đối xứng, xem cách thao tác đảo xâu giúp Alice ép Bob phải thực hiện mọi bước lật bất đối xứng. |
| 49 | [CF 1375D](https://codeforces.com/problemset/problem/1375/D) | Replace by MEX | `1900` | Hoán vị / Đơn biến MEX | Nhắm tới mảng đích `0, 1, ..., n-1`; phân biệt cách xử lý khi `MEX < n` so với khi `MEX == n`. |
| 50 | [CF 1349B](https://codeforces.com/problemset/problem/1349/B) | Orac and Medians | `2000` | Bất biến / Lan truyền cục bộ | Thay giá trị bằng `-1, 0, +1` so với $k$ rồi tìm mẫu cục bộ ngắn nhất có thể lan rộng ra toàn mảng. |
| 51 | [CF 1361B](https://codeforces.com/problemset/problem/1361/B) | Johnny and Grandmaster | `2000` | Tham lam / Chặn cơ số p | Xử lý số mũ từ lớn nhất về nhỏ nhất và nhận ra thời điểm hiệu đang chạy không bao giờ triệt tiêu nổi nữa. |
| 52 | [CF 1416C](https://codeforces.com/problemset/problem/1416/C) | XOR Inverse | `2000` | Phép toán bit / Độc lập bit trên Trie | Nhóm các cặp theo bit khác nhau cao nhất $b$; lật bit $b$ của $x$ chỉ ảnh hưởng duy nhất đến các cặp đó. |
| 53 | [CF 1391D](https://codeforces.com/problemset/problem/1391/D) | 505 | `2000` | Tư duy lưới / Chướng ngại chẵn lẻ | Cộng tính chẵn lẻ của bốn khối $`2 \times 2`$ trong lưới $`4 \times 4`$ để phát hiện giới hạn cứng về kích thước. |
| 54 | [CF 1672F1](https://codeforces.com/problemset/problem/1672/F1) | Array Shuffling | `2000` | Hoán vị / Phân rã chu trình | Chặn số chu trình tối đa bằng tần suất lớn nhất, rồi dựng các chu trình rời nhau tương ứng. |
| 55 | [Luogu P4653](https://www.luogu.com.cn/problem/P4653) | [CEOI 2017] Sure Bet | `普及+/提高` (~1800) | Tham lam / Hai con trỏ cân bằng | Sắp xếp cả hai nhóm giảm dần; để tăng $`\min(S_A, S_B)`$, bạn luôn phải mở rộng nhóm nào tiếp theo? |
| 56 | [Luogu P6185](https://www.luogu.com.cn/problem/P6185) | [NOI Online #1 提高组] 序列 | `提高+/省选−` (~1900) | Bất biến / Co cạnh hai phía | Co các cạnh bảo toàn tổng trước, sau đó kiểm tra xem đồ thị còn lại trên các thành phần có hai phía không. |
| 57 | [Luogu P9753](https://www.luogu.com.cn/problem/P9753) | [CSP-S 2023] 消消乐 | `提高+/省选−` (~1900) | Bất biến / Tương đương trạng thái ngăn xếp | Một xâu con triệt tiêu được khi và chỉ khi trạng thái ngăn xếp rút gọn ở hai tiền tố biên giống hệt nhau. |
| 58 | [Luogu P3045](https://www.luogu.com.cn/problem/P3045) | [USACO12FEB] Cow Coupons G | `提高+/省选−` (~1900) | Tham lam hoàn tác / Đa Heap | Sau khi dùng hết $K$ phiếu cho các $`C_i`$ rẻ nhất, so sánh giữa mua giá gốc và thu hồi một phiếu giảm giá. |
| 59 | [Luogu P3545](https://www.luogu.com.cn/problem/P3545) | [POI 2012] HUR-Warehouse Store | `提高+/省选−` (~1900) | Tham lam hoàn tác / Max-Heap | Phục vụ đơn hàng tham lam; nếu thiếu tồn kho, kiểm tra việc đổi với đơn lớn nhất trước đó có tiết kiệm hàng không. |
| 60 | [Luogu P5022](https://www.luogu.com.cn/problem/P5022) | [NOIP2018 提高组] 旅行 | `提高+/省选−` (~1900) | Tư duy đồ thị / DFS đồ thị một chu trình | Trên cây, sắp xếp danh sách kề; trên đồ thị một chu trình, chú ý rằng có đúng một cạnh chu trình không bao giờ đi qua. |
| 61 | [Luogu P6824](https://www.luogu.com.cn/problem/P6824) | 「EZEC-4」可乐 | `提高+/省选−` (~1900) | Phép toán bit / Đoạn XOR thẳng hàng | Đi từ MSB xuống LSB để phân rã tập nghiệm của $`x \oplus a_i \le k`$ thành $`O(\log V)`$ đoạn liên tiếp. |
| 62 | [Luogu P2575](https://www.luogu.com.cn/problem/P2575) | 高手过招 | `提高+/省选−` (~1900) | Lý thuyết trò chơi / Staircase Nim | Coi các ô trống là ranh giới bậc thang và các khối quân liên tiếp là các đống trong Staircase Nim. |
| 63 | [Luogu P6186](https://www.luogu.com.cn/problem/P6186) | [NOI Online #1 提高组] 冒泡排序 | `提高+/省选−` (~2000) | Bất biến / Suy giảm nổi bọt | Đếm số phần tử lớn hơn đứng trước mỗi $`p_i`$; xem số đếm đó biến đổi thế nào sau mỗi lượt nổi bọt. |
| 64 | [Luogu P8819](https://www.luogu.com.cn/problem/P8819) | [CSP-S 2022] 星战 | `提高+/省选−` (~2000) | Bất biến / Băm ngẫu nhiên hóa | Rút gọn hai điều kiện đồ thị về một điều kiện bậc ra duy nhất rồi kiểm chứng bằng trọng số đỉnh ngẫu nhiên. |
| 65 | [Luogu P1484](https://www.luogu.com.cn/problem/P1484) | 种树 | `提高+/省选−` (~2000) | Tham lam hoàn tác / Danh sách liên kết + Heap | Khi chọn $`a_i`$, thay $`(l_i, i, r_i)`$ bằng một nút hoàn tác đại diện cho việc đổi $i$ lấy cả hai láng giềng. |
| 66 | [Luogu P2123](https://www.luogu.com.cn/problem/P2123) | 皇后游戏 | `提高+/省选−` (~2000) | Tham lam / Thứ tự yếu nghiêm ngặt | Rút ra bất đẳng thức đổi chỗ kề, nhận diện lý do nó mất tính bắc cầu, rồi phân hoạch theo $`\mathrm{sgn}(a_i - b_i)`$. |
| 67 | [Luogu P9755](https://www.luogu.com.cn/problem/P9755) | [CSP-S 2023] 种树 | `提高+/省选−` (~2000) | Tư duy cây / Chặt nhị phân + Hạn chót | Chặt nhị phân tổng số ngày $T$, tính ngày trồng muộn nhất của mỗi đỉnh, và siết hạn chót ngược lên gốc cây. |
| 68 | [Luogu P5590](https://www.luogu.com.cn/problem/P5590) | 赛车游戏 | `提高+/省选−` (~2000) | Đại số / Hệ ràng buộc hiệu | Lọc giữ các đỉnh nằm trên một đường đi $`1 \to n`$, rồi biểu diễn trọng số cạnh `1..9` thành các bất đẳng thức khoảng cách. |
| 69 | [Luogu P3185](https://www.luogu.com.cn/problem/P3185) | [HNOI2007] 分裂游戏 | `提高+/省选−` (~2000) | Lý thuyết trò chơi / SG phân tách | Coi từng đồng xu đơn lẻ là một trò chơi con độc lập có nước đi tách một xu thành hai xu ở bên phải nó. |
| 70 | [Luogu P4155](https://www.luogu.com.cn/problem/P4155) | [SCOI2015] 国旗计划 | `提高+/省选−` (~2000) | Đoạn / Nâng nhị phân vòng tròn | Nhân đôi vòng tròn thành `[1, 2M]` và tính trước người lính kế tiếp chồng lấn vươn xa nhất cho mỗi người. |

---

### Bậc 3 — Mở Rộng / Nâng Cao (`2100–2499` / Luogu `省选/NOI−`) — 25 Bài (16 CF + 9 Luogu)

| # | Nền tảng & Mã bài | Tên bài | Rating / Độ khó | Dạng bài & Biến thể kiểm tra | Gợi ý khởi đầu 1 dòng (không tiết lộ lời giải) |
| --- | --- | --- | --- | --- | --- |
| 71 | [CF 1479B2](https://codeforces.com/problemset/problem/1479/B2) | Painting the Array II | `2100` | Tham lam / Xa nhất tiếp theo (Belady) | Khi màu kế tiếp không khớp đuôi nào, hãy ghi đè lên đuôi có lần xuất hiện tiếp theo xa nhất. |
| 72 | [CF 1364D](https://codeforces.com/problemset/problem/1364/D) | Ehab's Last Corollary | `2100` | Tư duy đồ thị / Lưỡng phân cây DFS | Xét chu trình cạnh ngược ngắn nhất trong cây DFS; hoặc nó vừa trong $k$, hoặc các đỉnh xen kẽ của nó thắng. |
| 73 | [CF 1392E](https://codeforces.com/problemset/problem/1392/E) | Omkar and Duck | `2100` | Phép toán bit / Lưới mã hóa nhị phân | Gán lũy thừa của `2` dọc theo các đường chéo để mỗi bit của tổng đường đi tiết lộ duy nhất hướng đi từng bước. |
| 74 | [CF 1466F](https://codeforces.com/problemset/problem/1466/F) | Euclid's Nightmare | `2100` | Phép toán bit / DSU đồ thị trên `F_2` | Mô hình hóa mỗi vector trọng số $`\le 2`$ thành một cạnh (dùng đỉnh giả `0` cho trọng số `1`) và dựng rừng khung. |
| 75 | [CF 1815B](https://codeforces.com/problemset/problem/1815/B) | Sum Graph | `2100` | Tương tác / Đường đi Hamilton | Dùng hai truy vấn `add` để dệt toàn bộ đỉnh thành một đường đi đơn duy nhất, rồi tìm một đầu mút qua khoảng cách. |
| 76 | [CF 1730D](https://codeforces.com/problemset/problem/1730/D) | Prefixes and Suffixes | `2200` | Bất biến / Đa tập cặp không thứ tự | Kiểm tra xem cặp không thứ tự $`\{s_i, t_{n+1-i}\}`$ thay đổi thế nào sau mỗi lần hoán đổi tiền tố–hậu tố. |
| 77 | [CF 1537E2](https://codeforces.com/problemset/problem/1537/E2) | Erase and Extend (Hard) | `2200` | Kiến thiết / Cắt tiền tố tuần hoàn | Duy trì chu kỳ ứng viên tốt nhất $p$; so sánh $`s[i]`$ với $`s[i \bmod p]`$ để quyết định thời điểm dừng. |
| 78 | [CF 1615D](https://codeforces.com/problemset/problem/1615/D) | X(or)-mas Tree | `2200` | Phép toán bit / Tô 2 màu chẵn lẻ popcount | Nhận xét tính chẵn lẻ của popcount có tính cộng dưới phép XOR, quy mọi ràng buộc đường đi về tô 2 màu. |
| 79 | [CF 1520F2](https://codeforces.com/problemset/problem/1520/F2) | Guess the K-th Zero (Hard) | `2200` | Tương tác / Đệm tiền tố theo khối | Chia mảng thành các khối nhỏ, lưu đệm số lượng số 0 ở lần thăm đầu tiên, và giảm dần mỗi khi lật bit. |
| 80 | [CF 1408D](https://codeforces.com/problemset/problem/1408/D) | Searchlights | `2200` | Đoạn / Bao cực đại hậu tố | Với mỗi cặp trộm–đèn pha, ghi lại độ dịch dọc tối thiểu cần thiết nếu độ dịch ngang $`\le \Delta x`$. |
| 81 | [CF 1630C](https://codeforces.com/problemset/problem/1630/C) | Paint the Middle | `2200` | Đoạn / Phủ đoạn nhảy tham lam | Chỉ giữ khoảng xuất hiện ngoài cùng của mỗi giá trị và tham lam nhảy tới đầu mút phải xa nhất. |
| 82 | [CF 1270E](https://codeforces.com/problemset/problem/1270/E) | Divide Points | `2300` | Bất biến / Thu gọn affine chẵn lẻ | Phân hoạch điểm theo $`(x+y) \bmod 2`$; nếu mọi điểm cùng tính chẵn lẻ, dịch và chia đôi tọa độ để bảo toàn tỷ lệ. |
| 83 | [CF 1450C2](https://codeforces.com/problemset/problem/1450/C2) | Errich-Tac-Toe (Hard) | `2300` | Bất biến / Dirichlet 3 màu | Phân hoạch ô theo $`(i+j) \bmod 3`$ rồi dùng Dirichlet chọn một lớp cho `X` và một lớp khác cho `O`. |
| 84 | [CF 1630D](https://codeforces.com/problemset/problem/1630/D) | Flipping Range | `2400` | Bất biến / Chẵn lẻ đồng dư GCD | Quy gọn tập độ dài đoạn cho phép về GCD $g$ và theo dõi tính chẵn lẻ số phần tử âm trong từng lớp đồng dư. |
| 85 | [CF 1874B](https://codeforces.com/problemset/problem/1874/B) | Jellyfish and Math | `2400` | Phép toán bit / BFS 8 bộ ba trạng thái | Nhận xét mỗi vị trí bit chỉ phụ thuộc vào bộ ba đầu vào $`(a_k, b_k, m_k)`$, cho không gian trạng thái rất nhỏ. |
| 86 | [CF 1451E2](https://codeforces.com/problemset/problem/1451/E2) | Bitwise Queries (Hard) | `2400` | Tương tác / Dirichlet XOR–AND | Hỏi toàn bộ $`n-1`$ phép XOR với $`a_1`$; sau đó chia hai nhánh "có giá trị trùng" và "cả $n$ giá trị phân biệt". |
| 87 | [Luogu P3599](https://www.luogu.com.cn/problem/P3599) | Koishi Loves Construction | `提高+/省选−` (~2100) | Kiến thiết / Tiền tố modulo | Kiểm tra khi nào $`n`$ phải chẵn (nhiệm vụ tổng) hoặc nguyên tố/4 (nhiệm vụ tích), rồi dùng tỷ số lồng nhau. |
| 88 | [Luogu P1792](https://www.luogu.com.cn/problem/P1792) | [国家集训队] 种树 | `提高+/省选−` (~2100) | Tham lam hoàn tác / Danh sách vòng | Điều chỉnh phép gộp hoàn tác sang danh sách liên kết đôi vòng tròn sau khi kiểm tra $`2m \le n`$. |
| 89 | [Luogu P5918](https://www.luogu.com.cn/problem/P5918) | [FJOI2015] 金币换位问题 | `省选/NOI−` (~2200) | Kiến thiết / Bóc tách quy nạp | Giải $`n \le 7`$ làm trường hợp cơ sở, sau đó tìm mẫu 4 bước rút gọn kích thước $n$ về $`n - 4`$. |
| 90 | [Luogu P3620](https://www.luogu.com.cn/problem/P3620) | [APIO/CTSC2007] 数据备份 | `省选/NOI−` (~2200) | Tham lam hoàn tác / Tổng khoảng cách nhỏ nhất | Chứng minh cáp chỉ nối hai tòa nhà kề nhau, đưa bài toán về chọn phần tử không kề nhau có tổng nhỏ nhất. |
| 91 | [Luogu P5049](https://www.luogu.com.cn/problem/P5049) | [NOIP2018 提高组] 旅行 加强版 | `省选/NOI−` (~2200) | Tư duy đồ thị / Đồ thị một chu trình tuyến tính | Theo dõi nhánh chưa thăm kế tiếp của tổ tiên gần nhất để quyết định điểm quay lui chu trình duy nhất tối ưu. |
| 92 | [Luogu P6628](https://www.luogu.com.cn/problem/P6628) | [省选联考 2020 B 卷] 丁香之路 | `省选/NOI−` (~2300) | Tư duy đồ thị / Euler + MST trên trục | Ghép cặp các đỉnh bậc lẻ dọc trục số để đạt bậc chẵn Euler, rồi nối các thành phần bằng cạnh kề. |
| 93 | [Luogu P5363](https://www.luogu.com.cn/problem/P5363) | [SDOI2019] 移动金币 | `省选/NOI−` (~2300) | Lý thuyết trò chơi / DP Staircase Nim | Song ánh khoảng trống giữa các đồng xu sang các đống Staircase Nim và đếm cấu hình thua từng bit bằng DP. |
| 94 | [Luogu P7115](https://www.luogu.com.cn/problem/P7115) | [NOIP2020] 移球游戏 | `省选/NOI−` (~2400) | Kiến thiết / Chia để trị | Tách màu thành `<= mid` và `> mid` rồi dùng cột rỗng làm bộ đệm phân tách nhị phân. |
| 95 | [Luogu P7323](https://www.luogu.com.cn/problem/P7323) | [WC2021] 括号路径 | `省选/NOI−` (~2400) | Đại số / Gộp DSU gộp nhỏ vào lớn | Quan sát rằng hai đỉnh nhận cùng một cạnh vào cùng màu từ cùng một đỉnh cha thì đi qua lại lẫn nhau được. |

---

### Bậc 4 — Thử Thách / Cấp Độ Olympic (`2500+` / Luogu `NOI/NOI+/CTSC` & Tím Khó) — 5 Bài (3 CF + 2 Luogu)

| # | Nền tảng & Mã bài | Tên bài | Rating / Độ khó | Dạng bài & Biến thể kiểm tra | Gợi ý khởi đầu 1 dòng (không tiết lộ lời giải) |
| --- | --- | --- | --- | --- | --- |
| 96 | [CF 1368E](https://codeforces.com/problemset/problem/1368/E) | Ski Accidents | `2500` | Kiến thiết / Tỷ lệ 3 trạng thái trên DAG | Gán đỉnh tham lam vào các trạng thái `0`, `1`, hoặc `đã xóa` theo thứ tự tô-pô rồi chặn kích thước từng lớp. |
| 97 | [CF 1370F2](https://codeforces.com/problemset/problem/1370/F2) | The Hidden Pair (Hard) | `2500` | Tương tác / Chặt nhị phân độ sâu cây | Hỏi mọi đỉnh để lấy một đỉnh $r$ trên đường đi và khoảng cách $d$, rồi chặt nhị phân độ sâu của đầu mút sâu hơn. |
| 98 | [CF 1515F](https://codeforces.com/problemset/problem/1515/F) | Phoenix and Earthquake | `2600` | Tư duy đồ thị / Quy nạp hoãn lá | Làm việc trên cây khung bất kỳ: co ngay các lá nặng và đẩy các lá nhẹ về cuối thứ tự thao tác. |
| 99 | [Luogu P8866](https://www.luogu.com.cn/problem/P8866) | [NOIP2022] 喵了个喵 | `省选/NOI−` (~2500) | Kiến thiết / Nhìn trước ngăn xếp | Giải $`k = 2n - 2`$ bằng một ngăn xếp dự phòng trước; với $`k = 2n - 1`$, nhìn trước sự kiện lá bài đáy kế tiếp. |
| 100 | [Luogu P7078](https://www.luogu.com.cn/problem/P7078) | [CSP-S 2020] 贪吃蛇 | `NOI/NOI+/CTSC` (~2600) | Lý thuyết trò chơi / Chuỗi chẵn lẻ trên Deque | Chia trò chơi thành Giai đoạn 1 (rắn mạnh nhất ăn an toàn) và Giai đoạn 2 (tính chẵn lẻ chuỗi đệ quy ép chết). |

---

## 7. Trích Dẫn Nguồn Gốc

### Ghi Chú Nghiên Cứu Trong Kho Lưu Trữ

- [Ghi Chú Nghiên Cứu Nguồn Gốc: 100 Bài Toán Ad-Hoc (Rating >= 1600) trên Codeforces & Luogu](../research/100-problems-for-adhoc-with-atleast-1k6-rating-in-codeforces-and-luogu.md)

### Nguồn Ưu Tiên 1: OI Wiki (`https://oi-wiki.org/`)

1. [OI Wiki — 构造 (Constructive Algorithms)](https://oi-wiki.org/basic/constructive/)
2. [OI Wiki — 贪心 (Greedy & Regret Greedy)](https://oi-wiki.org/basic/greedy/)
3. [OI Wiki — 模拟 (Simulation & Fast-Forwarding)](https://oi-wiki.org/basic/simulate/)
4. [OI Wiki — 抽屉原理 (Pigeonhole Principle)](https://oi-wiki.org/math/combinatorics/pigeonhole-principle/)
5. [OI Wiki — 博弈论简介 (Combinatorial Game Theory)](https://oi-wiki.org/math/game-theory/)
6. [OI Wiki — 交互题 (Interactive Problems)](https://oi-wiki.org/intro/interactive/)

### Nguồn Ưu Tiên 2: Tuyển Tập Luận Văn Đội Tuyển Quốc Gia Trung Quốc (国家集训队论文)

1. 蒋凌宇 (2021), 《信息学竞赛中构造题的常用解题方法》, *2021年信息学奥林匹克中国国家集训队论文集*.
2. 邓明扬 (2021), 《一类调整算法在信息学竞赛中的应用》, *2021年信息学奥林匹克中国国家集训队论文集*.
3. 方奇 (2002), 《浅谈必要条件的应用》, *2002年信息学奥林匹克中国国家集训队论文集*.
4. 江鹏 (2000), 《探索构造法解题模式》, *2000年信息学奥林匹克中国国家集训队论文集*.
5. 杨旻旻 (2002), 《构造法——解题的最短路径》, *2002年信息学奥林匹克中国国家集训队论文集*.
6. 贾志豪 (2009), 《组合游戏略述——浅谈SG游戏的若干拓展及变形》, *2009年信息学奥林匹克中国国家集训队论文集*.
7. 周源 (2005), 《压去冗余缩得精华——浅谈信息学竞赛中的“压缩法”》, *IOI 2005 中国国家集训队论文集*.

### Nguồn Ưu Tiên 3 & 4: Nền Tảng Chính Thức & Đối Chiếu

- **Codeforces Problemset & API:** [https://codeforces.com/apiHelp](https://codeforces.com/apiHelp) (60 bài chưa giải đã xác minh với rating chính thức `>= 1600`).
- **Luogu Problemset:** [https://www.luogu.com.cn/problem/list](https://www.luogu.com.cn/problem/list) (40 bài gốc `Pxxxx` đã xác minh với mức độ khó chính thức `>= 普及+/提高`).
- **QOJ Archive (Đối chiếu Olympic / Luận văn Đội tuyển Quốc gia):** [https://qoj.ac/](https://qoj.ac/).
- **USACO Guide — Ad Hoc Problems:** [https://usaco.guide/bronze/ad-hoc](https://usaco.guide/bronze/ad-hoc).
- **USACO Guide — Greedy Algorithms with Sorting:** [https://usaco.guide/silver/greedy-sorting](https://usaco.guide/silver/greedy-sorting).
