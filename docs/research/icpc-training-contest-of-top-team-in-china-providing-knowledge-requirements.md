# Ghi chú Nghiên cứu: Các kỳ thi Huấn luyện ICPC của Các đội Hàng đầu Trung Quốc & Hệ thống Yêu cầu Kiến thức

> **Chủ đề:** Các kỳ thi huấn luyện ICPC của các đội tuyển hàng đầu tại Trung Quốc và hệ thống yêu cầu kiến thức (khảo sát chuyên sâu từ nguồn sơ cấp)
> **Phạm vi:** Hệ sinh thái huấn luyện của Đại học Thanh Hoa (THU), Đại học Bắc Kinh (PKU), Đại học Giao thông Thượng Hải (SJTU), Đại học Chiết Giang (ZJU) và các trường đại học hàng đầu khác về ICPC/CCPC tại Trung Quốc; các hệ thống kỳ thi huấn luyện trọng điểm; khung kiến thức phân tầng hoàn chỉnh; tuyển tập Luận văn Đội tuyển Quốc gia Trung Quốc (国家集训队论文); kho lưu trữ kỳ thi và bài tập đã xác minh trên Codeforces, Luogu và QOJ; cùng đối chiếu với hệ thống quốc tế.

---

## 1. Hệ sinh thái các Đội tuyển ICPC Đại học Hàng đầu Trung Quốc & Các Hệ thống Kỳ thi Huấn luyện

Hệ sinh thái lập trình thi đấu bậc đại học của Trung Quốc tạo thành một chuỗi đào tạo cường độ cao liên tục, bắt đầu từ **Khung chương trình NOI của CCF (NOI大纲)** (`https://www.noi.cn/`) đi qua các đội tuyển đại học tinh hoa (Thanh Hoa, Bắc Kinh, SJTU, ZJU, Phúc Đán, NJU, USTC, HDU) hướng tới ICPC Asia East Continent Final (EC-Final), CCPC Final và ICPC World Finals.

### 1.1 Các Chương trình ICPC Đại học Hàng đầu Trung Quốc & Đặc trưng Đào tạo

| Trường đại học | Chương trình / Truyền thống chủ lực | Thế mạnh thuật toán đặc trưng | Kỳ thi & Tài liệu tiêu biểu |
| --- | --- | --- | --- |
| Đại học Thanh Hoa (THU / 清华大学) | Lớp Diêu (Yao Class / 姚班), Hiệp hội Thuật toán Sinh viên, nguồn tuyển Huy chương Vàng NOI/IOI | Lý thuyết toán học sâu, đa thức & hàm sinh, thuật toán xâu nâng cao, hình học tính toán, lý thuyết trò chơi | THUPC (Tsinghua University Programming Contest), ra đề cho Universal Cup & NowCoder Multi-Uni |
| Đại học Bắc Kinh (PKU / 北京大学) | Trường EECS / Lớp Turing (图灵班), di sản POJ | Suy luận toán học, ô-tô-mát xâu, tốc độ giải bài cân bằng, Segment Tree Beats | PKUCPC, các chặng Universal Cup Bắc Kinh/Trung Quốc, ra đề cho NowCoder Multi-Uni |
| Đại học Giao thông Thượng Hải (SJTU / 上海交通大学) | Lớp ACM (ACM班, do GS. Du Dũng / 俞勇 sáng lập), nhiều lần vô địch ICPC World Finals | Thư viện mẫu C++ chuẩn kỹ thuật cao (SJTU Team Notebook / "Sách Đỏ"), luồng trên mạng, cấu trúc dữ liệu vững chắc, kỷ luật thi đấu nhóm 5 giờ nghiêm ngặt | SJTU ACM Template, ra đề cho Multi-Uni & CCPC/ICPC |
| Đại học Chiết Giang (ZJU / 浙江大学) | Di sản ZOJ, nguồn tuyển OI tỉnh Chiết Giang | Tối ưu hóa quy hoạch động, mô hình hóa đồ thị, hình học tính toán, độ chính xác khi cài đặt | Các kỳ thi cấp tỉnh/trường của ZJU, ra đề cho NowCoder & HDU Multi-Uni |
| Các trường mạnh tương đương (Phúc Đán, NJU, USTC, HDU, Bắc Hàng, HIT, UESTC) | Đơn vị đăng cai khu vực & liên minh đa trường đại học | Độ phủ khu vực rộng, hạ tầng huấn luyện mùa hè, cầu nối từ vòng khu vực đến World Finals | HDU Multi-University Training, các vòng khu vực ICPC Nam Kinh / Cáp Nhĩ Tân / Thành Đô / Thẩm Dương / Hàng Châu / Côn Minh |

### 1.2 Các Hệ thống Kỳ thi Huấn luyện ICPC Trọng điểm tại Trung Quốc

Các đội tuyển hàng đầu Trung Quốc không phụ thuộc vào một tệp PDF giáo trình tĩnh duy nhất; thay vào đó, **yêu cầu kiến thức thực tế (de facto)** của họ được định hình và nâng chuẩn liên tục thông qua năm hệ thống kỳ thi đan xen:

1. **The Universal Cup (`https://ucup.ac/` tổ chức trên `https://qoj.ac/`):**
   - Các chặng huấn luyện quốc tế chuẩn ICPC kéo dài 5 giờ hằng tuần trên QOJ (Qingyu Online Judge), trong đó một tỷ lệ lớn đề thi do các đại học hàng đầu và điểm thi khu vực tại Trung Quốc đóng góp (ví dụ: Cáp Nhĩ Tân, Thành Đô, Nam Kinh, Hàng Châu, Bắc Kinh, Tây An, Vũ Hán, Tế Nam, Thẩm Dương, Quảng Châu, Trùng Khánh, Thượng Hải).
   - Chuẩn hóa trực tiếp theo độ khó World Finals và EC-Final, thường xuyên đòi hỏi kỹ thuật lai ghép (ví dụ: SAM + cấu trúc dữ liệu, đối ngẫu quy hoạch tuyến tính + luồng, chuỗi lũy thừa hình thức + tổ hợp).
2. **Các Trại Huấn luyện Liên trường Mùa hè (暑期多校联合训练):**
   - **NowCoder Multi-University Training (牛客暑期多校训练营, `https://ac.nowcoder.com/`):** 10 vòng thi đầy đủ 5 giờ (mỗi vòng 10–13 bài) vào mỗi mùa hè, do các thí sinh đoạt huy chương IOI/ICPC World Finals (đang thi đấu hoặc đã giải nghệ) từ THU, PKU, SJTU, ZJU, NJU và Phúc Đán biên soạn. Mỗi vòng đều có lời giải PDF chính thức và bài giảng đi kèm.
   - **HDU Multi-University Training (杭电多校联合训练):** 10 vòng thi đầy đủ 5 giờ mỗi mùa hè, theo truyền thống đóng vai trò trại hiệu chuẩn cường độ cao chủ lực cho trình độ khu vực và Huy chương Vàng giữa các trường đại học Trung Quốc.
3. **Hệ thống Giải Vô địch Quốc nội & Các kỳ thi Mở rộng:**
   - **ICPC Asia East Continent Final (EC-Final)** và **ICPC Asia China Regionals** (Thành Đô, Nam Kinh, Thẩm Dương, Côn Minh, Hàng Châu, Thượng Hải, Hợp Phì, Tây An).
   - **CCPC (China Collegiate Programming Contest) Final & Regionals** (Cáp Nhĩ Tân, Tế Nam, Tần Hoàng Đảo, Quế Lâm, v.v.).
   - **THUPC** (Thanh Hoa) và **PKUCPC** (Bắc Kinh) — các kỳ thi mở rộng giàu tính sáng tạo, kết hợp chiều sâu thuật toán cổ điển với các bài toán kiến thiết (constructive) và tương tác (interactive) phi chuẩn.
4. **Trại Huấn luyện Tinh hoa & Thi đấu Tập huấn Đội tuyển Quốc gia (集训队互测 / CTT / Petrozavodsk / Trại ByteDance & Huawei):**
   - **Petrozavodsk Programming Camps**, **ByteDance-Moscow Workshops**, và các **Trại huấn luyện ICPC do Huawei tài trợ** (phần lớn được lưu trữ trên `https://qoj.ac/contests`).
   - **China National Team Joint Contests (CTT / 集训队互测):** Các kỳ thi tuyển chọn đội tuyển quốc gia IOI bậc trung học, nơi các bài toán và luận văn sẽ đi thẳng vào hệ thống huấn luyện ICPC đại học chỉ sau 1–2 năm.
5. **Quy trình Vận hành Huấn luyện của các Đội tuyển Hàng đầu Trung Quốc:**
   - **Thi thử 5 giờ — 3 người — 1 máy tính (VP):** Tuân thủ chặt chẽ luật phạt thời gian ICPC, điều phối thời gian dùng máy và sử dụng Tài liệu Tham khảo Đội tuyển in giấy (TRD / 模板库, thường giới hạn 25 trang).
   - **Hậu kiểm & Giải bù Bắt buộc (强制补题):** Mọi bài toán chưa giải được trong kỳ thi đều phải được phân tích và cài đặt lại sau giờ thi; từng thành viên duy trì trình độ cá nhân tương đương Codeforces Grandmaster / International Grandmaster (2400–2800+) hoặc AtCoder Đỏ/Cam song song với các buổi VP đồng đội.
   - **Chuyên môn hóa Vai trò trên Nền tảng Chung:** Cả 3 thành viên đều làm chủ các thuật toán cốt lõi ở Tầng 1 và Tầng 2, đồng thời chuyên sâu theo các trụ cột Tầng 3 (thường gồm: Vai trò A = Cấu trúc dữ liệu & Xâu; Vai trò B = Toán học, Đa thức & Lý thuyết trò chơi; Vai trò C = Đồ thị, Luồng, Hình học & Cài đặt phức tạp).

---

## 2. Ma trận Yêu cầu Kiến thức Toàn diện (Khung chương trình Phân tầng)

Tổng hợp từ **OI Wiki (`https://oi-wiki.org/`)**, **Khung chương trình NOI của CCF (`NOI大纲`)**, **NowCoder/HDU Multi-University Training 2024–2025**, **các chặng Trung Quốc của Universal Cup**, và **Luận văn Đội tuyển Quốc gia Trung Quốc**, yêu cầu kiến thức của các đội tuyển ICPC hàng đầu Trung Quốc được chia thành ba tầng lũy tiến trên chín lĩnh vực thuật toán:

- **Tầng 1 — Nền tảng Vòng khu vực (CF 1400–1800 / Đồng–Bạc ICPC):** Bắt buộc đối với cả 3 thành viên với tỷ lệ lỗi gần như bằng 0 và tốc độ cài đặt nhanh.
- **Tầng 2 — Cốt lõi Huy chương Vàng Khu vực & Multi-Uni (CF 1900–2400 / Vàng ICPC Khu vực):** Bộ công cụ chuẩn mực xuất hiện ở các bài trung bình đến khó của vòng khu vực ICPC/CCPC và các vòng NowCoder/HDU Multi-University.
- **Tầng 3 — Tinh hoa EC-Final, Universal Cup & World Finals (CF 2500–3500+ / Vàng–Vô địch):** Các chuyên đề tiên phong lấy trọng tâm từ Luận văn Đội tuyển Quốc gia Trung Quốc, các trại QOJ/Petrozavodsk và chung kết THUPC/EC-Final.

### 2.1 Kỹ thuật Ngôn ngữ, C++23 & Tối ưu hóa Hằng số

| Tầng | Kiến thức & Kỹ thuật Yêu cầu | Ghi chú Độ phức tạp / Hiệu năng | Tài liệu OI Wiki |
| --- | --- | --- | --- |
| Tầng 1 | Cú pháp lõi C++17/20/23, STL (`vector`, `set`, `map`, `priority_queue`, `bitset`), bộ so sánh tùy chỉnh, nhập xuất nhanh (`cin.tie(nullptr)` / bộ đệm `fread`) | Giới hạn thời gian (TL) chặt trên HDU/NowCoder/QOJ đòi hỏi tránh `endl` và cấp phát bộ nhớ dư thừa | `https://oi-wiki.org/contest/io/` |
| Tầng 2 | GNU `pb_ds` (`gp_hash_table`, `tree` thống kê thứ tự), `__int128_t`, song song mức từ máy bằng bitset (`O(n/w)` với $w = 64$), bộ cấp phát vùng nhớ tĩnh (memory pool) cho cây nhiều con trỏ | Tăng tốc bằng bitset đưa $`O(n^3)`$ về $`O(n^3 / w)`$ | `https://oi-wiki.org/lang/csl/` |
| Tầng 3 | Biểu diễn đồ thị mảng phẳng thân thiện bộ nhớ đệm (CSR / forward star), khử phép chia modulo Barrett / Montgomery, vòng lặp không rẽ nhánh (branchless), băm ngẫu nhiên chống hack (`splitmix64`) | Thiết yếu cho các bài $`O(n \log^2 n)`$, đa thức hoặc Ynoi với TL chặt 1–2 giây | `https://oi-wiki.org/contest/io/` |

### 2.2 Thuật toán Cơ bản, Kỹ thuật Ngoại tuyến (Offline) & Chia để trị

| Tầng | Kiến thức & Kỹ thuật Yêu cầu | Độ phức tạp Chuẩn | Tài liệu OI Wiki |
| --- | --- | --- | --- |
| Tầng 1 | Phân tích tiệm cận, lập luận hoán đổi tham lam (exchange arguments), hai con trỏ, tìm kiếm nhị phân/tam phân, gặp nhau ở giữa (meet-in-the-middle), nén tọa độ | $`O(n \log n)`$, $`O(2^{n/2})`$ | `https://oi-wiki.org/basic/complexity/` |
| Tầng 2 | **Chia để trị CDQ (CDQ Divide-and-Conquer)** (thứ tự bộ phận 3 chiều ngoại tuyến, tách phụ thuộc chuyển trạng thái DP), **Tìm kiếm nhị phân song song (整体二分)**, đường quét ngoại tuyến (sweep-line) | $`O(n \log^2 n)`$ | `https://oi-wiki.org/misc/cdq-divide/` |
| Tầng 3 | **Chia để trị theo trục thời gian trên cây phân đoạn (线段树分治)** kết hợp Rollback DSU cho liên thông động ngoại tuyến, quy hoạch phân thức 0-1 (0-1 fractional programming), SMAWK / tìm kiếm ma trận đơn điệu | $`O(q \log q \log n)`$ | `https://oi-wiki.org/misc/offline/` |

### 2.3 Cấu trúc Dữ liệu

| Tầng | Kiến thức & Kỹ thuật Yêu cầu | Độ phức tạp Chuẩn | Tài liệu OI Wiki |
| --- | --- | --- | --- |
| Tầng 1 | Ngăn xếp/hàng đợi đơn điệu, DSU (nén đường đi + gộp theo hạng), Bảng thưa (Sparse Table / RMQ), Cây Fenwick (BIT), Cây phân đoạn cơ bản có cập nhật lười | $`O(\log n)`$ cập nhật/truy vấn, $`O(1)`$ RMQ tĩnh | `https://oi-wiki.org/ds/seg/` |
| Tầng 2 | Cây phân đoạn bền vững (Persistent Segment Tree / Chairman Tree / 主席树), Gộp & Tách cây phân đoạn (Merging & Splitting), Phân rã nặng-nhẹ (HLD), Phân rã trọng tâm (Centroid Decomposition / 点分治), DSU trên cây (启发式合并 / Sack), Treap / Splay, Thuật toán Mo (trên mảng, có cập nhật, trên cây) | $`O(\log n)`$ bền vững/gộp; $`O(n \sqrt{q})`$ Mo; $`O(n \log n)`$ DSU trên cây | `https://oi-wiki.org/ds/persistent-seg/` |
| Tầng 3 | **Segment Tree Beats (吉司机线段树)** (thao tác đoạn `chmin`/`chmax` + cực trị lịch sử), **Link-Cut Tree (LCT)**, **Cây tìm kiếm nhị phân cân bằng toàn cục (Global Balanced BST / 全局平衡二叉树)**, Cây lồng cây (Tree-in-Tree / 树套树), KD-Tree, Cây Descartes (Cartesian Tree), Cây cân bằng trọng số & Cấu trúc dữ liệu dưới-log (sub-log DS) | Segment Tree Beats: $`O((n+q)\log n)`$ hoặc $`O((n+q)\log^2 n)`$ khấu hao; LCT: $`O(\log n)`$ khấu hao | `https://oi-wiki.org/ds/seg-beats/` và `https://oi-wiki.org/ds/lct/` |

### 2.4 Quy hoạch Động & Tối ưu hóa Cấu trúc

| Tầng | Kiến thức & Kỹ thuật Yêu cầu | Độ phức tạp Chuẩn | Tài liệu OI Wiki |
| --- | --- | --- | --- |
| Tầng 1 | DP tuyến tính, Balô (0/1, không giới hạn, có giới hạn dùng tách nhị phân/hàng đợi đơn điệu), DP đoạn, DP trên cây (đổi gốc / 换根 DP), DP trạng thái bit (Bitmask DP), DP chữ số (Digit DP) | Tùy bài toán | `https://oi-wiki.org/dp/` |
| Tầng 2 | Tối ưu hóa bằng hàng đợi đơn điệu, **Kỹ thuật bao lồi (Convex Hull Trick / 斜率优化)** & Cây phân đoạn Li Chao, **Bất đẳng thức tứ giác / tối ưu Knuth / DP chia để trị**, **SOS DP** (Biến đổi Zeta/Möbius nhanh), DP mặt cắt gãy (Plug / Broken-Profile DP / 插头 DP), DP xác suất & kỳ vọng | $`O(n^2) \to O(n \log n)`$ hoặc $`O(n)`$; SOS DP $`O(n 2^n)`$ | `https://oi-wiki.org/dp/opt/` |
| Tầng 3 | **Slope Trick** (hàm lồi tuyến tính từng khúc bằng hai heap), **Tìm kiếm nhị phân WQS / Aliens Trick** (thư giãn Lagrange cho ràng buộc chọn đúng $k$ phần tử), **Quy hoạch động động (Dynamic DP / DDP)** qua HLD + cây phân đoạn ma trận hoặc Global Balanced BST, DP trên DP (Automaton DP), DP tổng Minkowski | WQS thêm nhân tử $`O(\log V)`$; DDP $`O(\log^2 n)`$ hoặc $`O(\log n)`$ mỗi cập nhật điểm | `https://oi-wiki.org/dp/opt/slope/` và `https://oi-wiki.org/dp/opt/quadrangle/` |

### 2.5 Lý thuyết Đồ thị, Luồng trên Mạng & Tối ưu hóa Tổ hợp

| Tầng | Kiến thức & Kỹ thuật Yêu cầu | Độ phức tạp Chuẩn | Tài liệu OI Wiki |
| --- | --- | --- | --- |
| Tầng 1 | BFS/DFS, Sắp xếp Tô-pô, Dijkstra, Bellman-Ford/SPFA, Floyd-Warshall, Cây khung nhỏ nhất Kruskal/Prim, LCA (Nhảy nhị phân / Euler Tour), Thành phần liên thông mạnh Tarjan SCC, Cầu & Khớp | Dijkstra $`O((V+E)\log V)`$; Tarjan $`O(V+E)`$ | `https://oi-wiki.org/graph/shortest-path/` |
| Tầng 2 | **2-SAT**, Thành phần song liên thông (BCC) & **Cây khối-cắt (Block-Cut Tree / 圆方树)**, Cây ảo (Virtual Tree / 虚树), Đường đi/Chu trình Euler, **Tối ưu hóa dựng đồ thị bằng cây phân đoạn (线段树优化建图)**, Luồng cực đại (**Dinic / ISAP**), Lát cắt cực tiểu & Chọn dự án (最大权闭合子图), Luồng cực đại chi phí cực tiểu (SSP với thế năng Johnson), Ghép cặp đồ thị hai phía (Hopcroft-Karp / Kuhn-Munkres) | Dinic $`O(V^2 E)`$ tổng quát, $`O(E\sqrt{V})`$ mạng đơn vị; KM $`O(V^3)`$ | `https://oi-wiki.org/graph/flow/` |
| Tầng 3 | Luồng tuần hoàn có cận dưới/cận trên (上下界网络流), **HLPP (Highest Label Preflow-Push)**, **Cây thống trị (Dominator Tree / 支配树, Lengauer-Tarjan)**, Ghép cặp đồ thị tổng quát (**Thuật toán Edmonds Blossom**), **Lát cắt cực tiểu toàn cục Stoer-Wagner**, Đồ thị xương rồng (Cactus Graphs), **Giao hai matroid (Matroid Intersection / 拟阵交)**, **Đối ngẫu quy hoạch tuyến tính (线性规划对偶)** & Đơn hình (Simplex) | Lengauer-Tarjan $`O((V+E)\log V)`$; Blossom $`O(V^3)`$; Matroid Intersection $`O(r^2 n)`$ lần gọi oracle | `https://oi-wiki.org/graph/dominator-tree/` và `https://oi-wiki.org/graph/flow/min-cost/` |

### 2.6 Thuật toán Xâu

| Tầng | Kiến thức & Kỹ thuật Yêu cầu | Độ phức tạp Chuẩn | Tài liệu OI Wiki |
| --- | --- | --- | --- |
| Tầng 1 | Hàm tiền tố (KMP), Thuật toán Z (Extended KMP), Thuật toán Manacher, Trie, Băm đa thức kép/ba với cơ số ngẫu nhiên | $`O(n)`$ tuyến tính | `https://oi-wiki.org/string/kmp/` |
| Tầng 2 | **Ô-tô-mát Aho-Corasick (AC 自动机)** + DP trên cây Fail, **Mảng hậu tố (Suffix Array / SA)** + Kasai LCP + RMQ, Biểu diễn vòng tối thiểu (Minimal String Rotation / 最小表示法) | SA $`O(n \log n)`$ hoặc $`O(n)`$ (SA-IS); AC $`O(\sum \lvert s_i \rvert \cdot \lvert \Sigma \rvert)`$ | `https://oi-wiki.org/string/sa/` |
| Tầng 3 | **Ô-tô-mát hậu tố (SAM)** & **SAM Tổng quát (广义 SAM)** + tập Right / Gộp cây phân đoạn, **Ô-tô-mát đối xứng (PAM / 回文自动机)**, Cây hậu tố (Ukkonen), **Phân tích Lyndon (Duval)** & **Định lý Runs** (Main-Lorentz / Lyndon runs), Cây hậu tố cân bằng (Suffix Balanced Tree) | SAM / PAM / Duval: $`O(n)`$ hoặc $`O(n \log \lvert \Sigma \rvert)`$ | `https://oi-wiki.org/string/sam/` và `https://oi-wiki.org/string/general-sam/` |

### 2.7 Toán học, Số học, Đa thức & Đại số Tuyến tính

| Tầng | Kiến thức & Kỹ thuật Yêu cầu | Độ phức tạp Chuẩn | Tài liệu OI Wiki |
| --- | --- | --- | --- |
| Tầng 1 | Sàng tuyến tính, Euclid mở rộng (ExGCD), Nghịch đảo modulo, Định lý số dư Trung Hoa CRT / ExCRT, Phi hàm Euler, Tổ hợp (Lucas, Bao hàm-Loại trừ, Catalan), Lũy thừa ma trận | Sàng $`O(n)`$; Lũy thừa ma trận $`O(k^3 \log n)`$ | `https://oi-wiki.org/math/number-theory/` |
| Tầng 2 | **Miller-Rabin** & **Pollard's Rho**, Logarit rời rạc (BSGS / ExBSGS), Căn nguyên thủy, **Nghịch đảo Möbius** & Tích chập Dirichlet, **Khử Gauss** & **Cơ sở tuyến tính XOR (线性基)**, **FFT / NTT / FWT (Walsh-Hadamard)**, Số Stirling & Bernoulli, Nội suy Lagrange, Bổ đề Burnside / Đếm Pólya | Pollard's Rho $`O(n^{1/4})`$; FFT/NTT $`O(n \log n)`$; FWT $`O(n \log n)`$ | `https://oi-wiki.org/math/poly/fft/` |
| Tầng 3 | **Chuỗi lũy thừa hình thức (多项式全家桶)**: Nghịch đảo, Chia, `ln`, `exp`, `sqrt`, NTT chia để trị, Đánh giá đa điểm & Nội suy nhanh, Nghịch đảo Lagrange; **Tổng hàm nhân tính dưới tuyến tính**: **Sàng Du (杜教筛)**, **Sàng Zhouge (洲阁筛)**, **Sàng Min_25**, **Sàng Powerful Number**; **Đại số tuyến tính + Đồ thị**: Định lý Ma trận-Cây Kirchhoff, Bổ đề LGV, **Berlekamp-Massey** + Bostan-Mori, Đa thức đặc trưng, Định thức modulo tùy ý | Sàng Du $`O(n^{2/3})`$; Min_25 $`O(n^{3/4}/\log n)`$; Đa thức `inv`/`ln`/`exp` $`O(n \log n)`$ | `https://oi-wiki.org/math/poly/` và `https://oi-wiki.org/math/number-theory/du/` |

### 2.8 Hình học Tính toán

| Tầng | Kiến thức & Kỹ thuật Yêu cầu | Độ phức tạp Chuẩn | Tài liệu OI Wiki |
| --- | --- | --- | --- |
| Tầng 1 | Tích vô hướng/có hướng vectơ 2D, giao đoạn thẳng, diện tích đa giác, kiểm tra điểm trong đa giác, sắp xếp theo góc cực | $`O(n \log n)`$ | `https://oi-wiki.org/geometry/2d/` |
| Tầng 2 | **Bao lồi 2D** (Andrew Monotone Chain / Graham Scan), **Thước kẹp xoay (Rotating Calipers / 旋转卡壳)**, **Giao nửa mặt phẳng (Half-Plane Intersection / 半平面交)**, Cặp điểm gần nhất, Đường tròn bao nhỏ nhất (Welzl kỳ vọng $`O(n)`$) | $`O(n \log n)`$ | `https://oi-wiki.org/geometry/convex-hull/` |
| Tầng 3 | **Tổng Minkowski**, Bao lồi động, Diện tích giao đường tròn-đa giác & hợp các đường tròn (Tích phân Simpson thích nghi / Định lý Green), Biểu đồ Voronoi / Tam giác hóa Delaunay, **Bao lồi 3D** & Biến đổi hình học 3D | Bao lồi 3D $`O(n^2)`$ tăng dần hoặc $`O(n \log n)`$ | `https://oi-wiki.org/geometry/convex-hull/` |

### 2.9 Lý thuyết Trò chơi, Kiến thiết, Tương tác & Thuật toán Ngẫu nhiên

| Tầng | Kiến thức & Kỹ thuật Yêu cầu | Độ phức tạp Chuẩn | Tài liệu OI Wiki |
| --- | --- | --- | --- |
| Tầng 1 | Trò chơi tổ hợp công bằng (ICG), Nim, **Định lý Sprague-Grundy (SG)**, lập luận kiến thiết theo tính chẵn lẻ/bất biến | Tùy không gian trạng thái | `https://oi-wiki.org/math/game-theory/` |
| Tầng 2 | Anti-SG, Multi-SG, Every-SG, Staircase Nim, Green Hackenbush, tìm kiếm nhị phân/tam phân tương tác và bất biến đối phó bộ chấm thích nghi (adaptive grader) | Cận lý thuyết thông tin về số truy vấn $`\lceil \log_2 \lvert \mathcal{S} \rvert \rceil`$ | `https://oi-wiki.org/math/game-theory/` |
| Tầng 3 | **Số siêu thực & Trò chơi không công bằng (超现实数与不平等博弈)**, Phép nhân Nimber (Nim 积), kiến thiết ngẫu nhiên Monte Carlo / Las Vegas, Mô phỏng luyện kim (Simulated Annealing) / Leo đồi cho bài tối ưu hóa chấm đặc biệt | Phép nhân Nimber qua lũy thừa 2 kiểu Fermat | `https://oi-wiki.org/math/game-theory/` |

### 2.10 Các Hình thức Toán học Cốt lõi Xuất hiện Thường xuyên trong Kỳ thi ICPC Trung Quốc

Ba công cụ đại số chủ lực xuất hiện trong hầu hết mọi kỳ thi huấn luyện ICPC hàng đầu của Trung Quốc (Universal Cup, NowCoder/HDU Multi-Uni, EC-Final):

1. **Tích chập Dirichlet & Sàng Du (杜教筛):** Để tính $`S(n) = \sum_{i=1}^n f(i)`$ cho một hàm nhân tính $f$, ta chọn hàm $g$ sao cho cả $`(f * g)`$ và $g$ đều có tổng tiền tố tính nhanh:

```math
g(1) S(n) = \sum_{i=1}^{n} (f * g)(i) - \sum_{d=2}^{n} g(d) \, S\!\left(\left\lfloor \frac{n}{d} \right\rfloor\right)
```

Tính trước $S(k)$ đến ngưỡng $`B = n^{2/3}`$ bằng sàng tuyến tính giúp đạt tổng độ phức tạp thời gian $`O(n^{2/3})`$ nhờ kỹ thuật chia khối phần nguyên điều hòa (`https://oi-wiki.org/math/number-theory/du/`).

2. **Hàm thế năng của Segment Tree Beats (吉司机线段树):** Với thao tác `chmin` trên đoạn ($`a_i \leftarrow \min(a_i, x)`$), mỗi nút của cây phân đoạn lưu giá trị lớn nhất chặt $`mx_1`$, giá trị lớn thứ hai chặt $`mx_2`$ và số lần xuất hiện $`cnt`$. Đệ quy dừng ngay khi $`x \ge mx_1`$ (không đổi) hoặc $`mx_2 < x < mx_1`$ (cập nhật nhãn lười). Khi định nghĩa thế năng $`\Phi`$ là số cặp nhãn-giá trị phân biệt trên các nút cây, mỗi bước đi sâu bổ sung đều làm giảm chặt $`\Phi`$, dẫn tới độ phức tạp $`O((n + q)\log n)`$ khi không có cộng đoạn và $`O((n + q)\log^2 n)`$ khi có cộng đoạn xen kẽ (Ji Ruyi, 2016; `https://oi-wiki.org/ds/seg-beats/`).

3. **Tìm kiếm nhị phân WQS / Aliens Trick (Đối ngẫu Lagrange cho DP lồi):** Khi cần tối thiểu hóa $`f(k)`$ với ràng buộc chọn đúng $k$ phần tử và $f$ là hàm lồi rời rạc ($`f(k+1) - f(k) \ge f(k) - f(k-1)`$), ta đưa thêm hệ số phạt $`\lambda`$ cho mỗi phần tử được chọn:

```math
g(\lambda) = \min_{0 \le k \le n} \bigl( f(k) - \lambda k \bigr), \qquad f(k) = \max_{\lambda} \bigl( g(\lambda) + \lambda k \bigr)
```

Tìm kiếm nhị phân theo $`\lambda`$ loại bỏ chiều $k$ khỏi không gian trạng thái DP với chi phí tăng thêm chỉ $`O(\log V)`$ (`https://oi-wiki.org/dp/opt/`).

---

## 3. Danh mục Nguồn Sơ cấp — Bản đồ Tài liệu Chuẩn OI Wiki

Mọi URL dưới đây đều đã được xác minh trực tiếp trên `https://oi-wiki.org/`:

| Lĩnh vực | Đường dẫn OI Wiki | Nội dung Trọng tâm |
| --- | --- | --- |
| Nền tảng & Định dạng Kỳ thi | `https://oi-wiki.org/` | Chỉ mục gốc bao quát chương trình NOI, ICPC và CCPC |
| Nhập xuất & Tối ưu Thi đấu | `https://oi-wiki.org/contest/io/` | Nhập xuất nhanh, đồng bộ luồng, kỷ luật thời gian chạy ICPC |
| Độ phức tạp Cơ bản | `https://oi-wiki.org/basic/complexity/` | Ký hiệu Big-O, phân tích khấu hao & phương pháp thế năng |
| Cây phân đoạn (Segment Tree) | `https://oi-wiki.org/ds/seg/` | Cập nhật lười, nút động, gộp/tách cây |
| Segment Tree Beats | `https://oi-wiki.org/ds/seg-beats/` | Thao tác `chmin`/`chmax` đoạn, cực trị lịch sử, chứng minh thế năng |
| Cây phân đoạn bền vững | `https://oi-wiki.org/ds/persistent-seg/` | Truy vấn phần tử thứ $k$ tĩnh/động trên đoạn (Chairman Tree) |
| Link-Cut Tree | `https://oi-wiki.org/ds/lct/` | Cây động, thao tác access/link/cut dựa trên Splay |
| Trung tâm Tối ưu hóa DP | `https://oi-wiki.org/dp/opt/` | Tổng quan các kỹ thuật tối ưu hóa trạng thái và chuyển trạng thái DP |
| DP Hàng đợi Đơn điệu | `https://oi-wiki.org/dp/opt/monotone-queue/` | Tối ưu hóa DP tuyến tính bằng cửa sổ trượt |
| Tối ưu hóa Độ dốc / CHT | `https://oi-wiki.org/dp/opt/slope/` | Kỹ thuật bao lồi, Cây Li Chao, độ dốc đơn điệu |
| DP Bất đẳng thức Tứ giác | `https://oi-wiki.org/dp/opt/quadrangle/` | Tối ưu hóa Knuth, DP chia để trị |
| Trung tâm Luồng trên Mạng | `https://oi-wiki.org/graph/flow/` | Mạng luồng, các phép quy dẫn mô hình hóa |
| Luồng cực đại (Max-Flow) | `https://oi-wiki.org/graph/flow/max-flow/` | Dinic, ISAP, HLPP |
| Lát cắt cực tiểu (Min-Cut) | `https://oi-wiki.org/graph/flow/min-cut/` | Định lý Max-Flow Min-Cut, bài toán chọn dự án |
| Luồng cực đại Chi phí cực tiểu | `https://oi-wiki.org/graph/flow/min-cost/` | SSP, SPFA, thế năng Johnson, zkw MCMF |
| Cây thống trị (Dominator Tree) | `https://oi-wiki.org/graph/dominator-tree/` | Thuật toán Lengauer-Tarjan trên đồ thị có hướng |
| Ô-tô-mát hậu tố (SAM) | `https://oi-wiki.org/string/sam/` | Lớp tương đương Endpos, dựng tuyến tính, ứng dụng |
| SAM Tổng quát | `https://oi-wiki.org/string/general-sam/` | SAM cho nhiều xâu xây dựng trên Trie |
| Đa thức & Hàm sinh | `https://oi-wiki.org/math/poly/` | Tổng quan chuỗi lũy thừa hình thức |
| FFT / NTT | `https://oi-wiki.org/math/poly/fft/` | FFT Cooley-Tukey và Biến đổi Số học (NTT) |
| Nghịch đảo / Chia Đa thức | `https://oi-wiki.org/math/poly/inv/` | Lặp Newton cho phép nghịch đảo đa thức |
| Sàng Du (杜教筛) | `https://oi-wiki.org/math/number-theory/du/` | Tổng tiền tố hàm nhân tính trong thời gian dưới tuyến tính |
| Lý thuyết Trò chơi | `https://oi-wiki.org/math/game-theory/` | ICG, định lý SG, biến thể Nim, trò chơi misère/không công bằng |
| Bao lồi (Convex Hull) | `https://oi-wiki.org/geometry/convex-hull/` | Quét Andrew/Graham 2D, bao lồi 3D |
| Chia để trị CDQ | `https://oi-wiki.org/misc/cdq-divide/` | Thứ tự bộ phận 3D ngoại tuyến và tối ưu hóa DP |

---

## 4. Danh mục Nguồn Sơ cấp — Luận văn Đội tuyển Quốc gia Trung Quốc (国家集训队论文)

Tuyển tập Luận văn Đội tuyển Quốc gia Trung Quốc (CCF IOI China National Training Team Collection, từ 1999 đến nay, được lưu trữ tại các kho cộng đồng như `OI-Public-Library`) là trụ cột lý thuyết hàng đầu cho các bài toán Tầng 3 trong những kỳ thi huấn luyện ICPC tại Trung Quốc:

| Năm | Tác giả | Tên Luận văn (Tiếng Trung) | Lĩnh vực & Đóng góp Cốt lõi |
| --- | --- | --- | --- |
| 2003 | 周源 (Zhou Yuan) | 《浅析“最小表示法”思想在字符串循环同构问题中的应用》 | Xâu — Dịch vòng nhỏ nhất / đẳng cấu vòng trong thời gian tuyến tính |
| 2004 | 周源 (Zhou Yuan) | 《浅谈数形结合思想在信息学竞赛中的应用》 | Hình học / DP — Đối ngẫu hình học & diễn giải độ dốc trong DP |
| 2007 | 杨哲 (Yang Zhe) | 《SPOJ375 QTREE解法的一些研究》 | Cấu trúc dữ liệu — Cây động (LCT) & HLD cho truy vấn đường đi |
| 2009 | 贾志豪 (Jia Zhihao) | 《组合游戏略述——浅谈SG游戏的若干拓展及变形》 | Lý thuyết trò chơi — Anti-SG, Multi-SG, Every-SG, trò chơi xóa cạnh vô hướng |
| 2012 | 陈立杰 (Chen Lijie) | 《重量平衡树和后缀平衡树在信息学奥赛中的应用》 | Xâu / CTDL — Cây cân bằng trọng số và Cây hậu tố cân bằng |
| 2015 | 金策 (Jin Ce) | 《生成函数的运算与组合计数问题》 | Toán / Đa thức — Các phép toán chuỗi lũy thừa hình thức (`inv`, `ln`, `exp`, phương pháp Newton) cho đếm tổ hợp |
| 2015 | 杜瑜皓 (Du Yuhao) | 《Product命题报告》 | Toán / Thuật toán — Thiết kế bài toán kiến thiết và toán học nâng cao |
| 2016 | 杜瑜皓 (Du Yuhao) | 《位运算技巧与应用》 | Thao tác bit / Tối ưu — Kỹ thuật thao tác bit mức từ máy và tăng tốc thuật toán |
| 2016 | 吉如一 (Ji Ruyi) | 《区间最值操作与历史最值问题》 | Cấu trúc dữ liệu — Segment Tree Beats (`chmin`/`chmax`, cực trị lịch sử) kèm chứng minh thế năng |
| 2016 | 任之洲 (Ren Zhizhou) | 《积性函数求和的几种方法》 | Số học — Sàng Du và Sàng Zhouge tính tổng hàm nhân tính dưới tuyến tính |
| 2017 | 翁文涛 (Weng Wentao) | 《回文树及其应用》 | Xâu — Cấu trúc Cây đối xứng (PAM / Eertree) & ứng dụng DP |
| 2018 | 杨乾澜 (Yang Qianlan) | 《浅谈拟阵的一些拓展及其应用》 | Tối ưu tổ hợp — Lý thuyết matroid & thuật toán đường tăng cho Giao hai matroid |
| 2018 | 迮明涛 (Ze Mingtao) | 全局平衡二叉树 / 动态 DP 相关研究 | CTDL / DP — Global Balanced BST cho Dynamic DP $`O(\log n)`$ trên cây tĩnh |
| 2020 | 陈孙立 (Chen Sunli) | 《浅谈支配树及其应用》 | Lý thuyết đồ thị — Cây thống trị (Lengauer-Tarjan) & quy dẫn lát cắt đồ thị có hướng |
| 2021 | 丁晓漫 (Ding Xiaoman) | 《再探线性规划对偶在信息学竞赛中的应用》 | Luồng / Tối ưu — Đối ngẫu quy hoạch tuyến tính biến đổi ràng buộc phức tạp thành luồng chi phí cực tiểu / luồng cực đại |
| 2021 | 潘佳奇 (Pan Jiaqi) | 《浅谈线性代数与图论的关系》 | Đại số tuyến tính / Đồ thị — Ma trận-Cây Kirchhoff, ghép cặp ma trận Tutte, phương pháp đại số trên đồ thị |
| Gần đây | 钱易 (Qian Yi) | 《浅谈亚log数据结构在OI中的应用》 | Cấu trúc dữ liệu — Cấu trúc dữ liệu dưới-log (ý tưởng van Emde Boas / bit-trie) |
| Gần đây | 马耀华 (Ma Yaohua) | 《浅谈超现实数与不平等博弈》 | Lý thuyết trò chơi — Số siêu thực và trò chơi tổ hợp không công bằng |
| Gần đây | 张哲宇 (Zhang Zheyu) | 《浅谈树上分治算法》 | Cây — Khung chia để trị theo đỉnh (trọng tâm) và theo cạnh trên cây |
| Gần đây | 代晨昕 (Dai Chenxin) | 《后缀树的构建》 | Xâu — Dựng Cây hậu tố trong thời gian tuyến tính và các ứng dụng |

---

## 5. Kho Lưu trữ Kỳ thi & Bộ Bài tập Chuẩn đã Xác minh (Codeforces, Luogu, QOJ)

### 5.1 Các Vòng Khu vực ICPC/CCPC Trung Quốc đã Xác minh trên Codeforces Gym

| Kỳ thi | Mùa giải | Đường dẫn Codeforces Gym | Phổ kiến thức tiêu biểu |
| --- | --- | --- | --- |
| 2024 ICPC Asia Chengdu Regional Contest | 2024 | `https://codeforces.com/gym/105486` | Kiến thiết, DP trên cây, cây phân đoạn, hình học, luồng/ghép cặp |
| 2024 ICPC Asia Nanjing Regional Contest | 2024 | `https://codeforces.com/gym/105484` | Đồ thị, ô-tô-mát xâu, tương tác, tối ưu hóa DP, toán học |
| 2024 ICPC Asia Shenyang Regional Contest | 2024 | `https://codeforces.com/gym/105578` | Cấu trúc dữ liệu, lý thuyết trò chơi, số học, hình học tính toán |
| 2024 ICPC Asia Kunming Regional Contest | 2024 | `https://codeforces.com/gym/105588` | Tham lam/kiến thiết, đường đi ngắn nhất, luồng, tổ hợp |
| 2024 CCPC Harbin Regional Contest | 2024 | `https://codeforces.com/gym/105459` | Thuật toán cây, DP, xâu, bitmask, đại số tuyến tính |
| 2024 CCPC Jinan Regional Contest | 2024 | `https://codeforces.com/gym/105540` | Cây phân đoạn, xác suất/kỳ vọng, liên thông đồ thị, hình học |

### 5.2 Kho Lưu trữ Universal Cup & Kỳ thi Trung Quốc đã Xác minh trên QOJ

- **Trung tâm Kỳ thi QOJ:** `https://qoj.ac/contests` (các danh mục: Universal Cup, ICPC Asia EC-Final, CCPC Final, THUPC, Petrozavodsk / ByteDance Camp).
- **The 3rd Universal Cup (2024–2025, `https://ucup.ac/`):** Stage 14 (Harbin), Stage 15 (Chengdu), Stage 16 (Nanjing), Stage 25 (Hangzhou — tương ứng với 2024 ICPC Asia Hangzhou Regional Contest).
- **The 2nd Universal Cup (2023–2024, `https://ucup.ac/`):** Stage 10 (Harbin), Stage 11 (Nanjing), Stage 22 (Hangzhou), Stage 28 (Chengdu).

### 5.3 Các Bài mẫu Chuẩn & Chuẩn Olympiad đã Xác minh trên Luogu

| Mã bài Luogu & URL | Bài mẫu Chính thức / Chủ đề | Tầng Kiến thức |
| --- | --- | --- |
| `P3372` (`https://www.luogu.com.cn/problem/P3372`) | Cây phân đoạn 1 (cộng đoạn + tổng đoạn) | Tầng 1 |
| `P3373` (`https://www.luogu.com.cn/problem/P3373`) | Cây phân đoạn 2 (nhân đoạn + cộng đoạn + tổng đoạn) | Tầng 1 |
| `P3834` (`https://www.luogu.com.cn/problem/P3834`) | Cây phân đoạn bền vững 2 (phần tử nhỏ thứ $k$ tĩnh trên đoạn) | Tầng 2 |
| `P3919` (`https://www.luogu.com.cn/problem/P3919`) | Cây phân đoạn bền vững 1 (mảng bền vững) | Tầng 2 |
| `P5494` (`https://www.luogu.com.cn/problem/P5494`) | Tách cây phân đoạn (线段树分裂) | Tầng 2 |
| `P3376` (`https://www.luogu.com.cn/problem/P3376`) | Luồng cực đại (Dinic) | Tầng 2 |
| `P3381` (`https://www.luogu.com.cn/problem/P3381`) | Luồng cực đại chi phí cực tiểu (SSP) | Tầng 2 |
| `P4722` (`https://www.luogu.com.cn/problem/P4722`) | Luồng cực đại nâng cao (HLPP / Preflow-Push) | Tầng 3 |
| `P3804` (`https://www.luogu.com.cn/problem/P3804`) | Ô-tô-mát hậu tố (SAM) | Tầng 3 |
| `P6139` (`https://www.luogu.com.cn/problem/P6139`) | Ô-tô-mát hậu tố tổng quát (广义 SAM) | Tầng 3 |
| `P5496` (`https://www.luogu.com.cn/problem/P5496`) | Ô-tô-mát đối xứng (PAM) | Tầng 3 |
| `P3803` (`https://www.luogu.com.cn/problem/P3803`) | Nhân đa thức (FFT / NTT) | Tầng 2 |
| `P4238` (`https://www.luogu.com.cn/problem/P4238`) | Nghịch đảo nhân của đa thức | Tầng 3 |
| `P4721` (`https://www.luogu.com.cn/problem/P4721`) | FFT chia để trị (分治 FFT) | Tầng 3 |
| `P4725` (`https://www.luogu.com.cn/problem/P4725`) | Logarit đa thức (`ln`) | Tầng 3 |
| `P4726` (`https://www.luogu.com.cn/problem/P4726`) | Hàm mũ đa thức (`exp`) | Tầng 3 |
| `P5205` (`https://www.luogu.com.cn/problem/P5205`) | Khai căn đa thức (`sqrt`) | Tầng 3 |

### 5.4 Các Bài chuẩn Codeforces Main-Archive đã Xác minh (Tuyệt đối Chưa giải bởi `Raiden_Shougun`)

Mọi bài Codeforces dưới đây đều đã được đối chiếu chéo với `solved_problem_ids` trong `data/cf_profile.json` (trùng lặp bằng 0):

| Mã bài & URL | Tên bài | Trụ cột / Kỹ thuật con Kiểm tra | Tầng |
| --- | --- | --- | --- |
| `380C` (`https://codeforces.com/problemset/problem/380/C`) | Sereja and Brackets | Gộp vị nhóm không giao hoán trên cây phân đoạn | Tầng 1–2 |
| `52C` (`https://codeforces.com/problemset/problem/52/C`) | Circular RMQ | Cây phân đoạn cập nhật lười & tách đoạn vòng tròn | Tầng 2 |
| `786B` (`https://codeforces.com/problemset/problem/786/B`) | Legacy | Tối ưu hóa dựng đồ thị bằng cây phân đoạn + Dijkstra | Tầng 2 |
| `319C` (`https://codeforces.com/problemset/problem/319/C`) | Kalila and Dimna in the Logging Industry | Kỹ thuật bao lồi (斜率优化 DP) | Tầng 2 |
| `600E` (`https://codeforces.com/problemset/problem/600/E`) | Lomsat gelral | DSU trên cây (Small-to-Large / Sack) | Tầng 2 |
| `342E` (`https://codeforces.com/problemset/problem/342/E`) | Xenia and Tree | Phân rã trọng tâm trên cây | Tầng 2 |
| `1082G` (`https://codeforces.com/problemset/problem/1082/G`) | Petya and Graph | Đồ thị con đóng tổng trọng số cực đại / Mô hình hóa Min-Cut (Dinic) | Tầng 2 |
| `713C` (`https://codeforces.com/problemset/problem/713/C`) | Sonya and Problem Without a Legend | Tối ưu hóa DP bằng Slope Trick | Tầng 2–3 |
| `1096G` (`https://codeforces.com/problemset/problem/1096/G`) | Lucky Tickets | Hàm sinh + Lũy thừa nhị phân NTT | Tầng 2–3 |
| `235C` (`https://codeforces.com/problemset/problem/235/C`) | Cyclical Quest | Khớp dịch vòng bằng Ô-tô-mát hậu tố (SAM) | Tầng 3 |
| `1439C` (`https://codeforces.com/problemset/problem/1439/C`) | Greedy Shopping | Segment Tree Beats / Tìm kiếm nhị phân trên cây phân đoạn | Tầng 3 |

---

## 6. Đối chiếu Quốc tế (CP-Algorithms, USACO Guide, ICPC Global)

Đối chiếu yêu cầu kiến thức ICPC của các đội hàng đầu Trung Quốc với các chương trình mở quốc tế (`https://cp-algorithms.com/`, `https://usaco.guide/`, và `https://icpc.global/`):

| Chiều so sánh | Hệ sinh thái ICPC Hàng đầu Trung Quốc (OI Wiki + 国家集训队论文 + QOJ) | CP-Algorithms (`cp-algorithms.com`) | USACO Guide (`usaco.guide`) |
| --- | --- | --- | --- |
| Bộ công cụ Khu vực Cốt lõi (Tầng 1–2) | Bao phủ trọn vẹn với trọng tâm mạnh vào hằng số chặt & lai ghép đa kỹ thuật | Trùng khớp ~95%; tài liệu cài đặt tốt cho Dinic, SAM, FFT, 2-SAT, Dominator Trees | Lộ trình sư phạm rõ ràng (Bronze–Platinum) với bộ bài CSES/CF chọn lọc |
| Đa thức & Chuỗi lũy thừa hình thức | Kiến thức tiêu chuẩn Tầng 3 (`inv`, `ln`, `exp`, `sqrt`, đánh giá đa điểm, nghịch đảo Lagrange) | Bao phủ FFT/NTT và các phép toán đa thức cơ bản; nhẹ hơn ở tổ hợp FPS nâng cao | Phần lớn nằm ngoài phạm vi ngoài FFT cơ bản |
| Cấu trúc Dữ liệu Nâng cao | Segment Tree Beats, LCT, Global Balanced BST, Tree-in-Tree, kỹ thuật ngoại tuyến/căn bậc hai kiểu Ynoi | Có Segment Tree Beats, Treap, Mo, cây phân đoạn bền vững; ít đi sâu vào Global Balanced BST | Có nhắc Beats/Wavelet ở mục Advanced; LCT & Tree-in-Tree hiếm gặp |
| Tối ưu hóa Tổ hợp | Giao hai matroid, Đối ngẫu LP sang Luồng, Luồng tuần hoàn có cận | Có Đơn hình & luồng cơ bản; ít đi sâu vào Giao hai matroid | Phần lớn nằm ngoài phạm vi |
| Số học Dưới tuyến tính | Sàng Du, Sàng Zhouge, Sàng Min_25, Sàng Powerful Number | Chỉ bao phủ số học cổ điển; các sàng dưới tuyến tính gần như vắng bóng | Nằm ngoài phạm vi |

**Kết luận đối chiếu cốt lõi:** Làm chủ CP-Algorithms và USACO Guide là đủ để đạt **Bạc–Vàng ICPC Khu vực**, trong khi muốn bứt phá vào nhóm **EC-Final Trung Quốc / Universal Cup / Top 5% NowCoder-HDU Multi-Uni / World Finals**, người học bắt buộc phải tiếp cận hệ thống Luận văn Đội tuyển Quốc gia Trung Quốc (FPS/đa thức, Segment Tree Beats, đối ngẫu LP, giao matroid, sàng dưới tuyến tính, SAM/PAM/Lyndon nâng cao, cùng các cấu trúc cây động / DDP).

---

## 7. Ghi chú Cá nhân hóa cho `Raiden_Shougun` (CF 1764, Mục tiêu 1800–2000, C++23)

- **Độ khớp Hồ sơ Hiện tại (`data/cf_profile.md`):** Rating 1764 (`expert`), ngôn ngữ ưa thích `C++23`, dải luyện tập khuyến nghị `1800–2000`.
- **Các Khoảng trống Đòn bẩy Cao nhất so với Yêu cầu ICPC Trung Quốc Tầng 1–2:**
  1. `segment trees` (0 bài đã giải) — điều kiện tiên quyết trực tiếp cho hầu hết mọi vòng khu vực ICPC Trung Quốc và Multi-Uni Tầng 1–2 (bao gồm Tối ưu hóa dựng đồ thị bằng cây phân đoạn, cập nhật lười, và các mở rộng bền vững/Beats).
  2. `shortest paths` (1 bài đã giải, tối đa 1800) & `graphs` (5 bài đã giải) — cần thiết để mở khóa mô hình hóa đồ thị Tầng 2 (2-SAT, BCC, luồng cực đại/lát cắt cực tiểu Dinic, cây ảo).
  3. `strings` (3 bài đã giải, tối đa 1800) — cầu nối từ KMP/băm sang Aho-Corasick, Mảng hậu tố và SAM.
  4. `bitmasks` (2 bài đã giải, tối đa 1500) & `dsu` (2 bài đã giải, tối đa 1800) — nền tảng thiết yếu cho SOS DP, Rollback DSU + Chia để trị cây phân đoạn theo thời gian, và DSU trên cây.
- **Hàng rào Kiểm soát Lỗi (Verdict Guardrail):** Do `WRONG_ANSWER` (52) áp đảo các kết quả không AC (`OK`: 61), việc áp dụng kỷ luật của các đội tuyển hàng đầu Trung Quốc gồm kiểm tra khẳng định bất biến (invariant assertions), phòng chống tràn số `int64_t` / `__int128_t`, và kiểm thử ngẫu nhiên so khớp lời giải vét cạn (`对拍`) sẽ đánh trúng điểm nghẽn rating lớn nhất hiện tại.
