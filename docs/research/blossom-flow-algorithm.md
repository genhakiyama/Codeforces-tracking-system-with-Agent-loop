# Ghi chú Nghiên cứu: Thuật toán Luồng Hoa (Thuật toán Cây Hoa của Edmonds, Ghép cặp Trọng số Tổng quát và Hợp nhất Luồng Phản đối xứng)

> **Chủ đề:** Thuật toán Luồng Hoa (Blossom Flow Algorithm) — Thuật toán Cây Hoa của Edmonds cho bài toán Ghép cặp Cực đại trên Đồ thị Tổng quát (`带花树`), Ghép cặp Trọng số Cực đại trên Đồ thị Tổng quát theo Nguyên thủy–Đối ngẫu (`一般图最大权匹配`), ranh giới giữa Luồng trên Mạng và Ghép cặp Tổng quát, Hợp nhất Luồng Phản đối xứng & Luồng Hai hướng (Goldberg–Karzanov), Quy về bằng Gadget ($`b`$-matching / WC2016) và Ghép cặp Đại số bằng Ma trận Tutte  
> **Ngữ cảnh Hồ sơ:** Cá nhân hóa cho tài khoản Codeforces `Raiden_Shougun` (Rating 1764, Expert; Dải luyện tập khuyến nghị: 1800–2000; Lỗi không AC phổ biến nhất: `WRONG_ANSWER` [52/126]; Ngôn ngữ ưa thích: `C++23` — xem [cf_profile.md](../../data/cf_profile.md)).  
> **Trạng thái Xác minh:** Các nguồn sơ cấp đã được xác minh nghiêm ngặt theo thứ tự ưu tiên tại `SPEC.md` §2.3 (OI Wiki, Bài báo Đội tuyển Quốc gia Trung Quốc, Codeforces/Luogu/QOJ, CP-Algorithms/USACO Guide). Toàn bộ bài tập Codeforces được liệt kê đều đã kiểm tra có độ giao bằng 0 với `solved_problem_ids` trong `data/cf_profile.json`.

---

## 1. Bản đồ Nguồn Sơ cấp (Theo Đúng Thứ tự Ưu tiên)

1. **OI Wiki (Định nghĩa chuẩn, chứng minh, biến thể và độ phức tạp):**
   - [OI Wiki — 图匹配 (Tổng quan Ghép cặp Đồ thị)](https://oi-wiki.org/graph/graph-matching/) — Phân loại ghép cặp trên đồ thị hai phía so với đồ thị tổng quát, Định lý đường tăng của Berge và các phép quy về bài toán.
   - [OI Wiki — 一般图最大匹配 (Ghép cặp Cực đại trên Đồ thị Tổng quát)](https://oi-wiki.org/graph/graph-matching/general-match/) — Thuật toán Cây Hoa của Edmonds (`带花树算法`), thu gọn chu trình lẻ (`缩花`), cài đặt BFS + DSU độ phức tạp $`O(\lvert V \rvert^3)`$ / $`O(\lvert V \rvert \lvert E \rvert \alpha(\lvert V \rvert))`$, và phương pháp đại số thay thế bằng ma trận Tutte ($`O(\lvert V \rvert^3)`$).
   - [OI Wiki — 一般图最大权匹配 (Ghép cặp Trọng số Cực đại trên Đồ thị Tổng quát)](https://oi-wiki.org/graph/graph-matching/general-weight-match/) — Mô hình nguyên thủy–đối ngẫu, thế đỉnh (`顶标`), biến đối ngẫu của hoa (`花顶标`), duy trì độ lỏng (slack), thu gọn và bung hoa (`缩花与展开`), và cài đặt Gabow–Lawler độ phức tạp $`O(\lvert V \rvert^3)`$.
   - [OI Wiki — 二分图最大匹配 (Ghép cặp Cực đại trên Đồ thị Hai phía)](https://oi-wiki.org/graph/graph-matching/bigraph-match/) — Thuật toán Hungary, Hopcroft–Karp $`O(\lvert E \rvert \sqrt{\lvert V \rvert})`$, và phép quy về Luồng cực đại có dung lượng đơn vị.
   - [OI Wiki — 二分图最大权匹配 (Ghép cặp Trọng số Cực đại trên Đồ thị Hai phía)](https://oi-wiki.org/graph/graph-matching/bigraph-weight-match/) — Thuật toán nguyên thủy–đối ngẫu Kuhn–Munkres (KM) ($`O(\lvert V \rvert^3)`$) và phép quy về Luồng cực đại chi phí cực tiểu (MCMF).
   - [OI Wiki — 最大流 (Luồng Cực đại)](https://oi-wiki.org/graph/flow/max-flow/) — Ford–Fulkerson, Edmonds–Karp và thuật toán luồng chắn Dinic ($`O(\lvert E \rvert \sqrt{\lvert V \rvert})`$ trên mạng dung lượng đơn vị).
   - [OI Wiki — 费用流 (Luồng Cực đại Chi phí Cực tiểu)](https://oi-wiki.org/graph/flow/min-cost/) — Phương pháp Đường đi ngắn nhất liên tiếp (SSP) và phương pháp nguyên thủy–đối ngẫu dùng thế Johnson.

2. **Bài báo Đội tuyển Quốc gia Trung Quốc (国家集训队论文 / NOI & IOI China National Team Papers):**
   - **陈胤伯 (Chen Yinbo), 2015** — 《浅谈图的匹配算法及其应用》 (*2015 年全国青少年信息学奥林匹克中国国家集训队论文集*). Chuyên khảo thống nhất toàn diện về lý thuyết ghép cặp: Định lý Berge, cây luân phiên, chứng minh thu gọn hoa của Edmonds, ghép cặp trọng số cực đại tổng quát theo nguyên thủy–đối ngẫu (thế đỉnh + đối ngẫu tập lẻ), và các phép quy về mô hình đồ thị trong OI/ICPC.
   - **杨家齐 (Yang Jiaqi), 2017** — 《基于线性代数的一般图匹配》 (*2017 年全国青少年信息学奥林匹克中国国家集训队论文集*). Hệ phương pháp đại số cho ghép cặp đồ thị tổng quát qua ma trận Tutte phản đối xứng, Bổ đề Schwartz–Zippel, khử Gauss và nghịch đảo ma trận ($`O(\lvert V \rvert^3)`$ và $`O(\lvert V \rvert^\omega)`$ của Mucha–Sankowski).
   - **江鹏 (Jiang Peng), 2001** — 《从一道题目的解法试谈网络流的构造与算法》 (*2001 年全国青少年信息学奥林匹克中国国家集训队论文集*). Bài báo nền tảng thời kỳ đầu của OI Trung Quốc chuẩn hóa việc xây dựng mạng luồng, các gadget tách đỉnh/chẵn lẻ và phép quy về từ ghép cặp sang luồng.
   - **金恺 (Jin Kai), 2002** — 《浅谈网络流算法的应用》 (*2002 年全国青少年信息学奥林匹克中国国家集训队论文集*). Hệ thống hóa các ứng dụng luồng mạng bao gồm $`b`$-matching trên đồ thị hai phía, quy về tuần hoàn có cận trên/cận dưới và đối ngẫu lát cắt cực tiểu.

3. **Các Nền tảng Bài tập Chính thức (Đã xác minh siêu dữ liệu, giới hạn, độ khó và nhãn chuẩn):**
   - **Codeforces** (`https://codeforces.com/problemset` và [Codeforces API](https://codeforces.com/apiHelp))
   - **Luogu** (`https://www.luogu.com.cn/`) — Các bài khuôn mẫu (template) chuẩn của OI Trung Quốc (`P6113`, `P6699`) và bài quy về của Trại Đông NOI (`P4258`).
   - **QOJ** (`https://qoj.ac/`) — Các bài chuẩn đánh giá ghép cặp từ Petrozavodsk / Universal Cup (`QOJ #898`, `QOJ #899`, `QOJ #900`).

4. **Công trình Kinh điển & Đối chiếu Quốc tế:**
   - **Jack Edmonds (1965)** — *"Paths, Trees, and Flowers"* (*Canadian Journal of Mathematics*, 17: 449–467) và *"Maximum Matching and a Polyhedron with 0,1-Vertices"* (*Journal of Research of the National Bureau of Standards*, 69B: 125–130). Các chứng minh gốc cho phép thu gọn hoa và đa diện quy hoạch tuyến tính tập lẻ.
   - **Andrew V. Goldberg & Alexander V. Karzanov (1996 / 2004)** — *"Maximum Skew-Symmetric Flows and Matchings"* (*Mathematical Programming*, 100: 537–568; bản gốc IPCO 1995). Thiết lập sự tương đương thuật toán chính xác giữa **luồng trên mạng** và **ghép cặp đồ thị tổng quát dựa trên hoa** thông qua luồng phản đối xứng nguyên và luồng chắn phản đối xứng độ phức tạp $`O(\lvert E \rvert \sqrt{\lvert V \rvert})`$.
   - [CP-Algorithms — Maximum Bipartite Matching (Kuhn)](https://cp-algorithms.com/graph/kuhn_maximum_bipartite_matching.html) và [Dinic's Algorithm](https://cp-algorithms.com/graph/dinic.html) — Đối chiếu ghép cặp hai phía và cận thời gian luồng mạng đơn vị.
   - [USACO Guide — Maximum Flow](https://usaco.guide/plat/max-flow) — Đối chiếu mô hình hóa luồng và mã mẫu ghép cặp hai phía.

---

## 2. Vì sao Luồng Mạng Chuẩn Thất bại trên Đồ thị Tổng quát & Cầu nối Hoa–Luồng

### 2.1 Ghép cặp Hai phía dưới dạng Luồng Mạng Chuẩn

Theo [OI Wiki — 二分图最大匹配](https://oi-wiki.org/graph/graph-matching/bigraph-match/) và [OI Wiki — 最大流](https://oi-wiki.org/graph/flow/max-flow/):

Cho đồ thị hai phía $`G = (L \cup R, E)`$, xây dựng mạng luồng có hướng $`N = (L \cup R \cup \{s, t\}, A, c)`$ với dung lượng đơn vị $`c(a) = 1`$:

- Thêm cung có hướng $`(s, u)`$ với mọi $`u \in L`$,
- Thêm cung có hướng $`(v, t)`$ với mọi $`v \in R`$,
- Định hướng mỗi cạnh $`\{u, v\} \in E`$ ($`u \in L, v \in R`$) thành cung $`(u, v)`$.

Theo Định lý Nguyên tính (Integrality Theorem) của luồng trên mạng, mọi luồng $`s`$-$t$ nguyên cực đại tương ứng song ánh với một bộ ghép cực đại về lực lượng $`M \subseteq E`$. Thuật toán Dinic tìm bộ ghép cực đại trong thời gian $`O(\lvert E \rvert \sqrt{\lvert V \rvert})`$ vì mọi đỉnh bên trong đều có bậc vào bằng 1 hoặc bậc ra bằng 1 (mạng dung lượng đơn vị). Với ghép cặp hai phía có trọng số, gán chi phí $`-w(u, v)`$ (hoặc $`+w(u, v)`$ cho bài toán cực tiểu) cho cung $`(u, v)`$ giúp quy bài toán về Luồng cực đại Chi phí cực tiểu (MCMF) theo [OI Wiki — 二分图最大权匹配](https://oi-wiki.org/graph/graph-matching/bigraph-weight-match/).

### 2.2 Vì sao Nhân đôi Đồ thị Ngây thơ Thất bại trên Chu trình Lẻ

Trong một đồ thị vô hướng **tổng quát** (không hai phía) $`G = (V, E)`$, không tồn tại cách tô 2 màu $`V = L \cup R`$. Một thử nghiệm tự nhiên là dùng **phủ kép hai phía** (bipartite double cover) $`G_2 = (V^+ \cup V^-, E_2)`$, trong đó mỗi cạnh vô hướng $`\{u, v\} \in E`$ trở thành hai cung có hướng $`(u^+, v^-)`$ và $`(v^+, u^-)`$ có dung lượng 1.

Chạy Luồng cực đại trên $`G_2`$ **thất bại** trong việc giải ghép cặp tổng quát vì:

1. Một luồng nguyên trong $`G_2`$ tương ứng với một **bộ 2-ghép** (hợp rời rạc của các cạnh và các chu trình trong $`G`$), chứ không phải bộ 1-ghép.
2. Trên một chu trình lẻ $`C_{2k+1}`$, phủ kép cho phép bão hòa toàn bộ $`2k+1`$ đỉnh trong $`V^+`$ và $`V^-`$ (tạo luồng $`2k+1`$, tức giá trị ghép cặp bán nguyên $`k + 1/2`$), trong khi mọi bộ 1-ghép hợp lệ trên $`C_{2k+1}`$ có kích thước tối đa là $`k`$.
3. Dưới góc nhìn đối ngẫu Quy hoạch tuyến tính (LP): đa diện ghép cặp hai phía $`\{x \ge 0 : \sum_{e \ni v} x_e \le 1\}`$ **không nguyên** trên đồ thị tổng quát; các đỉnh cực biên phân số của nó gán $`x_e = 1/2`$ trên các chu trình lẻ.

### 2.3 Luồng Phản đối xứng & Luồng Hai hướng (Hợp nhất Thực sự của "Luồng Hoa")

Theo **Goldberg & Karzanov (1996 / 2004)** và **Tutte (1967)**, dạng tổng quát hóa luồng mạng chính xác bao trùm cả Luồng cực đại chuẩn lẫn Thuật toán Cây Hoa của Edmonds là **Bài toán Luồng Phản đối xứng Nguyên Cực đại (Maximum Integer Skew-Symmetric Flow Problem — MSFP)**:

- Một **mạng phản đối xứng** (skew-symmetric network) là đồ thị có hướng $`D = (V, A)`$ đi kèm một phép đối hợp không điểm bất động $`\sigma : V \to V`$ ($`\sigma(\sigma(v)) = v`$, $`\sigma(v) \neq v`$) và phép đối hợp cung cảm sinh $`\sigma(u, v) = (\sigma(v), \sigma(u))`$ với dung lượng đối xứng $`c(\sigma(a)) = c(a)`$.
- Một luồng $`f : A \to \mathbb{Z}_{\ge 0}`$ từ nguồn $`s`$ tới đích $`t = \sigma(s)`$ gọi là **phản đối xứng** nếu $`f(\sigma(a)) = f(a)`$ với mọi cung $`a \in A`$, đồng thời thỏa mãn bảo toàn luồng tại mọi $`v \notin \{s, t\}`$.
- **Quy về từ Ghép cặp Tổng quát sang Luồng Phản đối xứng:** Thay mỗi đỉnh $`v \in V(G)`$ bằng cặp đối xứng $`v^+, v^-`$ ($`\sigma(v^+) = v^-`$). Thêm các cung $`(s, v^+)`$ và $`(v^-, t)`$ dung lượng 1. Với mỗi cạnh vô hướng $`\{u, v\} \in E(G)`$, thêm cặp cung đối xứng $`(u^+, v^-)`$ và $`(v^+, u^-)`$ dung lượng 1. Khi đó, một luồng $`s`$-$t$ phản đối xứng **nguyên** có giá trị $`2k`$ tương ứng song ánh với một bộ ghép kích thước $`k`$ trong $`G`$ (mỗi cạnh ghép $`\{u, v\}`$ mang 1 đơn vị luồng trên $`(u^+, v^-)`$ và 1 đơn vị trên $`(v^+, u^-)`$, hoàn toàn loại bỏ khả năng chu trình lẻ mang luồng bán nguyên).
- **Đường tăng & Hoa trong Mạng Phản đối xứng:** Một đường tăng hợp lệ $`P`$ từ $`s`$ tới $`t`$ trong mạng thặng dư phản đối xứng $`D_f`$ phải là đường **chính quy** (regular / rời cung đối xứng): $`P`$ không được chứa đồng thời cả cung $`a`$ lẫn cung đối xứng $`\sigma(a)`$ (tương đương $`P`$ và $`\sigma(P)`$ rời nhau về cung). Khi BFS trong $`D_f`$ phát hiện một đường đi thăm cả đỉnh $`u`$ lẫn cặp đối xứng $`\sigma(u)`$ (tạo ra chu trình lẻ tự liên hợp), thuật toán Goldberg–Karzanov thực hiện các phép **thu gọn dạng hoa** trong $`D_f`$. Nâng các pha luồng chắn kiểu Dinic lên mạng phản đối xứng cho ra thuật toán ghép cặp tổng quát độ phức tạp $`O(\lvert E \rvert \sqrt{\lvert V \rvert})`$, ngang tầm Micali–Vazirani.
- **Luồng Hai hướng (Bidirected Flows):** Một cách tương đương, mạng phản đối xứng đẳng cấu với một **đồ thị hai hướng** (bidirected graph), nơi mỗi cạnh có dấu đầu/đuôi độc lập ở hai đầu mút; ghép cặp tổng quát là trường hợp đặc biệt khi mọi cạnh gốc đều có hai "đầu" (dung lượng 1) và điều kiện tại đỉnh áp đặt $`\deg_M(v) \le 1`$.

---

## 3. Lý thuyết Hình thức & Chứng minh: Thuật toán Cây Hoa Không trọng số (`带花树`)

Theo [OI Wiki — 一般图最大匹配](https://oi-wiki.org/graph/graph-matching/general-match/), **陈胤伯 (2015)** và **Edmonds (1965)**:

### 3.1 Định nghĩa & Định lý Berge

Cho $`G = (V, E)`$ là đồ thị vô hướng đơn và $`M \subseteq E`$ là một bộ ghép.

- Một đỉnh $`v \in V`$ gọi là **đã ghép** (bão hòa / matched) nếu kề với một cạnh thuộc $`M`$, và gọi là **tự do** (chưa ghép / free) nếu ngược lại.
- Một **đường đi $`M`$-luân phiên** đi xen kẽ giữa các cạnh thuộc $`E \setminus M`$ và các cạnh thuộc $`M`$.
- Một **đường $`M`$-tăng** là một đường đi $`M`$-luân phiên đơn có hai đầu mút là hai đỉnh tự do phân biệt.

**Định lý 3.1 (Định lý Berge, 1957):** Một bộ ghép $`M`$ trong $`G`$ có lực lượng cực đại khi và chỉ khi $`G`$ không chứa đường $`M`$-tăng nào.

*Phác thảo chứng minh (theo 陈胤伯 2015 & OI Wiki):*
- ($`\Rightarrow`$) Nếu $`P`$ là đường $`M`$-tăng, hiệu đối xứng $`M' = M \oplus P`$ là một bộ ghép hợp lệ với $`\lvert M' \rvert = \lvert M \rvert + 1`$, mâu thuẫn với tính cực đại.
- ($`\Leftarrow`$) Giả sử $`M^*`$ là một bộ ghép thỏa $`\lvert M^* \rvert > \lvert M \rvert`$. Xét hiệu đối xứng $`H = M \oplus M^*`$. Mọi đỉnh trong $`H`$ đều có bậc tối đa 2, nên mỗi thành phần liên thông của $`H`$ là một đỉnh cô lập, một chu trình chẵn luân phiên giữa $`M`$ và $`M^*`$, hoặc một đường đi luân phiên. Vì $`\lvert M^* \rvert > \lvert M \rvert`$, tồn tại ít nhất một thành phần dạng đường đi có số cạnh thuộc $`M^*`$ lớn hơn hẳn số cạnh thuộc $`M`$; thành phần đó chính là một đường $`M`$-tăng trong $`G`$. $`\square`$

### 3.2 Công thức Tutte–Berge (Đối ngẫu Cực tiểu–Cực đại)

Với mọi tập con $`U \subseteq V`$, ký hiệu $`\operatorname{odd}(G - U)`$ là số thành phần liên thông của $`G - U`$ có số đỉnh **lẻ**.

```math
\nu(G) = \frac{1}{2} \min_{U \subseteq V} \bigl( \lvert V \rvert + \lvert U \rvert - \operatorname{odd}(G - U) \bigr)
```

Trong mỗi thành phần lẻ $`C`$ của $`G - U`$, ít nhất một đỉnh phải còn tự do hoặc được ghép với một đỉnh thuộc $`U`$. Do đó số đỉnh chưa ghép ít nhất là $`\operatorname{odd}(G - U) - \lvert U \rvert`$, cho ta cận trên. Thuật toán Cây Hoa của Edmonds đạt dấu bằng một cách kiến thiết khi kết thúc bằng cách chọn $`U`$ là tập các đỉnh tầng lẻ (loại `T`) trong rừng Hungary cuối cùng (sau khi thu gọn toàn bộ hoa, mỗi thành phần loại `S` đều là một thành phần lẻ của $`G - U`$).

### 3.3 Cây Luân phiên, Hoa và Định lý Thu gọn Hoa

Trong quá trình tìm kiếm BFS bắt đầu từ một đỉnh tự do $`r`$, ta xây dựng một **cây $`M`$-luân phiên** $`T`$ phân hoạch các đỉnh đã thăm thành hai loại:

- **Đỉnh chẵn / Đỉnh ngoài (loại `S` / type 1):** Đi tới được từ $`r`$ qua một đường luân phiên độ dài chẵn (bắt đầu bằng cạnh chưa ghép từ $`r`$, kết thúc bằng cạnh đã ghép). Gốc $`r`$ có loại `S`.
- **Đỉnh lẻ / Đỉnh trong (loại `T` / type 2):** Đi tới được từ $`r`$ qua một đường luân phiên độ dài lẻ (kết thúc bằng cạnh chưa ghép). Mọi đỉnh `T` $`v`$ đều được ghép với một đỉnh `S` $`\operatorname{match}(v)`$ nằm trong $`T`$.

Khi duyệt từ một đỉnh `S` $`u`$ dọc theo cạnh chưa ghép $`(u, v)`$:

1. **Trường hợp 1 ($`v`$ chưa thăm và đang tự do):** Tìm thấy đường $`M`$-tăng từ $`r`$ tới $`v`$! Tăng dọc theo đường này và kết thúc pha BFS hiện tại.
2. **Trường hợp 2 ($`v`$ chưa thăm và đã ghép với $`w = \operatorname{match}(v)`$):** Gán $`v`$ là loại `T` (cha $`u`$) và $`w`$ là loại `S`, sau đó đẩy $`w`$ vào hàng đợi BFS.
3. **Trường hợp 3 ($`v`$ đã là loại `T`):** Không làm gì (chu trình chẵn; việc thăm $`v`$ từ $`u`$ không tạo ra khả năng tiếp cận chẵn lẻ mới hay ngắn hơn).
4. **Trường hợp 4 ($`v`$ đã là loại `S` và thuộc hoa khác với $`u`$):** Cạnh $`(u, v)`$ khép kín một **chu trình lẻ** $`B`$ độ dài $`2k + 1`$ có đỉnh cao nhất trên $`T`$ là $`b = \operatorname{LCA}_T(u, v)`$ (**gốc hoa** / `花根`, vốn là một đỉnh `S`). Chu trình lẻ $`B`$ này gọi là một **bông hoa** (`花` / blossom).

**Tính chất Cốt lõi của Bông hoa $`B`$:** Vì $`B`$ có $`2k + 1`$ đỉnh và $`k`$ cạnh ghép (mọi đỉnh trong $`B \setminus \{b\}`$ đều ghép nội bộ trong $`B`$), với **mọi** đỉnh $`x \in B`$, tồn tại một đường $`M`$-luân phiên độ dài chẵn nằm hoàn toàn trong $`B`$ đi từ gốc hoa $`b`$ tới $`x`$ (chọn cung thuận hoặc ngược chiều kim đồng hồ quanh $`B`$). Hệ quả là **mọi đỉnh bên trong $`B`$ đều hành xử như một đỉnh `S`** khi đi ra khỏi $`B`$ qua các cạnh chưa ghép!

**Định lý 3.2 (Định lý Thu gọn Hoa của Edmonds, 1965):** Cho $`B`$ là một bông hoa trong $`G`$ đối với bộ ghép $`M`$, và $`G / B`$ là đồ thị thu được khi co cụm $`B`$ thành một siêu đỉnh giả $`v_B`$, cùng bộ ghép cảm sinh $`M / B = M \setminus E(B)`$. Khi đó $`G`$ chứa một đường $`M`$-tăng khi và chỉ khi $`G / B`$ chứa một đường $`(M / B)`$-tăng.

*Phác thảo chứng minh (theo 陈胤伯 2015 & OI Wiki):*
- ($`\Leftarrow`$) Giả sử $`P'`$ là đường $`(M/B)`$-tăng trong $`G / B`$. Nếu $`P'`$ không đi qua $`v_B`$, nó vốn đã là đường $`M`$-tăng trong $`G`$. Nếu $`P'`$ đi vào $`v_B`$ qua cạnh đã ghép kề với gốc hoa $`b`$ (hoặc bắt đầu tại $`b`$ nếu $`b`$ tự do) và rời khỏi $`v_B`$ qua cạnh chưa ghép $`(x, y)`$ với $`x \in B`$, ta chèn đường luân phiên **độ dài chẵn** duy nhất bên trong $`B`$ từ $`b`$ tới $`x`$. Thao tác này nâng $`P'`$ thành một đường $`M`$-tăng đơn hợp lệ trong $`G`$.
- ($`\Rightarrow`$) Giả sử $`G`$ có một đường $`M`$-tăng $`P`$. Vì cuống hoa $`S_{\text{stem}}`$ từ gốc tự do $`r`$ đến gốc hoa $`b`$ là đường luân phiên độ dài chẵn, việc thay $`M`$ bằng $`\tilde{M} = M \oplus S_{\text{stem}}`$ bảo toàn kích thước bộ ghép và biến $`b`$ thành đỉnh **tự do** trong khi $`B`$ vẫn là bông hoa! Vì $`\lvert \tilde{M} \rvert = \lvert M \rvert`$, $`G`$ vẫn có một đường $`\tilde{M}`$-tăng $`Q`$. Nếu $`Q`$ rời với $`B`$, $`Q`$ tồn tại nguyên vẹn trong $`G / B`$. Ngược lại, gọi $`w`$ là đỉnh đầu tiên của $`Q`$ nằm trong $`B`$ (bắt đầu từ một đầu mút tự do của $`Q`$ nằm ngoài $`B`$, chắc chắn tồn tại vì $`Q`$ có hai đầu mút tự do phân biệt còn $`b`$ là đỉnh tự do duy nhất trong $`B`$). Đoạn tiền tố của $`Q`$ đến $`w`$ đi vào $`B`$ qua cạnh chưa ghép và dừng tại siêu đỉnh tự do $`v_B`$ trong $`G / B`$, tạo thành đường $`(\tilde{M}/B)`$-tăng trong $`G / B`$. Tác động ngược lại $`\oplus S_{\text{stem}}`$ cho ra một đường $`(M/B)`$-tăng trong $`G / B`$. $`\square`$

### 3.4 Thu gọn Hoa Ngầm (Không Cần Dựng lại Đồ thị Tường minh)

Theo [OI Wiki — 一般图最大匹配](https://oi-wiki.org/graph/graph-matching/general-match/), các cài đặt trong lập trình thi đấu **không** dựng lại đồ thị vật lý $`G / B`$ hay bung hoa đệ quy tường minh. Thay vào đó, ta duy trì:

- `match[u]`: đỉnh đang ghép với $`u`$ (bằng 0 nếu tự do).
- `pre[u]`: liên kết đỉnh trước dọc đường luân phiên (được nối hai chiều bên trong các bông hoa!).
- `fa[u]`: đại diện DSU trỏ tới **gốc hoa** (`花根`) hiện tại của bông hoa ngoài cùng chứa $`u`$.
- `type[u]`: `0` = chưa thăm, `1` = loại `S` (chẵn), `2` = loại `T` (lẻ).
- `vis[u]` + dấu thời gian toàn cục `dfn`: cho truy vấn LCA độ phức tạp $`O(\text{kích thước hoa})`$ mà không cần khởi tạo lại mảng.

Khi gặp cạnh `S`–`S` $`(u, v)`$ với $`\operatorname{find}(u) \neq \operatorname{find}(v)`$:
1. Tính $`b = \operatorname{lca}(u, v)`$ bằng cách nhảy luân phiên đi lên từ $`\operatorname{find}(u)`$ và $`\operatorname{find}(v)`$ theo $`x \leftarrow \operatorname{find}(\operatorname{pre}[\operatorname{match}[x]])`$, đồng thời đánh dấu thời gian.
2. Gọi `blossom(u, v, b)` và `blossom(v, u, b)`:
   - Đi từ $`u`$ ngược lên $`b`$: đặt `pre[u] = v` (nối hai nhánh của chu trình lẻ để một vòng lặp tuyến tính duy nhất khi tăng đường tự động đi đúng cung chẵn quanh hoa!), hợp nhất $`u`$ và $`\operatorname{match}[u]`$ vào $`b`$ trong DSU, và **mỗi khi một đỉnh loại `T` $`w`$ bị hấp thụ vào hoa, đổi nhãn `type[w] = 1` (loại `S`) rồi đẩy $`w`$ vào hàng đợi BFS**.
   - **Bất biến Cốt yếu:** Lưu ý rằng `pre[u]` CHỈ bị ghi đè khi $`u`$ không bị mất hướng đi ngược lại cần cho việc tăng đường; cụ thể, vòng lặp `while (find(u) != b)` thực hiện `pre[u] = v; v = match[u]; if (type[v] == 2) { type[v] = 1; q.push(v); } fa[u] = fa[v] = b; u = pre[v];`. Vì ta đọc `u = pre[v]` *trước khi* ghi đè `pre[v]` ở bước lặp kế tiếp, thao tác khôi phục đường tăng `while (cur) { int nxt = match[pre[cur]]; match[cur] = pre[cur]; match[pre[cur]] = cur; cur = nxt; }` vận hành trơn tru trong $`O(\lvert V \rvert)`$ mà hoàn toàn không cần bung hoa tường minh!

### 3.5 Phân tích Độ phức tạp Thời gian

| Biến thể / Thuật toán | Độ phức tạp Thời gian | Độ phức tạp Không gian | Nguồn / Ghi chú |
| --- | --- | --- | --- |
| Cây Hoa BFS + DSU chuẩn | $`O(\lvert V \rvert^3)`$ (chặt: $`O(\lvert V \rvert \lvert E \rvert \alpha(\lvert V \rvert))`$) | $`O(\lvert V \rvert + \lvert E \rvert)`$ | OI Wiki, 陈胤伯 (2015); mỗi BFS duyệt mỗi cạnh $`O(1)`$ lần, tối đa $`\lvert V \rvert`$ hoa được thu gọn mỗi BFS |
| Khởi tạo Tham lam + Cây Hoa BFS | Cùng trường hợp xấu nhất; nhanh hơn $`5\times\text{--}10\times`$ thực tế | $`O(\lvert V \rvert + \lvert E \rvert)`$ | Ghép tham lam các cạnh rời trước để cắt giảm số pha tăng |
| Cây Hoa dựa trên nhãn của Gabow (1976) | $`O(\lvert V \rvert^3)`$ | $`O(\lvert V \rvert + \lvert E \rvert)`$ | Cấu trúc con trỏ tường minh không thu gọn đồ thị |
| Micali–Vazirani (1980) / Goldberg–Karzanov (1996) | $`O(\lvert E \rvert \sqrt{\lvert V \rvert})`$ | $`O(\lvert V \rvert + \lvert E \rvert)`$ | Các pha luồng chắn / luồng chắn phản đối xứng |
| Ma trận Tutte Đại số (Khử Gauss) | $`O(\lvert V \rvert^3)`$ (ngẫu nhiên, $`O(\lvert V \rvert^\omega)`$ Mucha–Sankowski) | $`O(\lvert V \rvert^2)`$ | 杨家齐 (2017), OI Wiki; xác suất sai số $`\le \lvert V \rvert / p`$ trên $`\mathbb{F}_p`$ |

---

## 4. Lý thuyết Hình thức & Chứng minh: Thuật toán Cây Hoa Có trọng số (`一般图最大权匹配`)

Theo [OI Wiki — 一般图最大权匹配](https://oi-wiki.org/graph/graph-matching/general-weight-match/), **陈胤伯 (2015)** và **Edmonds (1965)**:

### 4.1 Mô hình Quy hoạch Tuyến tính Nguyên thủy–Đối ngẫu

Gọi $`\mathcal{O} = \{B \subseteq V : \lvert B \rvert \ge 3, \lvert B \rvert \text{ lẻ}\}`$ là họ tất cả các tập con đỉnh có kích thước lẻ ít nhất bằng 3. Với mọi $`S \subseteq V`$, ký hiệu $`E(S)`$ là tập các cạnh có cả hai đầu mút thuộc $`S`$.

**Đa diện Ghép cặp của Edmonds (LP Nguyên thủy):**

```math
\begin{aligned}
\max \quad & \sum_{e \in E} w_e x_e \\
\text{s.t.} \quad & \sum_{e \in \delta(v)} x_e \le 1 && \forall v \in V \\
& \sum_{e \in E(B)} x_e \le \frac{\lvert B \rvert - 1}{2} && \forall B \in \mathcal{O} \\
& x_e \ge 0 && \forall e \in E
\end{aligned}
```

**LP Đối ngẫu (Thế đỉnh $`y_v`$ & Thế Tập lẻ / Hoa $`z_B`$):**

```math
\begin{aligned}
\min \quad & \sum_{v \in V} y_v + \sum_{B \in \mathcal{O}} \frac{\lvert B \rvert - 1}{2} z_B \\
\text{s.t.} \quad & y_u + y_v + \sum_{B \in \mathcal{O} : e \in E(B)} z_B \ge w_e && \forall e = (u, v) \in E \\
& y_v \ge 0 && \forall v \in V \\
& z_B \ge 0 && \forall B \in \mathcal{O}
\end{aligned}
```

*(Lưu ý: Với bài toán Ghép cặp **Hoàn hảo** Trọng số Cực đại, bỏ điều kiện $`y_v \ge 0`$; với bài toán Ghép cặp Trọng số Cực đại (không nhất thiết hoàn hảo), giữ $`y_v \ge 0`$ và dừng tăng đường khi bước cập nhật đối ngẫu chuẩn bị đẩy bất kỳ $`y_v`$ nào xuống dưới 0.)*

### 4.2 Điều kiện Bù lỏng (Complementary Slackness)

Một bộ ghép $`M`$ (với biến chỉ thị $`x_e \in \{0, 1\}`$) và bộ biến đối ngẫu $`(y, z)`$ là **đồng thời tối ưu** khi và chỉ khi chúng chấp nhận được cho cả bài toán nguyên thủy lẫn đối ngẫu và thỏa mãn:

1. **Cạnh ghép phải chặt:** Với mọi $`e = (u, v) \in M`$, độ lỏng của nó bằng 0:

```math
\operatorname{slack}(e) = y_u + y_v + \sum_{B \in \mathcal{O} : e \in E(B)} z_B - w_e = 0
```

2. **Đỉnh tự do có thế bằng 0:** Với mọi đỉnh chưa ghép $`v`$, $`y_v = 0`$ (áp dụng cho ghép cặp trọng số cực đại tổng quát; bỏ qua với ghép cặp hoàn hảo trọng số cực đại).
3. **Hoa đang hoạt động phải đầy:** Với mọi $`B \in \mathcal{O}`$ có $`z_B > 0`$, bộ ghép $`M`$ chứa đúng $`(\lvert B \rvert - 1) / 2`$ cạnh bên trong $`E(B)`$.

### 4.3 Cơ chế Thuật toán Nguyên thủy–Đối ngẫu (Thu gọn, Bước Đối ngẫu và Bung hoa)

Để tránh số bán nguyên khi cập nhật biến đối ngẫu trên cạnh `S`–`S` (nơi độ lỏng giảm với tốc độ $`2\Delta`$), hãy **nhân đôi toàn bộ trọng số cạnh** ($`w'_e = 2 w_e`$) để mọi biến đối ngẫu $`y_v, z_B`$ và mọi bước $`\Delta`$ luôn là **số nguyên 64-bit chính xác**!

Trong mỗi pha, ta phát triển một rừng Hungary gồm các **cạnh chặt** ($`\operatorname{slack}(e) = 0`$) từ tất cả các đỉnh tự do (gán nhãn `S`), đồng thời duy trì một họ phân tầng (laminar / lồng nhau) các bông hoa đang hoạt động với $`z_B > 0`$:

- **Các bông hoa cấp cao nhất** (siêu đỉnh) mang nhãn `S` (chẵn), `T` (lẻ) hoặc `Free` (chưa thăm).
- Khi không còn cạnh chặt nào có thể mở rộng rừng hay tăng đường, tính bước đối ngẫu lớn nhất hợp lệ $`\Delta = \min(\Delta_1, \Delta_2, \Delta_3, \Delta_4)`$:
  - $`\Delta_1 = \min \{ y_v : v \text{ nằm trong một hoa } S \}`$ (chỉ dùng cho ghép cặp trọng số cực đại không hoàn hảo; nếu $`\Delta = \Delta_1`$, mọi đỉnh tự do còn lại chạm $`y_v = 0`$ và thuật toán kết thúc tối ưu!).
  - $`\Delta_2 = \min \{ \operatorname{slack}(u, v) : u \in S, v \text{ là Free} \}`$ (đưa thêm cạnh mới vào đồ thị đẳng thức).
  - $`\Delta_3 = \min \{ \operatorname{slack}(u, v) / 2 : u \in S, v \in S \text{ thuộc hai hoa cấp cao nhất khác nhau} \}`$ (kích hoạt đường tăng giữa hai cây hoặc thu gọn một hoa mới).
  - $`\Delta_4 = \min \{ z_B / 2 : B \text{ là một hoa } T \text{ không tầm thường ở cấp cao nhất} \}`$ (kích hoạt **bung hoa** khi $`z_B`$ chạm 0!).
- **Cập nhật Đối ngẫu:**
  - Với mọi đỉnh $`v`$ nằm trong một hoa `S`: $`y_v \leftarrow y_v - \Delta`$.
  - Với mọi đỉnh $`v`$ nằm trong một hoa `T`: $`y_v \leftarrow y_v + \Delta`$.
  - Với mọi hoa `S` cấp cao nhất không tầm thường $`B`$: $`z_B \leftarrow z_B + 2\Delta`$.
  - Với mọi hoa `T` cấp cao nhất không tầm thường $`B`$: $`z_B \leftarrow z_B - 2\Delta`$.
- **Bung hoa (`展开`):** Khác với thuật toán không trọng số, một hoa `T` $`B`$ khi có $`z_B = 0`$ **bắt buộc phải được bung ra** thành các hoa con cấu thành nó! Một cung của chu trình lẻ (giữa đỉnh đi vào và gốc hoa $`b`$) giữ các nhãn `T`/`S` luân phiên bên trong cây, trong khi cung bù còn lại chuyển thành `Free` (chưa gán nhãn) để các bước sau có thể đi vào lại.
- **Độ phức tạp:** Sử dụng bộ đệm `slack_min` theo từng đỉnh/hoa của **Gabow–Lawler**, mỗi pha trong số $`O(\lvert V \rvert)`$ pha tăng đường chỉ thực hiện tối đa $`O(\lvert V \rvert)`$ bước cập nhật đối ngẫu, thu gọn hoa và bung hoa, đạt tổng thời gian $`O(\lvert V \rvert^3)`$ (xem [OI Wiki — 一般图最大权匹配](https://oi-wiki.org/graph/graph-matching/general-weight-match/)).

---

## 5. Phương pháp Đại số Thay thế: Ma trận Tutte & Khử Gauss

Theo **杨家齐 (2017)** (*《基于线性代数的一般图匹配》*) và [OI Wiki — 一般图最大匹配](https://oi-wiki.org/graph/graph-matching/general-match/):

### 5.1 Ma trận Tutte & Định lý Tutte

Cho đồ thị vô hướng $`G = (V, E)`$ với $`n = \lvert V \rvert`$, định nghĩa **ma trận Tutte** phản đối xứng cấp $`n \times n`$ là $`T(G)`$ trên các ẩn số độc lập $`\{x_{ij} : (i, j) \in E, i < j\}`$:

```math
T_{ij} = \begin{cases}
x_{ij} & \text{nếu } (i, j) \in E \text{ và } i < j \\
-x_{ji} & \text{nếu } (i, j) \in E \text{ và } i > j \\
0 & \text{ngược lại}
\end{cases}
```

**Định lý 5.1 (Tutte 1947 / Lovász 1979):**
1. $`G`$ có bộ ghép hoàn hảo khi và chỉ khi $`\det(T(G)) \not\equiv 0`$ dưới dạng đa thức.
2. Tổng quát hơn, kích thước bộ ghép cực đại của $`G`$ thỏa mãn:

```math
\nu(G) = \frac{1}{2} \operatorname{rank}(T(G))
```

### 5.2 Thuật toán Ngẫu nhiên $`O(\lvert V \rvert^3)`$ (Schwartz–Zippel)

- Thay mỗi ẩn số $`x_{ij}`$ bằng một phần tử ngẫu nhiên đều trong một trường nguyên tố lớn $`\mathbb{F}_p`$ (ví dụ $`p = 998244353`$ hoặc $`10^9 + 7`$).
- Theo **Bổ đề Schwartz–Zippel**, $`\operatorname{rank}(T_{\text{rand}}) = 2\nu(G)`$ với xác suất ít nhất $`1 - n / p`$.
- Tính hạng bằng khử Gauss mất thời gian $`O(n^3)`$ và chỉ khoảng 25 dòng mã — ngắn gọn hơn rất nhiều so với Cây Hoa khi chỉ cần **kích thước** bộ ghép cực đại (hoặc kiểm tra sự tồn tại của bộ ghép hoàn hảo).
- **Khôi phục bộ ghép thực tế (Rabin–Vazirani / Mucha–Sankowski):** Duy trì $`T^{-1}`$ của một ma trận con chính không suy biến cực đại; nếu $`e = (u, v) \in E`$ có $`(T^{-1})_{uv} \neq 0`$, thì $`G - \{u, v\}`$ vẫn có bộ ghép hoàn hảo, và việc cập nhật $`T^{-1}`$ qua công thức hạng 2 Sherman–Morrison / phần bù Schur mất $`O(n^2)`$ cho mỗi cạnh ghép (tổng cộng $`O(n^3)`$).

---

## 6. Các Phép Quy về & Mô hình hóa bằng Gadget Kinh điển (Luồng & Ghép cặp Tổng quát)

1. **Quy về $`b`$-Matching / $`f`$-Factor Tổng quát sang 1-Matching (Gadget của Tutte):**
   - Để áp đặt $`\deg_M(v) \le b(v)`$ trên đồ thị tổng quát $`G`$, thay mỗi đỉnh $`v`$ bằng $`b(v)`$ bản sao, và thay mỗi cạnh $`e = (u, v)`$ (giới hạn bội tối đa 1) bằng gadget cạnh gồm 2 đỉnh $`e_u \text{---} e_v`$ nối tới toàn bộ $`b(u)`$ bản sao của $`u`$ và toàn bộ $`b(v)`$ bản sao của $`v`$.
   - *Đường tắt khi $`b(v) = 2`$ ở một phía (CF 1089B Bimatching):* Mỗi hiệp sĩ $`u`$ cần nhảy với 2 quý cô được tách thành hai đỉnh $`u_1, u_2`$ nối với nhau bằng một cạnh nội bộ $`(u_1, u_2)`$, trong đó cả $`u_1, u_2`$ đều nối tới mọi quý cô tương thích. Mỗi hiệp sĩ không ghép đủ đóng góp 1 cạnh ghép nội bộ $`(u_1, u_2)`$, còn hiệp sĩ ghép được với 2 quý cô đóng góp 2 cạnh (lợi ích ròng +1). Tối đa hóa kích thước bộ ghép tổng quát đồng nghĩa tối đa hóa số hiệp sĩ ghép được với 2 quý cô!
2. **Gadget Tam giác Chẵn lẻ Sức chứa 3 (`[WC2016] 挑战NPC` — Luogu P4258):**
   - Mỗi giỏ chứa được tối đa 3 quả bóng, và một giỏ gọi là "nửa rỗng" nếu nó chứa $`\le 1`$ quả bóng.
   - Mô hình hóa mỗi giỏ $`j`$ thành một **tam giác (3-clique)** $`\{j_1, j_2, j_3\}`$, và nối mỗi quả bóng $`i`$ tới cả 3 đỉnh $`j_1, j_2, j_3`$ của mọi giỏ $`j`$ tương thích.
   - Nếu giỏ $`j`$ nhận $`k \in \{0, 1, 2, 3\}`$ quả bóng:
     - $`k = 0`$ hoặc $`k = 1`$: $`3 - k \ge 2`$ đỉnh còn lại của tam giác vẫn tạo được 1 cạnh ghép nội bộ!
     - $`k = 2`$ hoặc $`k = 3`$: còn lại $`3 - k \le 1`$ đỉnh, tạo ra 0 cạnh ghép nội bộ!
   - Do đó, bất kỳ bộ ghép nào bão hòa toàn bộ $`N`$ quả bóng đều có tổng kích thước bằng $`N + (\text{số giỏ nửa rỗng})`$, quy trực tiếp bài toán Olympiad này về Ghép cặp Cực đại trên Đồ thị Tổng quát không trọng số!
3. **Quy về Bài toán Người đưa thư Trung Hoa / $`T`$-Join Trọng số Cực tiểu:**
   - Tìm tập cạnh có tổng trọng số nhỏ nhất sao cho tập đỉnh bậc lẻ đúng bằng tập $`T`$ kích thước chẵn cho trước được quy về: tìm đường đi ngắn nhất giữa mọi cặp đỉnh trong $`T`$ rồi chạy **Ghép cặp Hoàn hảo Trọng số Cực tiểu** (Cây Hoa Có trọng số với trọng số đổi dấu) trên đồ thị đầy đủ dựng trên $`T`$.

---

## 7. Danh sách Rào chắn Lỗi & Kiểm tra Kỹ thuật (Tối ưu cho Hồ sơ `WRONG_ANSWER`)

Do lỗi không AC chiếm ưu thế của người dùng là `WRONG_ANSWER` (52/126), đây là những nguyên nhân gây lỗi có tác động lớn nhất khi cài đặt Cây Hoa / Luồng:

1. **Quên đẩy lại các đỉnh `T` đã đổi nhãn vào hàng đợi:** Khi thu gọn một hoa, mọi đỉnh loại `T` (`type[v] == 2`) trên chu trình lẻ BẮT BUỘC phải đổi thành `type[v] = 1` (loại `S`) và đẩy vào hàng đợi BFS. Bỏ sót thao tác này sẽ bỏ lỡ các đường tăng thoát ra từ những đỉnh vốn là `T`.
2. **Làm hỏng thứ tự cập nhật `pre[]` khi thu gọn hoa:** Trong `blossom(u, v, b)`, phải bước `u = pre[v]` *sau* `v = match[u]` và *trước khi* sửa `pre[v]`. Khi gọi `blossom(u, v, b)` và `blossom(v, u, b)` theo cả hai phía, cần tính `b = lca(u, v)` đúng một lần *trước khi* thay đổi bất kỳ `fa[]` hay `pre[]` nào.
3. **Không nén đường đi hoặc dùng `find()` cũ trong LCA:** Luôn gọi `u = find(u)` bên trong `lca(u, v)` và `blossom()`, đồng thời đặt lại `fa[i] = i`, `type[i] = 0`, `pre[i] = 0` ở đầu mỗi pha BFS (chỉ `match[]` được giữ lại qua các pha).
4. **Tràn số nguyên & Số bán nguyên trong Cây Hoa Có trọng số:** Luôn nhân đôi trọng số cạnh (`2LL * w`) và lưu `y[]`, `z[]`, `slack` bằng `int64_t` (`long long`) để triệt tiêu sai số dấu phẩy động và bước đối ngẫu `0.5`.
5. **Chỉ số bắt đầu từ 1 so với 0 (Giá trị lính canh `0` = Tự do):** Dùng `0` làm "chưa ghép / không có cha" đòi hỏi đỉnh đánh số từ `1..n`. Trộn dữ liệu đầu vào đánh số từ 0 mà không cộng dịch sẽ gây vòng lặp vô hạn trong `lca()` hoặc `augment()`.
6. **Kiểm thử đối chiếu ngẫu nhiên với Duyệt vét cạn / Ma trận Tutte:** Trước khi nộp bài cài đặt Cây Hoa, hãy đối chiếu `match_size` trên 1.000 đồ thị nhỏ ngẫu nhiên ($`n \le 12`$) với Quy hoạch động trạng thái bit (`O(2^n n)`) hoặc hạng ma trận Tutte ngẫu nhiên, đồng thời kiểm tra mọi cạnh đầu ra thỏa `match[match[u]] == u` và `(u, match[u]) \in E`.

---

## 8. Bộ Bài tập Chủ đề Đã Xác minh (Codeforces, Luogu, QOJ)

Toàn bộ mã bài Codeforces dưới đây (`1423B`, `546E`, `498C`, `1089B`, `1404E`) đã được đối chiếu với `data/cf_profile.json` (`solved_problem_ids`) với **độ giao bằng 0**.

| Cấp độ | Nền tảng & Bài tập | Rating / Độ khó | Biến thể / Kỹ thuật Kiểm tra | Gợi ý Khởi đầu 1 Dòng (Không Tiết lộ Lời giải) |
| --- | --- | --- | --- | --- |
| Nền tảng | [Luogu P6113 — 【模板】一般图最大匹配](https://www.luogu.com.cn/problem/P6113) | 省选/NOI− (Template) | Thuật toán Cây Hoa của Edmonds không trọng số (`带花树`), $`n \le 1000, m \le 5 \times 10^4`$ | Cài đặt thu gọn hoa BFS + DSU với khởi tạo tham lam và LCA gắn dấu thời gian. |
| Nền tảng | [QOJ #898 — Bipartite Graph Maximum Matching](https://qoj.ac/problem/898) | Petrozavodsk (Foundational) | Đường cơ sở Dinic / Hopcroft–Karp dung lượng đơn vị so với ghép cặp tổng quát | So sánh luồng mạng đơn vị $`O(\lvert E \rvert \sqrt{\lvert V \rvert})`$ với cơ chế ghép cặp đồ thị tổng quát. |
| Nền tảng | [QOJ #899 — General Graph Maximum Matching](https://qoj.ac/problem/899) | Petrozavodsk (Template) | Ghép cặp Tổng quát không trọng số (Cây Hoa hoặc khôi phục ma trận Tutte) | Kiểm thử đồng thời mã mẫu Cây Hoa BFS và kiểm tra hạng Tutte $`O(n^3)`$ trên đồ thị dày chu trình lẻ. |
| Mục tiêu Cốt lõi | [CF 1423B — Valuable Paper](https://codeforces.com/problemset/problem/1423/B) | CF 1900 | Tìm kiếm nhị phân theo trọng số cổ chai + Ghép cặp Hai phía bằng Luồng Dinic | Tìm kiếm nhị phân thời gian xây đường tối đa cho phép và kiểm tra xem có tồn tại bộ ghép hoàn hảo hay không. |
| Mục tiêu Cốt lõi | [CF 546E — Soldier and Traveling](https://codeforces.com/problemset/problem/546/E) | CF 2100 | Mô hình hóa Luồng cực đại tách đỉnh (tầng hai phía `before` $`\to`$ `after`) | Tách mỗi thành phố thành bản sao ban đầu và bản sao cuối, sau đó kiểm tra tổng luồng có bằng tổng số binh sĩ không. |
| Mục tiêu Cốt lõi | [CF 498C — Array and Operations](https://codeforces.com/problemset/problem/498/C) | CF 2100 | $`b`$-Matching hai phía phân tích thừa số nguyên tố qua Luồng cực đại | Phân tích mỗi số theo số mũ nguyên tố và nhận xét mọi cặp chỉ số hợp lệ đều nối một chỉ số lẻ với một chỉ số chẵn. |
| Nâng cao | [CF 1089B — Bimatching](https://codeforces.com/problemset/problem/1089/B) | CF 2400 | Quy về gadget $`b`$-Matching ($`b(u)=2`$) sang Ghép cặp Tổng quát không trọng số (Cây Hoa) | Tách mỗi hiệp sĩ thành hai đỉnh nối nhau để hiệp sĩ ghép với 2 quý cô tạo lợi ích ròng +1 so với cạnh nội bộ. |
| Nâng cao | [CF 1404E — Bricks](https://codeforces.com/problemset/problem/1404/E) | CF 2400 | Tập độc lập cực đại trên lưới qua đối ngẫu Ghép cặp Hai phía / Luồng cực đại | Mô hình hóa các biên chung giữa hai ô đen kề nhau thành đỉnh và cấm các góc chữ L xung đột nhờ Định lý König. |
| Nâng cao | [Luogu P4258 — [WC2016] 挑战NPC](https://www.luogu.com.cn/problem/P4258) | 省选/NOI− (WC2016) | Quy về gadget tam giác chẵn lẻ sức chứa 3 sang Cây Hoa không trọng số | Thay mỗi giỏ bằng một 3-clique để giỏ nhận $`\le 1`$ quả bóng tự động thu thêm một cạnh ghép nội bộ. |
| Nâng cao | [Luogu P6699 — 【模板】一般图最大权匹配](https://www.luogu.com.cn/problem/P6699) | NOI/NOI+/CTS | Thuật toán Cây Hoa Có trọng số của Edmonds (Nguyên thủy–Đối ngẫu, $`O(\lvert V \rvert^3)`$) | Nhân đôi toàn bộ trọng số cạnh để giữ thế đỉnh và thế hoa nguyên, đồng thời bung hoa `T` khi $`z_B = 0`$. |
| Nâng cao | [QOJ #900 — General Weighted Matching](https://qoj.ac/problem/900) | Petrozavodsk (Stretch) | Bài chuẩn Cây Hoa Có trọng số (hoa lồng nhau + trọng số âm/bằng 0) | Kiểm thử đối chiếu thao tác bung hoa và điều kiện dừng sớm `y_v >= 0` cho ghép cặp trọng số cực đại không hoàn hảo. |
