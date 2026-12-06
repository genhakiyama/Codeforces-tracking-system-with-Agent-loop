# Báo cáo Thuật toán Chuyên sâu: Các kỳ thi Huấn luyện ICPC của Các đội Hàng đầu Trung Quốc & Hệ thống Yêu cầu Kiến thức Toàn diện

> **Hồ sơ Mục tiêu:** `Raiden_Shougun` (Codeforces Rating **1764**, Hạng `expert`, Dải luyện tập mục tiêu **1800–2000**, Ngôn ngữ chính **C++23**)  
> **Tài liệu Nghiên cứu Đi kèm:** [Ghi chú Nghiên cứu Sơ cấp](../research/icpc-training-contest-of-top-team-in-china-providing-knowledge-requirements.md)  
> **Hệ thống Nguồn Sơ cấp:** OI Wiki (`https://oi-wiki.org/`), Tuyển tập Luận văn Đội tuyển Quốc gia Trung Quốc (国家集训队论文), QOJ / Universal Cup (`https://qoj.ac/`), Luogu (`https://www.luogu.com.cn/`), và Codeforces (`https://codeforces.com/`)

---

## 1. Bối cảnh Điều hành & Cá nhân hóa

### 1.1 Vì sao Hệ sinh thái Huấn luyện ICPC Hàng đầu Trung Quốc Quan trọng ở Mức CF 1764

Các chương trình ICPC bậc đại học hàng đầu Trung Quốc — dẫn đầu bởi **Đại học Thanh Hoa (THU / 姚班)**, **Đại học Bắc Kinh (PKU / 图灵班)**, **Đại học Giao thông Thượng Hải (SJTU / ACM班)**, **Đại học Chiết Giang (ZJU)**, cùng các trường mạnh ngang tầm (Phúc Đán, NJU, USTC, HDU, Bắc Hàng, HIT, UESTC) — đang vận hành chuỗi huấn luyện lập trình thi đấu được hệ thống hóa bài bản nhất thế giới. Thay vì dựa vào một giáo trình tĩnh, **yêu cầu kiến thức thực tế (de facto)** của họ được hiệu chuẩn liên tục qua năm hệ thống kỳ thi cường độ cao đan xen:

| Hệ thống Kỳ thi Huấn luyện | Nền tảng / Đơn vị tổ chức | Cấu trúc & Tần suất | Hiệu chuẩn Độ khó & Vai trò Kiến thức |
| --- | --- | --- | --- |
| The Universal Cup | [QOJ](https://qoj.ac/contests) / [ucup.ac](https://ucup.ac/) | Các chặng chuẩn ICPC 5 giờ hằng tuần (nhiều chặng do THU, PKU, SJTU, ZJU và các điểm thi khu vực Trung Quốc ra đề) | Chuẩn hóa độ khó EC-Final và World Finals; kiểm tra dày đặc các kỹ thuật lai ghép Tầng 2–3 |
| NowCoder Multi-University Training (牛客暑期多校) | [NowCoder](https://ac.nowcoder.com/) | 10 vòng thi mùa hè đầy đủ 5 giờ (10–13 bài mỗi vòng) kèm lời giải PDF chính thức và bài giảng | Do các thí sinh đoạt huy chương IOI/WF biên soạn; định hình xu hướng đề Vàng Khu vực Trung Quốc và EC-Final hằng năm |
| HDU Multi-University Training (杭电多校) | HDU / liên minh các trường đại học Trung Quốc | 10 vòng thi mùa hè đầy đủ 5 giờ | Trại hiệu chuẩn khu vực khối lượng lớn, nhấn mạnh tốc độ cài đặt và hằng số thời gian chặt |
| Hệ thống Vô địch Quốc nội & Mở rộng | Codeforces Gym & QOJ | ICPC Asia China Regionals (Thành Đô, Nam Kinh, Thẩm Dương, Côn Minh, Hàng Châu, Thượng Hải), EC-Final, CCPC Final, THUPC, PKUCPC | Thang tuyển chọn chính thức kết hợp thuật toán cổ điển với các bài kiến thiết/tương tác giàu tính sáng tạo |
| Trại Tinh hoa & Tập huấn Đội tuyển Quốc gia | [QOJ](https://qoj.ac/contests) | Petrozavodsk Camps, ByteDance-Moscow Workshops, Huawei Camps, CTT (集训队互测) | Vườn ươm kiến thức tiên phong Tầng 3; luận văn CTT thường đi vào đề thi ICPC khu vực/EC-Final chỉ sau 1–2 năm |

### 1.2 Phân tích Khoảng trống Cá nhân hóa cho `Raiden_Shougun`

Hồ sơ Codeforces hiện tại của bạn (`data/cf_profile.md`) cho thấy **trần tư duy thuật toán cao đi kèm một số điểm nghẽn cấu trúc rất rõ ràng**:

- **Đà tăng trưởng & Trần năng lực:** Rating **1764** (`expert`) sau năm kỳ thi tăng điểm liên tiếp (+524 rating từ 1240 lên 1764 qua các vòng 1131–1137), đã giải **2 bài trong dải 3000–3199** cùng nền tảng tốt ở `greedy` (29), `math` (25), `constructive algorithms` (18), `data structures` (14), và `dp` (11).
- **Các Khoảng trống Đòn bẩy Cao nhất so với Yêu cầu Tầng 1–2 Trung Quốc:**
  1. `segment trees` (**0 bài đã giải**): Khoảng trống ưu tiên số một. Cây phân đoạn (cập nhật lười, gộp vị nhóm, nút động/bền vững và tối ưu hóa dựng đồ thị) xuất hiện trong hầu hết mọi vòng khu vực ICPC/CCPC Trung Quốc và Multi-Uni.
  2. `shortest paths` (**1 bài đã giải**, tối đa 1800) & `graphs` (**5 bài đã giải**): Mở khóa mô hình hóa đồ thị Tầng 2 (Tối ưu hóa dựng đồ thị bằng cây phân đoạn, 2-SAT, Cây khối-cắt, Luồng cực đại/Lát cắt cực tiểu Dinic) là con đường nhanh nhất để vượt qua nhóm bài trung bình của vòng khu vực.
  3. `strings` (**3 bài đã giải**, tối đa 1800): Cần thiết để nâng cấp từ KMP/băm sang Aho-Corasick, Mảng hậu tố (SA) và Ô-tô-mát hậu tố (SAM).
  4. `bitmasks` (**2 bài đã giải**, tối đa 1500) & `dsu` (**2 bài đã giải**, tối đa 1800): Điều kiện tiên quyết cho SOS DP, Rollback DSU + Chia để trị theo trục thời gian trên cây phân đoạn, và DSU trên cây.
  5. `implementation` (**3 bài đã giải**, tối đa 1000, 1 bài chưa giải `796A` dính `COMPILATION_ERROR`): Các đội tuyển hàng đầu Trung Quốc rèn luyện việc triển khai mẫu code sạch để giữ tỷ lệ lỗi gần như bằng 0 dưới áp lực 5 giờ.
- **Hàng rào Kiểm soát Lỗi (`WRONG_ANSWER`: 52 so với `OK`: 61):** Hơn 80% bài nộp không AC của bạn là `WRONG_ANSWER` (chỉ có 4 `TIME_LIMIT_EXCEEDED` và 4 `RUNTIME_ERROR`). Áp dụng kỷ luật của các đội hàng đầu Trung Quốc gồm **danh sách kiểm tra bất biến**, **bảo vệ tràn số 64-bit / 128-bit**, và **kiểm thử ngẫu nhiên tự động so khớp lời giải vét cạn (对拍)** sẽ đánh trực diện vào nút thắt rating chính của bạn.
- **Lợi thế Ngôn ngữ:** Ngôn ngữ chủ lực của bạn là **C++23 (GCC 14-64)** (115/126 bài nộp), khớp hoàn toàn với bộ công cụ GCC hiện đại được dùng trên Codeforces, QOJ và Luogu.

### 1.3 Ma trận Yêu cầu Kiến thức ICPC Trung Quốc Hoàn chỉnh (9 Lĩnh vực, 3 Tầng)

Tổng hợp từ **OI Wiki**, **Khung chương trình NOI của CCF (NOI大纲)**, **NowCoder/HDU Multi-Uni 2024–2025**, **các chặng Trung Quốc của Universal Cup**, và **Luận văn Đội tuyển Quốc gia Trung Quốc**, khung kiến thức hoàn chỉnh được phân thành ba tầng:

- **Tầng 1 (Nền tảng Vòng khu vực — CF 1400–1800 / Đồng–Bạc ICPC):** Bắt buộc cho cả 3 thành viên với tỷ lệ lỗi gần như bằng 0.
- **Tầng 2 (Cốt lõi Huy chương Vàng Khu vực & Multi-Uni — CF 1900–2400 / Vàng ICPC Khu vực):** Bộ công cụ tiêu chuẩn cho nhóm bài trung bình đến khó ở vòng khu vực và Multi-Uni.
- **Tầng 3 (Tinh hoa EC-Final, Universal Cup & World Finals — CF 2500–3500+):** Kiến thức tiên phong dẫn dắt bởi Luận văn Đội tuyển Quốc gia Trung Quốc và các trại QOJ/Petrozavodsk.

| Lĩnh vực | Tầng 1 (Nền tảng Khu vực) | Tầng 2 (Cốt lõi Vàng Khu vực & Multi-Uni) | Tầng 3 (Tinh hoa EC-Final / Universal Cup / WF) |
| --- | --- | --- | --- |
| 1. C++23 & Tối ưu hóa Hằng số | STL (`vector`, `set`, `map`, `priority_queue`, `bitset`), nhập xuất nhanh (`cin.tie(nullptr)` / `fread`), bộ so sánh tùy chỉnh | GNU `pb_ds` (`gp_hash_table`, `tree` thống kê thứ tự), `__int128_t`, song song mức từ máy bằng bitset ($`O(n/w)`$), vùng nhớ tĩnh (memory pool) | Đồ thị mảng phẳng CSR / forward-star, khử modulo Barrett / Montgomery, vòng lặp không rẽ nhánh, băm chống hack `splitmix64` |
| 2. Thuật toán Cơ bản & Chia để trị Ngoại tuyến | Lập luận hoán đổi tham lam, hai con trỏ, tìm kiếm nhị phân/tam phân, gặp nhau ở giữa, nén tọa độ | **Chia để trị CDQ** (thứ tự bộ phận 3D, tách phụ thuộc DP), **Tìm kiếm nhị phân song song (整体二分)**, đường quét | **Chia để trị theo trục thời gian trên cây phân đoạn (线段树分治)** + Rollback DSU (liên thông động ngoại tuyến), quy hoạch phân thức 0-1, SMAWK |
| 3. Cấu trúc Dữ liệu | Ngăn xếp/hàng đợi đơn điệu, DSU, Bảng thưa (RMQ), Cây Fenwick (BIT), Cây phân đoạn cơ bản có cập nhật lười | Cây phân đoạn bền vững (主席树), Gộp & Tách cây phân đoạn, HLD, Phân rã trọng tâm (点分治), DSU trên cây (Sack), Treap/Splay, Thuật toán Mo (mảng, có cập nhật, trên cây) | **Segment Tree Beats (吉司机线段树)**, **Link-Cut Tree (LCT)**, **Global Balanced BST (全局平衡二叉树)**, Cây lồng cây (树套树), KD-Tree, Cây Descartes, CTDL dưới-log |
| 4. Quy hoạch Động & Tối ưu hóa | DP tuyến tính, Balô (0/1, không giới hạn, có giới hạn), DP đoạn, DP trên cây (đổi gốc / 换根), Bitmask DP, Digit DP | DP hàng đợi đơn điệu, **Kỹ thuật bao lồi (斜率优化)** & Cây Li Chao, **Bất đẳng thức tứ giác / Knuth / DP chia để trị**, **SOS DP**, DP mặt cắt gãy (Plug/Broken-Profile), DP kỳ vọng | **Slope Trick**, **Tìm kiếm nhị phân WQS / Aliens Trick**, **Dynamic DP (DDP)** qua HLD hoặc Global Balanced BST, DP trên DP (Automaton DP), DP tổng Minkowski |
| 5. Đồ thị, Luồng & Tối ưu hóa Tổ hợp | BFS/DFS, Sắp xếp Tô-pô, Dijkstra, Bellman-Ford/SPFA, Floyd, MST, LCA, Tarjan SCC, Cầu & Khớp | **2-SAT**, BCC & **Cây khối-cắt (圆方树)**, Cây ảo (虚树), Đường đi Euler, **Tối ưu hóa dựng đồ thị bằng cây phân đoạn**, Dinic/ISAP, Lát cắt cực tiểu & Chọn dự án, MCMF (thế năng Johnson), Hopcroft-Karp / KM | Luồng tuần hoàn có cận dưới/trên, **HLPP**, **Cây thống trị (Lengauer-Tarjan)**, Edmonds Blossom (ghép cặp tổng quát), Stoer-Wagner, Đồ thị xương rồng, **Giao hai matroid**, **Đối ngẫu LP** & Đơn hình |
| 6. Thuật toán Xâu | KMP, Thuật toán Z, Manacher, Trie, Băm đa thức ngẫu nhiên kép/ba | **Ô-tô-mát Aho-Corasick** + DP cây Fail, **Mảng hậu tố (SA)** + Kasai LCP + RMQ, Biểu diễn vòng tối thiểu | **Ô-tô-mát hậu tố (SAM)** & **SAM Tổng quát** + Gộp cây phân đoạn, **Ô-tô-mát đối xứng (PAM)**, Cây hậu tố (Ukkonen), **Phân tích Lyndon (Duval)** & Định lý Runs, Cây hậu tố cân bằng |
| 7. Toán học, Số học, Đa thức & Đại số Tuyến tính | Sàng tuyến tính, ExGCD, Nghịch đảo modulo, CRT/ExCRT, Phi hàm Euler, Lucas, Bao hàm-Loại trừ, Catalan, Lũy thừa ma trận | **Miller-Rabin**, **Pollard's Rho**, BSGS/ExBSGS, Căn nguyên thủy, **Nghịch đảo Möbius**, Khử Gauss, **Cơ sở tuyến tính XOR (线性基)**, **FFT / NTT / FWT**, Stirling/Bernoulli, Nội suy Lagrange, Burnside/Pólya | **Chuỗi lũy thừa hình thức (多项式全家桶)**: `inv`, `div`, `ln`, `exp`, `sqrt`, NTT chia để trị, Đánh giá đa điểm, Nghịch đảo Lagrange; **Sàng Du**, **Sàng Zhouge**, **Min_25**, **Powerful Number**; Matrix-Tree, Bổ đề LGV, **Berlekamp-Massey** + Bostan-Mori |
| 8. Hình học Tính toán | Tích vô hướng/có hướng 2D, giao đoạn thẳng, diện tích đa giác, điểm trong đa giác, sắp xếp góc cực | **Bao lồi 2D** (Andrew/Graham), **Thước kẹp xoay**, **Giao nửa mặt phẳng**, Cặp điểm gần nhất, Đường tròn bao nhỏ nhất (Welzl) | **Tổng Minkowski**, Bao lồi động, Diện tích hợp đường tròn (Simpson thích nghi / Định lý Green), Voronoi/Delaunay, **Bao lồi 3D** |
| 9. Lý thuyết Trò chơi, Kiến thiết, Tương tác & Ngẫu nhiên | Trò chơi công bằng (ICG), Nim, **Sprague-Grundy (SG)**, kiến thiết chẵn lẻ/bất biến | Anti-SG, Multi-SG, Every-SG, Staircase Nim, Green Hackenbush, cận số truy vấn tương tác $`\lceil \log_2 \lvert \mathcal{S} \rvert \rceil`$ | **Số siêu thực & Trò chơi không công bằng**, Phép nhân Nimber, kiến thiết ngẫu nhiên Monte Carlo / Las Vegas, Mô phỏng luyện kim |

---

## 2. Trực giác Từng bước (Lộ trình Huấn luyện & Quy trình Mô hình hóa Gợi ý trước)

### 2.1 Cách Các đội Hàng đầu Trung Quốc Vận hành Khung kiến thức này

Một hiểu lầm phổ biến là mỗi thành viên trong đội tuyển World Finals của Thanh Hoa hay SJTU đều phải ghi nhớ đồng đều mọi chủ đề Tầng 3. Thực tế, các đội hàng đầu Trung Quốc áp dụng ba nguyên tắc vận hành nghiêm ngặt:

1. **Nền tảng Chung Tầng 1–2 + Chuyên môn hóa Bất đối xứng Tầng 3:** Cả ba thành viên đều thành thạo toàn bộ Tầng 1 và Tầng 2 để bất kỳ ai cũng có thể cài đặt các bài dễ/trung bình mà không gây tắc nghẽn. Tầng 3 được chia thành ba trụ cột:
   - **Vai trò A (Cấu trúc Dữ liệu & Xâu):** Segment Tree Beats, LCT, Global Balanced BST, Tree-in-Tree, SAM, PAM, Lyndon Runs.
   - **Vai trò B (Toán học, Đa thức & Lý thuyết Trò chơi):** FPS (`inv`/`ln`/`exp`), Sàng Du/Min_25, Đại số tuyến tính, Berlekamp-Massey, Trò chơi Số siêu thực/SG.
   - **Vai trò C (Đồ thị, Luồng, Hình học & Cài đặt Nặng):** Đối ngẫu LP sang Luồng, HLPP, Cây thống trị, Giao hai matroid, Hình học 3D, mô phỏng phức tạp.
2. **Kỷ luật 5 giờ — 3 người — 1 máy tính:** Các đội chạy 2–3 buổi Thi thử (Virtual Participation — VP) đầy đủ 5 giờ mỗi tuần trên QOJ Universal Cup, NowCoder/HDU Multi-Uni và các vòng khu vực ICPC/CCPC gần đây, chỉ sử dụng Tài liệu Tham khảo Đội tuyển (TRD / 模板库) giới hạn chặt 25 trang (khởi xướng từ cuốn "Sách Đỏ" của SJTU).
3. **Giải bù Bắt buộc (`强制补题`):** Mỗi kỳ thi đều kết thúc bằng một buổi hậu kiểm có cấu trúc. Những bài chưa giải được trong tầm với (thường là +2 đến +3 bài vượt trên số bài giải được trong giờ thi) phải được giải bù hoàn chỉnh từ đầu trong vòng 48 giờ.

### 2.2 Hướng dẫn Mô hình hóa theo Lối Gợi ý trước: Kết nối Hai Tag Yếu nhất của Bạn

Để cụ thể hóa bước chuyển từ Tầng 1 lên Tầng 2 cho `Raiden_Shougun`, hãy xét một bài toán lai ghép kinh điển trong vòng khu vực ICPC / Multi-Uni Trung Quốc kết hợp trực tiếp hai tag yếu nhất của bạn (`segment trees` + `shortest paths`):

> **Bài toán Mẫu (xem CF 786B *Legacy* & nhóm bài Đường đi ngắn nhất có cạnh nối đoạn ở Vòng khu vực Trung Quốc):**  
> Cho $n$ đỉnh ($`n \le 10^5`$) và $q$ thao tác ($`q \le 10^5`$):  
> - Loại 1: Thêm cạnh có hướng $`u \to v`$ với trọng số $w$.  
> - Loại 2: Thêm các cạnh có hướng từ đỉnh $u$ tới **mọi** đỉnh $`v \in [l, r]`$ với trọng số $w$.  
> - Loại 3: Thêm các cạnh có hướng từ **mọi** đỉnh $`v \in [l, r]`$ tới đỉnh $u$ với trọng số $w$.  
> Tìm độ dài đường đi ngắn nhất từ đỉnh nguồn $s$ tới tất cả các đỉnh $`1 \dots n`$.

Hãy đi qua từng gợi ý lũy tiến trước khi đọc Mục 3:

- **Gợi ý 1 (Chẩn đoán Điểm nghẽn):** Việc thêm tường minh từng cạnh trong thao tác Loại 2 và Loại 3 tạo ra tới $`O(q n) \approx 10^{10}`$ cạnh, lập tức dẫn đến `MEMORY_LIMIT_EXCEEDED` và `TIME_LIMIT_EXCEEDED`. Cấu trúc nào biểu diễn được mọi đoạn liên tiếp $`[l, r]`$ thành hợp rời rạc của tối đa $`O(\log n)`$ khối chuẩn?
- **Gợi ý 2 (Cái bẫy Một chiều):** Một cây phân đoạn đơn có thể dẫn đường *đi xuống* từ nút quản lý đoạn $`[L, R]`$ đến mọi lá $`v \in [L, R]`$ bằng các cạnh nội bộ trọng số 0. Vì sao dùng một cây duy nhất sẽ hỏng nếu bạn thêm luôn các cạnh trọng số 0 đi lên để hỗ trợ Loại 3? *(Đáp án: thêm cả cạnh 0 đi xuống lẫn đi lên sẽ gộp toàn bộ cây thành một thành phần liên thông mạnh duy nhất có chi phí 0!)*
- **Gợi ý 3 (Tách đôi Hai cây):** Tách hai chiều thành **hai cây phân đoạn riêng biệt** chỉ dùng chung đúng $n$ đỉnh lá thực:
  - **Cây Ra (Out-Tree)** (cạnh hướng cha $`\to`$ con, trọng số 0) xử lý Loại 2 ($`u \to [l, r]`$).
  - **Cây Vào (In-Tree)** (cạnh hướng con $`\to`$ cha, trọng số 0) xử lý Loại 3 ($`[l, r] \to u`$).
- **Gợi ý 4 (Bước chuyển lên Tầng 3):** Khi bạn nhìn cây phân đoạn như một *công cụ nén đồ thị* thay vì chỉ là mảng tính tổng đoạn, chính tư duy cấu trúc đó sẽ mở khóa **Segment Tree Beats** (thay nhãn tĩnh bằng cắt tỉa có cận thế năng), **Chia để trị theo trục thời gian trên cây phân đoạn** (lưu khoảng thời gian tồn tại của cạnh trên các nút cây), và **Cây phân đoạn bền vững** (dùng chung các cây con không đổi giữa các phiên bản).

---

## 3. Lý thuyết Hình thức & Chứng minh (OI Wiki + Luận văn Đội tuyển Quốc gia Trung Quốc)

Dưới đây là các định nghĩa chặt chẽ, bất biến, chứng minh tính đúng đắn và suy dẫn độ phức tạp cho bốn nền tảng lý thuyết trụ cột thống trị các kỳ thi huấn luyện ICPC tại Trung Quốc.

### 3.1 Tối ưu hóa Dựng đồ thị bằng Cây phân đoạn (线段树优化建图)

**Nguồn:** OI Wiki — [Segment Tree](https://oi-wiki.org/ds/seg/) & [Shortest Path](https://oi-wiki.org/graph/shortest-path/).

**Cấu trúc Hình thức:** Gọi $`T_{\text{out}}`$ và $`T_{\text{in}}`$ là hai cây phân đoạn nhị phân đầy đủ trên đoạn $`[1, n]`$. Mọi nút trong $p$ quản lý đoạn $`[L, R]`$ có hai con $`p_L, p_R`$.
- Trong $`T_{\text{out}}`$, thêm các cạnh có hướng $`p \to p_L`$ và $`p \to p_R`$ với trọng số $0$.
- Trong $`T_{\text{in}}`$, thêm các cạnh có hướng $`p_L \to p`$ và $`p_R \to p`$ với trọng số $0$.
- Đồng nhất (hoặc nối bằng cạnh hai chiều trọng số $0$) lá ứng với chỉ số $i$ trong $`T_{\text{out}}`$ với lá ứng với chỉ số $i$ trong $`T_{\text{in}}`$, ký hiệu đỉnh chuẩn này là $`v_i`$.

**Định lý 3.1 (Tính tương đương & Độ phức tạp):** Với mọi cặp $`(u, v) \in \{1, \dots, n\}^2`$, khoảng cách đường đi ngắn nhất từ $`v_u`$ đến $`v_v`$ trong đồ thị nén $`G'`$ bằng đúng khoảng cách đường đi ngắn nhất trong đồ thị tường minh $G$ có $`O(qn)`$ cạnh. Hơn nữa, $`G'`$ có $`\lvert V(G') \rvert \le 8n`$ đỉnh và $`\lvert E(G') \rvert = O(n + q \log n)`$ cạnh, do đó thuật toán Dijkstra chạy trong:

```math
T(n, q) = O\bigl((n + q \log n) \log n\bigr)
```

**Chứng minh:**
1. *Không phát sinh đường tắt chi phí 0 giả:* Vì các cạnh trong $`T_{\text{out}}`$ chỉ đi xuống hướng về lá còn các cạnh trong $`T_{\text{in}}`$ chỉ đi lên rời xa lá, mọi đường đi bước vào $`T_{\text{in}}`$ từ một lá $`v_a`$ chỉ có thể thoát ra qua một cạnh có trọng số Loại 3 dạng $`p \to v_u`$ (với $`a \in \text{range}(p)`$). Tương tự, mọi đường đi bước vào $`T_{\text{out}}`$ qua một cạnh có trọng số Loại 2 dạng $`v_u \to p`$ chỉ có thể thoát ra tại một lá $`v_b`$ với $`b \in \text{range}(p)`$. Do đó không tồn tại đường đi trọng số 0 nào nối hai lá phân biệt $`v_a \neq v_b`$.
2. *Độ phủ chính xác:* Mọi đoạn $`[l, r]`$ phân hoạch thành tối đa $`2 \lceil \log_2 n \rceil`$ nút cây phân đoạn rời nhau, đóng góp $`O(\log n)`$ cạnh cho mỗi thao tác Loại 2/3. Cộng trên $q$ thao tác và $`O(n)`$ cạnh nội bộ của hai cây cho ta $`\lvert E(G') \rvert = O(n + q \log n)`$. Vì mọi trọng số cạnh đều không âm, thuật toán Dijkstra dùng heap nhị phân hoàn thành trong $`O((V' + E') \log V') = O((n + q \log n)\log n)`$. $`\square`$

---

### 3.2 Segment Tree Beats & Chứng minh bằng Hàm Thế năng (吉司机线段树)

**Nguồn:** Ji Ruyi (吉如一, 2016), *《区间最值操作与历史最值问题》* (Luận văn Đội tuyển Quốc gia Trung Quốc); OI Wiki — [Segment Tree Beats](https://oi-wiki.org/ds/seg-beats/).

**Bài toán:** Hỗ trợ trên mảng $`a_1, \dots, a_n`$:
1. Thao tác `chmin` trên đoạn: với mọi $`i \in [l, r]`$, gán $`a_i \leftarrow \min(a_i, x)`$.
2. Truy vấn tổng đoạn: trả về $`\sum_{i=l}^r a_i`$.

**Bất biến của Nút:** Mỗi nút $u$ của cây phân đoạn lưu:
- $`mx_1(u)`$: giá trị lớn nhất chặt trong cây con $u$,
- $`mx_2(u)`$: giá trị lớn thứ hai chặt trong cây con $u$ ($`-\infty`$ nếu mọi phần tử đều bằng nhau),
- $`cnt(u)`$: số lần xuất hiện của $`mx_1(u)`$ trong cây con $u$,
- $`sum(u)`$: tổng mọi phần tử trong cây con $u$.

**Quy tắc Cắt tỉa & Gắn nhãn cho `chmin(u, l, r, x)`:**
- **Điều kiện dừng (Break condition):** Nếu $`x \ge mx_1(u)`$, kết thúc ngay (không có phần tử nào thay đổi).
- **Điều kiện gắn nhãn (Tag condition):** Nếu $`[L_u, R_u] \subseteq [l, r]`$ và $`mx_2(u) < x < mx_1(u)`$, thì *chỉ duy nhất* $`cnt(u)`$ phần tử bằng $`mx_1(u)`$ bị giảm xuống. Cập nhật:

```math
sum(u) \leftarrow sum(u) - cnt(u) \cdot \bigl(mx_1(u) - x\bigr), \qquad mx_1(u) \leftarrow x
```

và đẩy $`mx_1(u)`$ theo cơ chế cập nhật lười xuống các con mỗi khi gọi `push_down(u)` (chỉ cập nhật con $c$ nếu và chỉ nếu $`mx_1(c) > mx_1(u)`$).
- **Đệ quy đi xuống:** Trong trường hợp còn lại ($`x \le mx_2(u)`$), đẩy nhãn xuống và đệ quy vào cả hai con.

**Định lý 3.2 (Ji Ruyi, 2016 — Cận Thế năng Khấu hao):** Khi không có thao tác cộng đoạn, $q$ thao tác `chmin` đoạn và tổng đoạn tốn tổng thời gian $`O((n + q)\log n)`$. Khi có thao tác cộng đoạn xen kẽ, tổng thời gian là $`O((n + q)\log^2 n)`$.

**Phác thảo Chứng minh (Phương pháp Thế năng):**
Với mỗi nút $u$, coi giá trị nhãn của nó là $`mx_1(u)`$. Gọi nút $u$ là **được gắn nhãn (tagged)** nếu $u$ là gốc hoặc $`mx_1(u) \neq mx_1(\text{parent}(u))`$. Định nghĩa hàm thế năng:

```math
\Phi = \sum_{u \in T} \mathbb{I}\bigl[\text{nút } u \text{ được gắn nhãn}\bigr]
```

Ban đầu $`\Phi_0 \le 2n`$.
- Mọi bước duyệt cây phân đoạn *thông thường* (thăm nút giao một phần với $`[l, r]`$ hoặc dừng tại điều kiện gắn nhãn) thăm tối đa $`O(\log n)`$ nút cho mỗi truy vấn, và mỗi lần `push_down` hay tạo nhãn chỉ làm tăng $`\Phi`$ thêm tối đa $`O(1)`$ trên mỗi nút được thăm (tổng cộng $`O(\log n)`$ mỗi truy vấn).
- Mọi **bước đệ quy bổ sung** chỉ xảy ra khi $`[L_u, R_u] \subseteq [l, r]`$ và $`x \le mx_2(u) < mx_1(u)`$. Trong cây con này, *cả hai* giá trị phân biệt $`mx_1(u)`$ và $`mx_2(u)`$ (cùng mọi nhãn lớn hơn hẳn trong cây con) đều bị ép xuống $x$, gộp ít nhất hai lớp nhãn phân biệt thành một. Hệ quả là ít nhất một nút con cháu đang được gắn nhãn bên trong cây con $u$ không còn khác biệt với cha của nó nữa, làm giảm chặt $`\Phi`$ đi ít nhất $1$.
- Vì $`\Phi \ge 0`$ luôn đúng, tổng số bước đệ quy bổ sung qua toàn bộ $q$ truy vấn bị chặn trên bởi $`\Phi_0 + O(q \log n) = O((n + q)\log n)`$. Khi hỗ trợ thêm cộng đoạn, mỗi thao tác cộng đoạn có thể tạo ra $`O(\log n)`$ nhãn phân biệt mới dọc theo hai đường biên, mỗi nhãn ở độ sâu $`O(\log n)`$, dẫn tới độ phức tạp $`O((n + q)\log^2 n)`$. $`\square`$

---

### 3.3 Tích chập Dirichlet & Sàng Du (杜教筛)

**Nguồn:** Ren Zhizhou (任之洲, 2016), *《积性函数求和的几种方法》* (Luận văn Đội tuyển Quốc gia Trung Quốc); OI Wiki — [Du Sieve](https://oi-wiki.org/math/number-theory/du/).

**Bài toán:** Tính $`S(n) = \sum_{i=1}^n f(i)`$ cho một hàm nhân tính $f$ (ví dụ hàm Möbius $`\mu`$ hoặc phi hàm Euler $`\varphi`$) với $`n \le 10^{10}`$ trong thời gian dưới tuyến tính.

**Suy dẫn:** Chọn một hàm nhân tính phụ trợ $g$ sao cho cả $`G(n) = \sum_{i=1}^n g(i)`$ và $`H(n) = \sum_{i=1}^n (f * g)(i)`$ đều tính được trong thời gian $`O(1)`$, trong đó $`(f * g)(k) = \sum_{d \mid k} f(d) g(k/d)`$. Lấy tổng $`(f * g)`$ đến $n$ rồi đổi thứ tự lấy tổng:

```math
\sum_{i=1}^{n} (f * g)(i) = \sum_{i=1}^{n} \sum_{d \mid i} g(d) f\!\left(\frac{i}{d}\right) = \sum_{d=1}^{n} g(d) \sum_{j=1}^{\lfloor n/d \rfloor} f(j) = g(1) S(n) + \sum_{d=2}^{n} g(d)\, S\!\left(\left\lfloor \frac{n}{d} \right\rfloor\right)
```

Chuyển vế để cô lập $`S(n)`$:

```math
g(1) S(n) = \sum_{i=1}^{n} (f * g)(i) - \sum_{d=2}^{n} g(d)\, S\!\left(\left\lfloor \frac{n}{d} \right\rfloor\right)
```

Ví dụ:
- Với $`f = \mu`$, chọn $`g = \mathbf{1}`$ để $`\mu * \mathbf{1} = \varepsilon`$ ($`H(n) = 1`$, $`G(n) = n`$).
- Với $`f = \varphi`$, chọn $`g = \mathbf{1}`$ để $`\varphi * \mathbf{1} = \mathrm{id}`$ ($`H(n) = \frac{n(n+1)}{2}`$, $`G(n) = n`$).

**Định lý 3.3 (Độ phức tạp Dưới tuyến tính):** Tính trước $`S(1 \dots B)`$ bằng sàng tuyến tính trong $`O(B)`$ và ghi nhớ (memoize) các lời gọi đệ quy cho $`S(\lfloor n/k \rfloor)`$ kết hợp chia khối phần nguyên (整除分块, tính $`S(m)`$ trong $`O(\sqrt{m})`$ bước) đạt tổng thời gian $`O(n^{2/3})`$ khi chọn $`B = n^{2/3}`$.

**Chứng minh:** Mọi đối số đệ quy đều có dạng $`\lfloor n / k \rfloor`$. Chỉ các giá trị vượt quá $B$ (tức $`1 \le k \le n / B`$) mới cần tính đệ quy, và nhờ ghi nhớ mỗi giá trị chỉ tính đúng một lần:

```math
T(n) = O(B) + \sum_{k=1}^{\lfloor n/B \rfloor} O\!\left(\sqrt{\frac{n}{k}}\right) = O(B) + O\!\left(\sqrt{n} \int_{1}^{n/B} x^{-1/2}\,dx\right) = O\!\left(B + \frac{n}{\sqrt{B}}\right)
```

Cân bằng $`B = n / \sqrt{B}`$ cho $`B^{3/2} = n \implies B = n^{2/3}`$, thu được $`T(n) = O(n^{2/3})`$. $`\square`$

---

### 3.4 Tìm kiếm nhị phân WQS (Aliens Trick) & Đối ngẫu LP sang Luồng trên Mạng

**Nguồn:** Ding Xiaoman (丁晓漫, 2021), *《再探线性规划对偶在信息学竞赛中的应用》*; OI Wiki — [DP Optimizations](https://oi-wiki.org/dp/opt/) & [Min-Cost Max-Flow](https://oi-wiki.org/graph/flow/min-cost/).

**Tìm kiếm nhị phân WQS (Thư giãn Lagrange):** Giả sử ta cần tìm $`f(k)`$ là chi phí nhỏ nhất để chọn *đúng* $k$ phần tử, với $f$ là hàm lồi rời rạc ($`f(k+1) - f(k) \ge f(k) - f(k-1)`$). Định nghĩa hàm mục tiêu không ràng buộc có phạt:

```math
g(\lambda) = \min_{0 \le x \le n} \bigl(f(x) - \lambda x\bigr)
```

Về mặt hình học, $`g(\lambda)`$ là tung độ gốc của đường tiếp tuyến tựa có hệ số góc $`\lambda`$ với bao lồi dưới của tập điểm $`\{(x, f(x))\}`$. Theo đối ngẫu Legendre-Fenchel:

```math
f(k) = \max_{\lambda \in \mathbb{R}} \bigl(g(\lambda) + \lambda k\bigr)
```

**Bất biến Đồng tuyến (Hàng rào Chống WA Cốt yếu):** Nếu nhiều số nguyên liên tiếp $`k_L, \dots, k_R`$ cùng nằm trên một đoạn thẳng có hệ số góc $`\lambda^*`$, thì tại $`\lambda = \lambda^*`$, cả $`k_L`$ lẫn $`k_R`$ đều cực tiểu hóa $`f(x) - \lambda^* x`$. Bằng cách phá hòa (tie-breaking) nhất quán trong DP bên trong (ví dụ luôn chọn số phần tử **nhỏ nhất** hoặc **lớn nhất** $`c(\lambda)`$ trong số các nghiệm tối ưu) rồi tìm giá trị biên $`\lambda^*`$ sao cho $`c(\lambda^*) \ge k`$, công thức $`g(\lambda^*) + \lambda^* k`$ vẫn **chính xác tuyệt đối** ngay cả khi $`c(\lambda^*) \neq k`$, bởi mọi điểm trên đoạn đồng tuyến đều chia sẻ đúng cùng một tung độ gốc tiếp tuyến $`g(\lambda^*)`$.

**Đối ngẫu LP sang Luồng (Ding Xiaoman, 2021):** Nhiều bài toán tối ưu hóa Tầng 3 trong vòng khu vực/EC-Final Trung Quốc có dạng:

```math
\min \; c^{\top} x \quad \text{với điều kiện} \quad A x \ge b, \quad x \ge 0
```

trong đó mỗi cột của $A$ gồm các số $1$ liên tiếp (phủ đoạn) hoặc có tối đa hai phần tử khác $0$ trái dấu (ràng buộc hiệu). Lấy bài toán đối ngẫu $`\max b^{\top} y`$ với điều kiện $`A^{\top} y \le c, \; y \ge 0`$ rồi áp dụng phép lấy hiệu hàng biến $`A^{\top} y \le c`$ thành đúng hệ phương trình bảo toàn luồng giải được bằng **Luồng cực đại Chi phí cực tiểu (MCMF)** trong thời gian đa thức.

---

### 3.5 Tuyển tập Luận văn Đội tuyển Quốc gia Trung Quốc (国家集训队论文) cho ICPC Tầng 3

Các đội tuyển đại học hàng đầu Trung Quốc coi tuyển tập Luận văn Đội tuyển Quốc gia IOI Trung Quốc của CCF như giáo trình bậc sau đại học. Bảng dưới đây lập chỉ mục 20 luận văn có ảnh hưởng sâu rộng nhất đã được hệ thống hóa trong [ghi chú nghiên cứu](../research/icpc-training-contest-of-top-team-in-china-providing-knowledge-requirements.md):

| Năm | Tác giả | Tên Luận văn (Tiếng Trung) | Đột phá Thuật toán Cốt lõi |
| --- | --- | --- | --- |
| 2003 | 周源 (Zhou Yuan) | 《浅析“最小表示法”思想在字符串循环同构问题中的应用》 | Dịch vòng nhỏ nhất / đẳng cấu vòng của xâu trong thời gian tuyến tính |
| 2004 | 周源 (Zhou Yuan) | 《浅谈数形结合思想在信息学竞赛中的应用》 | Đối ngẫu hình học & diễn giải độ dốc cho quy hoạch động |
| 2007 | 杨哲 (Yang Zhe) | 《SPOJ375 QTREE解法的一些研究》 | Cây động (Link-Cut Tree) & truy vấn đường đi bằng HLD |
| 2009 | 贾志豪 (Jia Zhihao) | 《组合游戏略述——浅谈SG游戏的若干拓展及变形》 | Anti-SG, Multi-SG, Every-SG, trò chơi xóa cạnh đồ thị vô hướng |
| 2012 | 陈立杰 (Chen Lijie) | 《重量平衡树和后缀平衡树在信息学奥赛中的应用》 | Cây cân bằng trọng số & Cây hậu tố cân bằng |
| 2015 | 金策 (Jin Ce) | 《生成函数的运算与组合计数问题》 | Chuỗi lũy thừa hình thức (`inv`, `ln`, `exp`, phương pháp Newton) |
| 2015 | 杜瑜皓 (Du Yuhao) | 《Product命题报告》 | Thiết kế bài toán kiến thiết và toán học nâng cao |
| 2016 | 杜瑜皓 (Du Yuhao) | 《位运算技巧与应用》 | Thao tác bit mức từ máy và kỹ thuật tăng tốc thuật toán |
| 2016 | 吉如一 (Ji Ruyi) | 《区间最值操作与历史最值问题》 | Segment Tree Beats (`chmin`/`chmax`, cực trị lịch sử) |
| 2016 | 任之洲 (Ren Zhizhou) | 《积性函数求和的几种方法》 | Sàng Du & Sàng Zhouge tính tổng hàm nhân tính dưới tuyến tính |
| 2017 | 翁文涛 (Weng Wentao) | 《回文树及其应用》 | Ô-tô-mát đối xứng (PAM / Eertree) & DP đối xứng |
| 2018 | 杨乾澜 (Yang Qianlan) | 《浅谈拟阵的一些拓展及其应用》 | Lý thuyết matroid & đường tăng trong Giao hai matroid |
| 2018 | 迮明涛 (Ze Mingtao) | 全局平衡二叉树 / 动态 DP 相关研究 | Global Balanced BST cho Dynamic DP $`O(\log n)`$ trên cây tĩnh |
| 2020 | 陈孙立 (Chen Sunli) | 《浅谈支配树及其应用》 | Cây thống trị Lengauer-Tarjan & quy dẫn lát cắt có hướng |
| 2021 | 丁晓漫 (Ding Xiaoman) | 《再探线性规划对偶在信息学竞赛中的应用》 | Quy dẫn Đối ngẫu LP sang Luồng cực đại và Luồng chi phí cực tiểu |
| 2021 | 潘佳奇 (Pan Jiaqi) | 《浅谈线性代数与图论的关系》 | Ma trận-Cây Kirchhoff, ghép cặp ma trận Tutte, đồ thị đại số |
| Gần đây | 钱易 (Qian Yi) | 《浅谈亚log数据结构在OI中的应用》 | Cấu trúc dữ liệu dưới-log (van Emde Boas / bit-trie) |
| Gần đây | 马耀华 (Ma Yaohua) | 《浅谈超现实数与不平等博弈》 | Số siêu thực và trò chơi tổ hợp không công bằng |
| Gần đây | 张哲宇 (Zhang Zheyu) | 《浅谈树上分治算法》 | Khung chia để trị theo trọng tâm & theo cạnh trên cây |
| Gần đây | 代晨昕 (Dai Chenxin) | 《后缀树的构建》 | Dựng Cây hậu tố tuyến tính và các phép quy dẫn xâu |

---

## 4. Biến thể, Mở rộng & Tối ưu hóa Hằng số

### 4.1 Các Phép Biến đổi Lai ghép Tần suất Cao trong Kỳ thi Huấn luyện Trung Quốc

Trong NowCoder/HDU Multi-Uni và các chặng Trung Quốc của Universal Cup, các bài mẫu đơn lẻ hiếm khi xuất hiện sau bài D/E. Thay vào đó, đề bài thường kết hợp hai cơ chế trực giao:

1. **Quy dẫn Ngoại tuyến theo Trục thời gian & Đa chiều:**
   - **Chia để trị CDQ (`https://oi-wiki.org/misc/cdq-divide/`):** Khử một chiều của thứ tự bộ phận 3D ($`x_i \le x_j, y_i \le y_j, z_i \le z_j`$) hoặc biến các chuyển trạng thái DP trực tuyến có ràng buộc hình học thành truy vấn cây Fenwick ngoại tuyến trong $`O(n \log^2 n)`$.
   - **Tìm kiếm nhị phân Song song (整体二分):** Trả lời đồng thời $q$ truy vấn ngưỡng độc lập trong $`O((n+q)\log n \log V)`$ bằng cách chia đôi miền giá trị đáp án và phân hoạch các truy vấn sang trái/phải.
   - **Chia để trị theo trục thời gian trên cây phân đoạn (线段树分治) + Rollback DSU:** Xử lý đồng thời thêm *và* xóa cạnh ngoại tuyến trong $`O(q \log q \log n)`$ bằng cách gắn khoảng thời gian tồn tại của mỗi cạnh lên $`O(\log q)`$ nút trên cây thời gian và hoàn tác các phép gộp theo kích thước khi thoát DFS (lưu ý: **tuyệt đối không** dùng nén đường đi với Rollback DSU!).
2. **Lai ghép Cấu trúc Cây & Xâu:**
   - **SAM + Gộp cây phân đoạn:** Dựng cây cha (parent tree) của Ô-tô-mát hậu tố (`https://oi-wiki.org/string/sam/`) và gộp các cây phân đoạn động từ dưới lên để trả lời truy vấn xuất hiện của xâu con bất kỳ trong đoạn văn bản bất kỳ $`[L, R]`$ với tổng thời gian và bộ nhớ $`O(n \log n)`$.
   - **Dynamic DP (DDP) bằng HLD so với Global Balanced BST:** HLD + Cây phân đoạn ma trận hỗ trợ cập nhật điểm cho DP trên cây trong $`O(k^3 \log^2 n)`$; thay HLD bằng **Global Balanced BST** của Ze Mingtao siết chặt xuống $`O(k^3 \log n)`$ với hằng số rất nhỏ.
3. **Chuỗi Xử lý Chuỗi lũy thừa Hình thức (Jin Ce, 2015):**
   - Xây dựng trên nền NTT cơ số 2 lặp ($`P = 998244353 = 119 \cdot 2^{23} + 1`$, căn nguyên thủy $`g = 3`$), phương pháp Newton suy ra `inv`, `ln`, `exp`, và `sqrt` trong $`O(n \log n)`$:

```math
B_{2m}(x) \equiv B_m(x)\bigl(2 - A(x) B_m(x)\bigr) \pmod{x^{2m}}
```

### 4.2 Tối ưu hóa Hằng số (Chuẩn Thi đấu SJTU / THU)

Các nền tảng huấn luyện Trung Quốc (NowCoder, HDU, QOJ, Luogu Ynoi) nổi tiếng với giới hạn thời gian 1–2 giây cực chặt, nơi một cấu trúc `O(n log^2 n)` cài đặt ngây thơ hoặc lạm dụng con trỏ dễ dàng nhận `TIME_LIMIT_EXCEEDED`:

- **Đồ thị Mảng phẳng / Forward-Star (CSR):** Thay `std::vector<std::vector<Edge>>` bằng các mảng liên tiếp `head[]`, `to[]`, `nxt[]`, `w[]` (hoặc CSR một lượt) giúp giảm 2x–4x lỗi cache L1/L2 trong Dinic và Dijkstra.
- **Băm Chống Hack:** Không bao giờ dùng `std::unordered_map` mặc định trên Codeforces hoặc QOJ; hãy dùng hàm băm tùy chỉnh `splitmix64` với `__gnu_pbds::gp_hash_table` (hoặc sắp xếp + tìm kiếm nhị phân).
- **Song song Mức Từ máy (`std::bitset`):** Với bài toán khả năng đến được dày đặc, kiểm tra khả thi balô hoặc ghép cặp hai phía, `std::bitset<N>` giảm $`O(n^3)`$ xuống $`O(n^3 / 64)`$ (thường nhanh hơn cả $`O(n^2 \log n)`$ khi $`n \le 20000`$).
- **Khử Modulo Barrett / Montgomery & Nhập xuất Nhanh:** Trong các vòng lặp modulo dày đặc của NTT/đa thức, tính trước nghịch đảo nhân modulo hoặc dùng `__uint128_t`; với dữ liệu $`> 5 \cdot 10^5`$ số nguyên, tắt đồng bộ stdio (`ios::sync_with_stdio(false); cin.tie(nullptr);`) hoặc dùng bộ đệm `fread`.

### 4.3 Đối chiếu Quốc tế: Hệ sinh thái Trung Quốc so với CP-Algorithms & USACO Guide

| Chiều so sánh | Hệ sinh thái Đội hàng đầu Trung Quốc (OI Wiki + 国家集训队论文 + QOJ) | CP-Algorithms (`cp-algorithms.com`) | USACO Guide (`usaco.guide`) |
| --- | --- | --- | --- |
| Cốt lõi Khu vực Tầng 1–2 | Bao phủ đầy đủ, trọng tâm mạnh vào quy dẫn lai ghép và hằng số chặt | Trùng khớp ~95%; tài liệu tốt cho Dinic, SAM, FFT, 2-SAT, Cây thống trị | Lộ trình Bronze–Platinum có cấu trúc kèm bộ bài CSES/CF chọn lọc |
| Đa thức & FPS | Chủ đề tiêu chuẩn Tầng 3 (`inv`, `ln`, `exp`, `sqrt`, đánh giá đa điểm, nghịch đảo Lagrange) | Bao phủ FFT/NTT và phép toán cơ bản; nhẹ hơn ở tổ hợp FPS nâng cao | Phần lớn ngoài phạm vi ngoài FFT cơ bản |
| Cấu trúc Dữ liệu Nâng cao | Segment Tree Beats, LCT, Global Balanced BST, Tree-in-Tree, ngoại tuyến/chia căn kiểu Ynoi | Có Beats, Treap, Mo, cây phân đoạn bền vững; ít đề cập Global Balanced BST | Có nhắc Beats/Wavelet ở mục Advanced; LCT & Tree-in-Tree hiếm |
| Tối ưu hóa Tổ hợp | Giao hai matroid, Đối ngẫu LP sang Luồng, Luồng tuần hoàn có cận | Có Đơn hình & luồng cơ bản; ít đi sâu Giao hai matroid | Phần lớn ngoài phạm vi |
| Số học Dưới tuyến tính | Sàng Du, Sàng Zhouge, Min_25, Powerful Number | Chỉ số học cổ điển; sàng dưới tuyến tính gần như không có | Ngoài phạm vi |

**Kết luận rút ra:** CP-Algorithms và USACO Guide đủ sức đưa bạn tới **Bạc–Vàng ICPC Khu vực**, còn để bứt phá vào **EC-Final / Top 5% Universal Cup / World Finals**, hệ thống Luận văn Đội tuyển Quốc gia Trung Quốc là yêu cầu bắt buộc.

---

## 5. Cài đặt Tham chiếu Chuẩn (`C++23`) & Hàng rào Phòng tránh Lỗi

### 5.1 Mã nguồn C++23 Sẵn sàng Thi đấu: Tối ưu hóa Dựng đồ thị bằng Cây phân đoạn + Segment Tree Beats

Chương trình `C++23` độc lập dưới đây cài đặt **hai cơ chế tiêu biểu của ICPC Trung Quốc** nhắm thẳng vào hai tag yếu số 1 và số 2 của `Raiden_Shougun` (`segment trees` + `shortest paths`):

1. **`SegTreeGraph` (Tầng 2 — Vàng Khu vực):** Bộ dựng đồ thị cạnh đoạn hai cây (`Out-Tree` + `In-Tree`) kết hợp đường đi ngắn nhất Dijkstra (giải trực tiếp CF `786B` *Legacy* và các bài đường đi ngắn nhất cạnh đoạn của vòng khu vực Trung Quốc trong $`O((n + q \log n)\log n)`$).
2. **`SegTreeBeats` (Tầng 3 — Ji Ruyi, 2016):** Thao tác `chmin` đoạn có cận thế năng + tổng đoạn với bất biến chặt $`mx_1 / mx_2 / cnt`$ trong thời gian khấu hao $`O((n + q)\log n)`$.

Cả hai mô-đun đều tích hợp bộ kiểm thử xác minh tự động đối chiếu với lời giải vét cạn $`O(n^2)`$ / $`O(nq)`$ (minh họa kỷ luật kiểm thử so khớp `对拍` của các đội Trung Quốc).

```cpp
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <limits>
#include <queue>
#include <random>
#include <utility>
#include <vector>

using i64 = std::int64_t;
constexpr i64 INF = std::numeric_limits<i64>::max() / 4;

// ============================================================================
// Mô-đun 1: Tối ưu hóa dựng đồ thị bằng cây phân đoạn + Dijkstra (ICPC Tầng 2)
// Hỗ trợ:
//   1) u -> v với trọng số w
//   2) u -> [l, r] với trọng số w   (Out-Tree: cha -> con, trọng số 0)
//   3) [l, r] -> u với trọng số w   (In-Tree:  con -> cha, trọng số 0)
// Độ phức tạp: O((n + q log n) log n), Bộ nhớ: O(n + q log n)
// ============================================================================
struct SegTreeGraph {
    struct Edge {
        int to;
        i64 w;
    };

    int n = 0;
    int total_nodes = 0;
    std::vector<int> out_id; // nút cây phân đoạn đánh số từ 1 -> id đỉnh đồ thị
    std::vector<int> in_id;
    std::vector<int> leaf_id; // đỉnh gốc i trong [1..n] -> id lá dùng chung
    std::vector<std::vector<Edge>> adj;

    explicit SegTreeGraph(int n_) : n(n_), out_id(4 * n_ + 5), in_id(4 * n_ + 5), leaf_id(n_ + 1) {
        total_nodes = n; // 1..n là các lá chuẩn dùng chung
        for (int i = 1; i <= n; ++i) {
            leaf_id[i] = i;
        }
        adj.resize(8 * n + 5);
        build(1, 1, n);
        adj.resize(total_nodes + 1);
    }

    void add_edge(int u, int v, i64 w) {
        adj[u].push_back({v, w});
    }

    void build(int p, int l, int r) {
        if (l == r) {
            out_id[p] = in_id[p] = leaf_id[l];
            return;
        }
        out_id[p] = ++total_nodes;
        in_id[p] = ++total_nodes;
        int mid = l + (r - l) / 2;
        build(p << 1, l, mid);
        build(p << 1 | 1, mid + 1, r);
        // Out-Tree: cha -> con (trọng số 0)
        add_edge(out_id[p], out_id[p << 1], 0);
        add_edge(out_id[p], out_id[p << 1 | 1], 0);
        // In-Tree: con -> cha (trọng số 0)
        add_edge(in_id[p << 1], in_id[p], 0);
        add_edge(in_id[p << 1 | 1], in_id[p], 0);
    }

    void add_point_to_point(int u, int v, i64 w) {
        add_edge(leaf_id[u], leaf_id[v], w);
    }

    void add_point_to_range(int u, int ql, int qr, i64 w) {
        link_range(1, 1, n, ql, qr, leaf_id[u], w, /*is_point_to_range=*/true);
    }

    void add_range_to_point(int ql, int qr, int u, i64 w) {
        link_range(1, 1, n, ql, qr, leaf_id[u], w, /*is_point_to_range=*/false);
    }

    void link_range(int p, int l, int r, int ql, int qr, int u_node, i64 w, bool is_point_to_range) {
        if (ql <= l && r <= qr) {
            if (is_point_to_range) {
                add_edge(u_node, out_id[p], w);
            } else {
                add_edge(in_id[p], u_node, w);
            }
            return;
        }
        int mid = l + (r - l) / 2;
        if (ql <= mid) {
            link_range(p << 1, l, mid, ql, qr, u_node, w, is_point_to_range);
        }
        if (qr > mid) {
            link_range(p << 1 | 1, mid + 1, r, ql, qr, u_node, w, is_point_to_range);
        }
    }

    std::vector<i64> dijkstra(int src) const {
        std::vector<i64> dist(total_nodes + 1, INF);
        using State = std::pair<i64, int>;
        std::priority_queue<State, std::vector<State>, std::greater<State>> pq;
        dist[leaf_id[src]] = 0;
        pq.push({0, leaf_id[src]});
        while (!pq.empty()) {
            auto [d, u] = pq.top();
            pq.pop();
            if (d != dist[u]) {
                continue; // bỏ qua trạng thái cũ trong heap
            }
            for (const auto& [v, w] : adj[u]) {
                if (d + w < dist[v]) {
                    dist[v] = d + w;
                    pq.push({dist[v], v});
                }
            }
        }
        std::vector<i64> res(n + 1, INF);
        for (int i = 1; i <= n; ++i) {
            res[i] = dist[leaf_id[i]];
        }
        return res;
    }
};

// ============================================================================
// Mô-đun 2: Segment Tree Beats (Ji Ruyi, 2016 — ICPC Trung Quốc Tầng 3)
// Hỗ trợ:
//   1) range_chmin(l, r, x): a[i] = min(a[i], x) với mọi i trong [l, r]
//   2) range_sum(l, r):      tổng các a[i] với i trong [l, r]
// Độ phức tạp: O((n + q) log n) khấu hao
// ============================================================================
struct SegTreeBeats {
    struct Node {
        i64 sum = 0;
        i64 mx1 = -INF;
        i64 mx2 = -INF;
        int cnt = 0;
    };

    int n = 0;
    std::vector<Node> tr;

    explicit SegTreeBeats(const std::vector<i64>& a) : n(static_cast<int>(a.size()) - 1), tr(4 * n + 5) {
        build(1, 1, n, a);
    }

    void pull(int p) {
        const Node& L = tr[p << 1];
        const Node& R = tr[p << 1 | 1];
        tr[p].sum = L.sum + R.sum;
        if (L.mx1 == R.mx1) {
            tr[p].mx1 = L.mx1;
            tr[p].cnt = L.cnt + R.cnt;
            tr[p].mx2 = std::max(L.mx2, R.mx2);
        } else if (L.mx1 > R.mx1) {
            tr[p].mx1 = L.mx1;
            tr[p].cnt = L.cnt;
            tr[p].mx2 = std::max(L.mx2, R.mx1);
        } else {
            tr[p].mx1 = R.mx1;
            tr[p].cnt = R.cnt;
            tr[p].mx2 = std::max(L.mx1, R.mx2);
        }
    }

    void apply_chmin(int p, i64 x) {
        if (x >= tr[p].mx1) {
            return;
        }
        // Bất biến: luôn đảm bảo chặt x > tr[p].mx2 mỗi khi gọi apply_chmin
        tr[p].sum -= static_cast<i64>(tr[p].cnt) * (tr[p].mx1 - x);
        tr[p].mx1 = x;
    }

    void push(int p) {
        apply_chmin(p << 1, tr[p].mx1);
        apply_chmin(p << 1 | 1, tr[p].mx1);
    }

    void build(int p, int l, int r, const std::vector<i64>& a) {
        if (l == r) {
            tr[p] = {a[l], a[l], -INF, 1};
            return;
        }
        int mid = l + (r - l) / 2;
        build(p << 1, l, mid, a);
        build(p << 1 | 1, mid + 1, r, a);
        pull(p);
    }

    void range_chmin(int p, int l, int r, int ql, int qr, i64 x) {
        if (x >= tr[p].mx1) {
            return; // điều kiện dừng (break condition)
        }
        if (ql <= l && r <= qr && x > tr[p].mx2) {
            apply_chmin(p, x); // điều kiện gắn nhãn (tag condition)
            return;
        }
        push(p);
        int mid = l + (r - l) / 2;
        if (ql <= mid) {
            range_chmin(p << 1, l, mid, ql, qr, x);
        }
        if (qr > mid) {
            range_chmin(p << 1 | 1, mid + 1, r, ql, qr, x);
        }
        pull(p);
    }

    i64 range_sum(int p, int l, int r, int ql, int qr) {
        if (ql <= l && r <= qr) {
            return tr[p].sum;
        }
        push(p);
        int mid = l + (r - l) / 2;
        i64 ans = 0;
        if (ql <= mid) {
            ans += range_sum(p << 1, l, mid, ql, qr);
        }
        if (qr > mid) {
            ans += range_sum(p << 1 | 1, mid + 1, r, ql, qr);
        }
        return ans;
    }
};

// Kiểm thử ngẫu nhiên tự xác minh (kỷ luật 对拍 của Trung Quốc)
int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    std::mt19937_64 rng(20261204);

    // 1. Kiểm thử SegTreeGraph so khớp với Dijkstra vét cạn O(n^2)
    {
        const int n = 40;
        const int q = 120;
        SegTreeGraph sg(n);
        std::vector<std::vector<std::pair<int, i64>>> naive(n + 1);

        for (int i = 0; i < q; ++i) {
            int type = static_cast<int>(rng() % 3) + 1;
            int u = static_cast<int>(rng() % n) + 1;
            int l = static_cast<int>(rng() % n) + 1;
            int r = static_cast<int>(rng() % n) + 1;
            if (l > r) {
                std::swap(l, r);
            }
            i64 w = static_cast<i64>(rng() % 1000) + 1;
            if (type == 1) {
                sg.add_point_to_point(u, l, w);
                naive[u].push_back({l, w});
            } else if (type == 2) {
                sg.add_point_to_range(u, l, r, w);
                for (int v = l; v <= r; ++v) {
                    naive[u].push_back({v, w});
                }
            } else {
                sg.add_range_to_point(l, r, u, w);
                for (int v = l; v <= r; ++v) {
                    naive[v].push_back({u, w});
                }
            }
        }

        auto d_fast = sg.dijkstra(1);
        std::vector<i64> d_slow(n + 1, INF);
        d_slow[1] = 0;
        std::priority_queue<std::pair<i64, int>, std::vector<std::pair<i64, int>>, std::greater<>> pq;
        pq.push({0, 1});
        while (!pq.empty()) {
            auto [d, u] = pq.top();
            pq.pop();
            if (d != d_slow[u]) {
                continue;
            }
            for (auto [v, w] : naive[u]) {
                if (d + w < d_slow[v]) {
                    d_slow[v] = d + w;
                    pq.push({d_slow[v], v});
                }
            }
        }
        assert(d_fast == d_slow);
    }

    // 2. Kiểm thử SegTreeBeats so khớp với cập nhật mảng vét cạn
    {
        const int n = 80;
        const int q = 400;
        std::vector<i64> a(n + 1);
        for (int i = 1; i <= n; ++i) {
            a[i] = static_cast<i64>(rng() % 1000000) - 500000;
        }
        SegTreeBeats st(a);
        for (int i = 0; i < q; ++i) {
            int l = static_cast<int>(rng() % n) + 1;
            int r = static_cast<int>(rng() % n) + 1;
            if (l > r) {
                std::swap(l, r);
            }
            if (rng() % 2 == 0) {
                i64 x = static_cast<i64>(rng() % 1000000) - 500000;
                st.range_chmin(1, 1, n, l, r, x);
                for (int j = l; j <= r; ++j) {
                    a[j] = std::min(a[j], x);
                }
            } else {
                i64 fast_sum = st.range_sum(1, 1, n, l, r);
                i64 slow_sum = 0;
                for (int j = l; j <= r; ++j) {
                    slow_sum += a[j];
                }
                assert(fast_sum == slow_sum);
            }
        }
    }

    std::cout << "All C++23 stress-test assertions passed.\n";
    return 0;
}
```

### 5.2 Danh sách Kiểm tra Bẫy & Bất biến (Cá nhân hóa cho `Raiden_Shougun`)

Vì lịch sử nộp bài của bạn bị chi phối bởi **`WRONG_ANSWER` (52)** cùng một số ít **`RUNTIME_ERROR` (4)** và **`TIME_LIMIT_EXCEEDED` (4)**, hãy áp dụng chặt danh sách kiểm tra trước khi nộp bài theo chuẩn đội tuyển SJTU/THU:

1. **Phòng chống Tràn số (`WRONG_ANSWER`):** Luôn dùng `int64_t` (`i64`) cho khoảng cách đường đi ngắn nhất, tổng cây phân đoạn và trạng thái DP; đặt `INF = numeric_limits<i64>::max() / 4` (không bao giờ dùng `LLONG_MAX` vì sẽ tràn khi cộng `d + w`). Với phép nhân modulo khi $`M > 10^9`$, ép kiểu trung gian qua `__int128_t`.
2. **Giá trị Lính canh cho Lớn thứ hai chặt (`WRONG_ANSWER`):** Trong Segment Tree Beats, khởi tạo `mx2 = -INF` (nhỏ hơn hẳn mọi giá trị âm khả dĩ của mảng, không bao giờ dùng `0` hay `-1`), và đảm bảo bất biến chặt `mx1 > mx2` khi gộp hai nút con.
3. **Cô lập Chiều của Hai cây (`WRONG_ANSWER`):** Không bao giờ dùng chung nút trong giữa Out-Tree và In-Tree trong Tối ưu hóa dựng đồ thị bằng cây phân đoạn; chỉ duy nhất $n$ đỉnh lá được phép dùng chung.
4. **Kỷ luật Rollback DSU (`WRONG_ANSWER` / `TIME_LIMIT_EXCEEDED`):** Khi dùng Chia để trị theo trục thời gian trên cây phân đoạn, **tắt nén đường đi** (`find` phải là vòng lặp thuần `while (p[x] != x) x = p[x];`) và chỉ gộp theo kích thước/hạng để mỗi bước hoàn tác tốn đúng $`O(1)`$.
5. **Phá hòa trong Tìm kiếm nhị phân WQS (`WRONG_ANSWER`):** Trong WQS Binary Search, luôn phá hòa tất định theo số lượng phần tử (luôn ưu tiên ít phần tử nhất hoặc luôn ưu tiên nhiều phần tử nhất) để đoạn đồng tuyến không bỏ sót $k$.
6. **Bộ nhớ & Giới hạn Mảng (`RUNTIME_ERROR` / `MEMORY_LIMIT_EXCEEDED`):** Cấp phát `4 * n + 5` cho cây phân đoạn chuẩn, `8 * n + 5` cho đồ thị hai cây, và `n * (log2(n) + 2)` nút cấp phát trước cho cây phân đoạn bền vững.
7. **Kiểm thử Ngẫu nhiên Tự động (`对拍`):** Trước khi nộp bất kỳ bài DP, cây phân đoạn hay quy dẫn đồ thị không tầm thường nào, hãy viết một hàm vét cạn 20 dòng trên $`n \le 20`$ và chạy 1.000 bộ test ngẫu nhiên (như trong hàm `main()` ở trên).

---

## 6. Bộ Bài tập Chọn lọc theo Chủ đề (Thang Luyện tập Cá nhân hóa)

Mọi bài Codeforces dưới đây đều đã được **xác minh đối chiếu với `solved_problem_ids` trong `data/cf_profile.json` với độ trùng lặp bằng 0**. Thang bài tập trải đều trên **Codeforces**, **Luogu**, và **QOJ** nhằm mô phỏng đúng tiến trình của các đội tuyển ICPC đại học hàng đầu Trung Quốc, đồng thời đánh thẳng vào các tag yếu của `Raiden_Shougun` (`segment trees`, `shortest paths`, `dsu`, `strings`, `graphs`, `dp`).

### Tầng 1 — Nền tảng / Khởi động (Dưới Dải Mục tiêu / Khóa chắc Mẫu cài đặt)

| Nền tảng & Mã bài (Liên kết Trực tiếp) | Rating / Độ khó | Biến thể / Kỹ thuật con Kiểm tra | Gợi ý Khởi đầu 1 dòng (Không lộ lời giải) |
| --- | --- | --- | --- |
| Luogu [`P3372`](https://www.luogu.com.cn/problem/P3372) | Luogu 普及+/提高 (~CF 1500) | Cây phân đoạn 1 (Cộng đoạn + Tổng đoạn với Cập nhật lười) | Lưu nhãn cộng lười tại mỗi nút và đẩy xuống hai con trước khi đệ quy vào đoạn giao một phần. |
| Luogu [`P3373`](https://www.luogu.com.cn/problem/P3373) | Luogu 普及+/提高 (~CF 1600) | Cây phân đoạn 2 (Nhãn lười kép: Nhân đoạn + Cộng đoạn) | Duy trì cặp nhãn afin $`(mul, add)`$ và luôn áp dụng phép nhân trước phép cộng khi `push_down`. |
| Luogu [`P3376`](https://www.luogu.com.cn/problem/P3376) | Luogu 提高+/省选- (~CF 1700) | Luồng cực đại (Thuật toán Dinic kèm Tối ưu con trỏ cung hiện tại) | Dựng đồ thị phân tầng bằng BFS ở mỗi pha và tịnh tiến con trỏ cung hiện tại tại từng đỉnh trong DFS để tránh duyệt lại cạnh đã bão hòa. |
| Luogu [`P3803`](https://www.luogu.com.cn/problem/P3803) | Luogu 提高+/省选- (~CF 1750) | Nhân đa thức (FFT / NTT Cơ số 2 Lặp) | Đệm độ dài lên lũy thừa của 2, thực hiện hoán vị đảo bit và chạy biến đổi cánh bướm trong $`O(n \log n)`$. |

### Tầng 2 — Dải Mục tiêu Cốt lõi (CF 1800–2300 / Bạc–Vàng Khu vực Trung Quốc)

| Nền tảng & Mã bài (Liên kết Trực tiếp) | Rating / Độ khó | Biến thể / Kỹ thuật con Kiểm tra | Gợi ý Khởi đầu 1 dòng (Không lộ lời giải) |
| --- | --- | --- | --- |
| Codeforces [`380C`](https://codeforces.com/problemset/problem/380/C) | CF 2000 | Gộp vị nhóm không giao hoán trên cây phân đoạn (Sereja and Brackets) | Lưu `(matched, open_left, close_right)` tại mỗi nút và ghép `L.open_left` với `R.close_right` khi gộp. |
| Luogu [`P3834`](https://www.luogu.com.cn/problem/P3834) | Luogu 提高+/省选- (~CF 1950) | Cây phân đoạn bền vững (Chairman Tree — Phần tử nhỏ thứ $k$ tĩnh trên đoạn) | Nén tọa độ giá trị, dựng các cây phân đoạn giá trị tiền tố dùng chung nhánh không đổi, và đi xuống trên hiệu hai phiên bản $`T_r - T_{l-1}`$. |
| Codeforces [`319C`](https://codeforces.com/problemset/problem/319/C) | CF 2100 | Kỹ thuật bao lồi (斜率优化 DP — Kalila and Dimna) | Viết lại công thức chuyển trạng thái thành tối thiểu hóa $`b_j \cdot a_i + dp_j`$ và khai thác tính đơn điệu của độ dốc $`b_j`$ bằng hàng đợi hai đầu (deque). |
| Codeforces [`52C`](https://codeforces.com/problemset/problem/52/C) | CF 2200 | Cây phân đoạn cập nhật lười & Tách đoạn vòng tròn (Circular RMQ) | Tách mọi truy vấn vòng qua cuối mảng $`l > r`$ thành hai truy vấn tuyến tính rời nhau $`[l, n-1]`$ và $`[0, r]`$ trên cây phân đoạn min-lazy. |
| Codeforces [`786B`](https://codeforces.com/problemset/problem/786/B) | CF 2300 | Tối ưu hóa dựng đồ thị bằng cây phân đoạn + Dijkstra (Legacy) | Dựng riêng hai cây phân đoạn Out-Tree và In-Tree chỉ dùng chung $n$ lá, sau đó chạy Dijkstra chuẩn. |
| Codeforces [`600E`](https://codeforces.com/problemset/problem/600/E) | CF 2300 | DSU trên cây / Gộp nhỏ vào lớn (Lomsat gelral) | Xử lý các cây con nhẹ trước rồi xóa sạch, giữ nguyên mảng tần suất của con nặng và gộp các cây con nhẹ vào đó. |

### Tầng 3 — Vượt ngưỡng / Chuẩn Olympiad (CF 2400–2700+, Luogu 省选/NOI, QOJ Universal Cup)

| Nền tảng & Mã bài (Liên kết Trực tiếp) | Rating / Độ khó | Biến thể / Kỹ thuật con Kiểm tra | Gợi ý Khởi đầu 1 dòng (Không lộ lời giải) |
| --- | --- | --- | --- |
| Codeforces [`713C`](https://codeforces.com/problemset/problem/713/C) | CF 2300 (kỹ thuật Tầng 3) | Tối ưu hóa DP bằng Slope Trick (Sonya and Problem Without a Legend) | Dịch $`a_i \leftarrow a_i - i`$ để đổi tăng chặt thành không giảm, rồi theo dõi các điểm gãy đổi độ dốc trong max-heap. |
| Codeforces [`1082G`](https://codeforces.com/problemset/problem/1082/G) | CF 2400 | Đồ thị con đóng tổng trọng số cực đại / Mô hình hóa Min-Cut (Petya and Graph) | Mô hình hóa mỗi cạnh thành một đỉnh trọng số dương phụ thuộc vào hai đầu mút trọng số âm rồi lấy tổng trọng số cạnh trừ lát cắt cực tiểu $`S-T`$. |
| Luogu [`P4238`](https://www.luogu.com.cn/problem/P4238) | Luogu 省选/NOI- (~CF 2400) | Nghịch đảo nhân Chuỗi lũy thừa Hình thức (Lặp Newton + NTT) | Nhân đôi bậc chính xác từ $m$ lên $`2m`$ qua công thức $`B_{2m} \equiv B_m(2 - A B_m) \pmod{x^{2m}}`$ dùng NTT modulo $`998244353`$. |
| Codeforces [`1439C`](https://codeforces.com/problemset/problem/1439/C) | CF 2600 | Segment Tree Beats / Tìm kiếm nhị phân trên cây phân đoạn (Greedy Shopping) | Duy trì tính đơn điệu bằng thao tác `chmax` đoạn (tương đương gán đoạn trên một hậu tố) và nhảy tham lam bằng tìm kiếm trực tiếp trên cây phân đoạn. |
| Codeforces [`235C`](https://codeforces.com/problemset/problem/235/C) | CF 2700 | Khớp dịch vòng bằng Ô-tô-mát hậu tố (Cyclical Quest) | Nối đôi xâu truy vấn với chính nó ($`q + q`$), trượt cửa sổ độ dài $`\lvert q \rvert`$ trên SAM của văn bản và đánh dấu trạng thái đã thăm theo từng truy vấn để tránh đếm trùng. |
| QOJ [`Universal Cup & Chinese Contests`](https://qoj.ac/contests) (ví dụ: 3rd UCup Stage 14 Harbin / Stage 15 Chengdu / Stage 16 Nanjing / Stage 25 Hangzhou) | QOJ / WF–EC-Final (~CF 2000–3200 trọn bộ 5 giờ) | Mô phỏng Kỳ thi ICPC 5 giờ của Các đội Hàng đầu Trung Quốc & Kỹ thuật Lai ghép | Chạy VP nghiêm ngặt 5 giờ (tương ứng CF Gym [`105486`](https://codeforces.com/gym/105486) Chengdu, [`105484`](https://codeforces.com/gym/105484) Nanjing, [`105459`](https://codeforces.com/gym/105459) Harbin) và giải bù thêm +2 bài vượt trên số bài giải trực tiếp. |

### Lịch Huấn luyện 4 Tuần theo Phong cách Trung Quốc Khuyến nghị cho `Raiden_Shougun`

1. **Tuần 1 (Lấp đầy Khoảng trống `segment trees` = 0):** Hoàn thành `P3372` -> `P3373` -> `380C` -> `52C` -> `P3834`, sau đó chạy 1 buổi VP trên **2024 ICPC Asia Chengdu Regional** ([CF Gym 105486](https://codeforces.com/gym/105486)).
2. **Tuần 2 (Đồ thị, Đường đi ngắn nhất & Luồng):** Hoàn thành `P3376` -> `786B` -> `1082G`, sau đó chạy 1 buổi VP trên **2024 ICPC Asia Kunming Regional** ([CF Gym 105588](https://codeforces.com/gym/105588)).
3. **Tuần 3 (Cây, Tối ưu hóa DP & DSU):** Hoàn thành `319C` -> `600E` -> `713C`, sau đó chạy 1 buổi VP trên **2024 CCPC Harbin Regional** ([CF Gym 105459](https://codeforces.com/gym/105459)).
4. **Tuần 4 (Bước vào Tầng 3 — Xâu, Beats & FPS):** Hoàn thành `P3803` -> `P4238` -> `1439C` -> `235C`, sau đó chạy 1 buổi VP trên **2024 ICPC Asia Nanjing Regional** ([CF Gym 105484](https://codeforces.com/gym/105484)) hoặc một chặng Trung Quốc thuộc **3rd Universal Cup** trên [QOJ](https://qoj.ac/contests).

---

## 7. Trích dẫn Nguồn Sơ cấp

### Tài liệu Nghiên cứu Đi kèm
- [Ghi chú Nghiên cứu Sơ cấp: Các kỳ thi Huấn luyện ICPC của Các đội Hàng đầu Trung Quốc & Hệ thống Yêu cầu Kiến thức](../research/icpc-training-contest-of-top-team-in-china-providing-knowledge-requirements.md)

### Tài liệu Chuẩn OI Wiki (`https://oi-wiki.org/`)
- Trang gốc OI Wiki & Nhập xuất Thi đấu: `https://oi-wiki.org/`, `https://oi-wiki.org/contest/io/`, `https://oi-wiki.org/basic/complexity/`
- Cấu trúc Dữ liệu: `https://oi-wiki.org/ds/seg/`, `https://oi-wiki.org/ds/seg-beats/`, `https://oi-wiki.org/ds/persistent-seg/`, `https://oi-wiki.org/ds/lct/`
- Tối ưu hóa Quy hoạch Động: `https://oi-wiki.org/dp/opt/`, `https://oi-wiki.org/dp/opt/monotone-queue/`, `https://oi-wiki.org/dp/opt/slope/`, `https://oi-wiki.org/dp/opt/quadrangle/`
- Đồ thị & Luồng trên Mạng: `https://oi-wiki.org/graph/shortest-path/`, `https://oi-wiki.org/graph/flow/`, `https://oi-wiki.org/graph/flow/max-flow/`, `https://oi-wiki.org/graph/flow/min-cut/`, `https://oi-wiki.org/graph/flow/min-cost/`, `https://oi-wiki.org/graph/dominator-tree/`
- Thuật toán Xâu: `https://oi-wiki.org/string/kmp/`, `https://oi-wiki.org/string/sa/`, `https://oi-wiki.org/string/sam/`, `https://oi-wiki.org/string/general-sam/`
- Toán học, Đa thức, Hình học & Lý thuyết Trò chơi: `https://oi-wiki.org/math/poly/`, `https://oi-wiki.org/math/poly/fft/`, `https://oi-wiki.org/math/poly/inv/`, `https://oi-wiki.org/math/number-theory/du/`, `https://oi-wiki.org/geometry/convex-hull/`, `https://oi-wiki.org/math/game-theory/`, `https://oi-wiki.org/misc/cdq-divide/`

### Luận văn Đội tuyển Quốc gia Trung Quốc (国家集训队论文)
- 吉如一 (Ji Ruyi, 2016), *《区间最值操作与历史最值问题》* — Segment Tree Beats & chứng minh bằng hàm thế năng.
- 任之洲 (Ren Zhizhou, 2016), *《积性函数求和的几种方法》* — Sàng Du & Sàng Zhouge.
- 金策 (Jin Ce, 2015), *《生成函数的运算与组合计数问题》* — Các phép toán chuỗi lũy thừa hình thức & đếm tổ hợp.
- 丁晓漫 (Ding Xiaoman, 2021), *《再探线性规划对偶在信息学竞赛中的应用》* — Quy dẫn Đối ngẫu LP sang luồng trên mạng.
- 迮明涛 (Ze Mingtao, 2018), Global Balanced BST & Dynamic DP $`O(\log n)`$.
- Các luận văn trích dẫn bổ sung (Zhou Yuan 2003/2004, Yang Zhe 2007, Jia Zhihao 2009, Chen Lijie 2012, Du Yuhao 2015/2016, Weng Wentao 2017, Yang Qianlan 2018, Chen Sunli 2020, Pan Jiaqi 2021, Qian Yi, Ma Yaohua, Zhang Zheyu, Dai Chenxin) được lập chỉ mục đầy đủ tại Mục 3.5 và [Ghi chú Nghiên cứu](../research/icpc-training-contest-of-top-team-in-china-providing-knowledge-requirements.md).

### Nền tảng Kỳ thi, Kho Lưu trữ & Đối chiếu Quốc tế
- **QOJ & The Universal Cup:** `https://qoj.ac/contests`, `https://ucup.ac/`
- **NowCoder Multi-University Training:** `https://ac.nowcoder.com/`
- **Khung chương trình NOI của CCF:** `https://www.noi.cn/`
- **Codeforces Gym các Vòng Khu vực Trung Quốc (2024):** Thành Đô (`https://codeforces.com/gym/105486`), Nam Kinh (`https://codeforces.com/gym/105484`), Thẩm Dương (`https://codeforces.com/gym/105578`), Côn Minh (`https://codeforces.com/gym/105588`), Cáp Nhĩ Tân (`https://codeforces.com/gym/105459`), Tế Nam (`https://codeforces.com/gym/105540`)
- **Các bài chuẩn Codeforces Main Archive:** `380C`, `52C`, `786B`, `319C`, `600E`, `713C`, `1082G`, `1439C`, `235C` (`https://codeforces.com/problemset/problem/<contest>/<index>`)
- **Kho Bài mẫu Luogu:** `P3372`, `P3373`, `P3376`, `P3803`, `P3834`, `P4238` (`https://www.luogu.com.cn/problem/<ID>`)
- **Đối chiếu Quốc tế:** CP-Algorithms (`https://cp-algorithms.com/`), USACO Guide (`https://usaco.guide/`), ICPC Global (`https://icpc.global/`)
