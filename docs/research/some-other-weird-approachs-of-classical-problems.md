# Ghi chú Nghiên cứu Nguồn Gốc: Các Cách Tiếp cận Phi Cổ điển ("Lạ") cho Bài toán Thi đấu Kinh điển

- **Ngày biên soạn (UTC):** 2026-12-04
- **Chủ đề mục tiêu:** Một số cách tiếp cận phi cổ điển / chuyển đổi góc nhìn ("lạ") cho các bài toán Lập trình Thi đấu kinh điển
- **Hiệu chỉnh theo hồ sơ:** `Raiden_Shougun` (Rating 1764, Expert; Dải luyện tập khuyến nghị 1800–2000; Ngôn ngữ ưu tiên `C++23`; Nhóm tag cốt lõi còn yếu: `segment trees` (0), `shortest paths` (1), `bitmasks` (2), `dsu` (2), `divide and conquer` (2), `strings` (3), `graphs` (5); Phán quyết không AC chiếm ưu thế: `WRONG_ANSWER` 52/126)
- **Thứ tự ưu tiên nguồn (`SPEC.md` §2.3):**
  1. OI Wiki (`https://oi-wiki.org/`)
  2. Luận văn Đội tuyển Quốc gia Trung Quốc (国家集训队论文 / Tuyển tập luận văn NOI & IOI Trung Quốc)
  3. Codeforces API & Lời giải chính thức (`https://codeforces.com/apiHelp`), Luogu (`https://www.luogu.com.cn/`), và QOJ (`https://qoj.ac/`)
  4. Đối chiếu nguồn quốc tế (CP-Algorithms, USACO Guide)

---

## 1. Nguồn Gốc từ OI Wiki (`https://oi-wiki.org/`)

### 1.1 Thay thế Cấu trúc Dữ liệu Nặng bằng Kỹ thuật Offline Phi Cổ điển

#### A. Tìm kiếm Nhị phân Song song (Parallel Binary Search / 整体二分) — `https://oi-wiki.org/misc/parallel-binsearch/`

- **Bài toán kinh điển:** Trả lời $Q$ truy vấn tìm phần tử nhỏ thứ $k$ trên đoạn (tĩnh hoặc có cập nhật điểm) hoặc các bài toán ngưỡng nhiều truy vấn. Cách làm online chuẩn đòi hỏi Persistent Segment Tree (Cây Chủ tịch / Chair Tree) hoặc Fenwick-of-Segment-Trees 2D (bộ nhớ $`O(N \log^2 N)`$).
- **Cách tiếp cận phi cổ điển:** Tìm kiếm nhị phân **đồng thời** tất cả $Q$ truy vấn trên miền giá trị $`[L, R]`$ mà chỉ dùng một Fenwick Tree 1D (bộ nhớ $`O(N)`$).
- **Năm điều kiện cần (OI Wiki):**
  1. Đáp án của mỗi truy vấn có thể tìm kiếm nhị phân được (vị từ đơn điệu).
  2. Đóng góp của các phép cập nhật vào vị từ kiểm tra là độc lập lẫn nhau.
  3. Đóng góp của mỗi phép cập nhật là một đại lượng cố định, không phụ thuộc vào ngưỡng nhị phân hiện tại `mid`.
  4. Các đóng góp có tính giao hoán và kết hợp (tính cộng).
  5. Cho phép xử lý offline.
- **Độ phức tạp:** Nếu bước kiểm tra ở tầng $`[L, R]`$ chỉ chạm tới đúng tập thao tác và truy vấn được truyền vào lời gọi đệ quy đó (bất biến sống còn: tuyệt đối không xóa sạch toàn bộ Fenwick Tree; chỉ hoàn tác đúng các cập nhật đã áp dụng trong lời gọi hiện tại), thì mỗi thao tác tham gia tối đa $`O(\log V)`$ tầng, cho độ phức tạp thời gian $`O((N + Q) \log V \log N)`$ và không gian $`O(N + Q)`$.

#### B. Chia để trị CDQ (CDQ Divide & Conquer / CDQ 分治) — `https://oi-wiki.org/misc/cdq-divide/`

- **Bài toán kinh điển:** Đếm cặp thứ tự bộ phận 3 chiều ($`x_i \le x_j, y_i \le y_j, z_i \le z_j`$), truy vấn điểm 2D động, và Quy hoạch động 1D/1D có chuyển trạng thái không đơn điệu. Cách làm online chuẩn dùng cây lồng cây 2D (bộ nhớ $`O(N \log^2 N)`$).
- **Cách tiếp cận phi cổ điển:** Xem trục thời gian (hoặc tọa độ thứ nhất) như cây đệ quy merge-sort. Để tính đóng góp từ nửa trái sang nửa phải:
  1. Đệ quy giải $`[l, m]`$ (với Quy hoạch động, bắt buộc duyệt trung thứ tự: trái $`\to`$ giao nhau $`\to`$ phải; với bài toán đếm điểm tĩnh thì duyệt hậu thứ tự cũng hợp lệ).
  2. Sắp xếp $`[l, m]`$ và $`[m+1, r]`$ theo tọa độ thứ hai $`y`$, quét bằng hai con trỏ và duy trì tọa độ thứ ba $`z`$ trên Fenwick Tree 1D.
  3. Hoàn tác các mục Fenwick Tree đã chèn từ $`[l, m]`$ (tuyệt đối không `memset` toàn bộ mảng!).
  4. Đệ quy giải $`[m+1, r]`$.
- **Độ phức tạp:** Thời gian $`O(N \log^2 N)`$, không gian $`O(N)`$.

#### C. Chia để trị trên Cây Phân đoạn theo Thời gian (Segment Tree Divide & Conquer on Time / 线段树分治) — `https://oi-wiki.org/ds/seg-offline/`

- **Bài toán kinh điển:** Duy trì tính liên thông động / đồ thị hai phía động dưới cả thao tác thêm cạnh VÀ xóa cạnh. Các thuật toán tất định online (Holm–de Lichtenberg–Thorup / Euler Tour Trees) cực kỳ phức tạp để cài đặt.
- **Cách tiếp cận phi cổ điển:** Triệt tiêu hoàn toàn thao tác xóa bằng cách ánh xạ khoảng thời gian tồn tại $`[l_e, r_e]`$ của mỗi cạnh lên $`O(\log T)`$ nút chuẩn trên một Segment Tree dựng theo trục thời gian $`[1, T]`$.
- **Cơ chế thực thi:** Chạy đúng một lần DFS trên Segment Tree thời gian kết hợp với **Rollback DSU** (gộp theo hạng/kích thước **không** nén đường đi, ghi lại mỗi lần gộp vào ngăn xếp):
  - Khi đi vào nút `u`: áp dụng toàn bộ các cạnh lưu tại `u` vào Rollback DSU.
  - Tại nút lá `t`: trả lời truy vấn tại thời điểm `t` trong $`O(1)`$ hoặc $`O(\log N)`$.
  - Khi rời khỏi nút `u`: bật ngăn xếp hoàn tác trở về đúng kích thước snapshot đã lưu.
- **Độ phức tạp:** Mỗi cạnh được chèn vào $`O(\log T)`$ nút; mỗi lần chèn/hoàn tác mất $`O(\log N)`$. Tổng thời gian $`O((Q + M \log T) \log N)`$, không gian $`O(N + M \log T)`$.

#### D. Hàng đợi Hai Ngăn xếp / Gộp Cửa sổ Trượt (Two-Stack Queue / SWAG / 双栈模拟队列) — `https://oi-wiki.org/ds/queue/`

- **Bài toán kinh điển:** Duy trì giá trị tổng hợp của cửa sổ trượt $`[l, r]`$ (hoặc hai con trỏ) cho một phép toán nửa nhóm có tính kết hợp nhưng **không khả nghịch** (ví dụ: `gcd` trên đoạn, tích ma trận trên đoạn, vector Quy hoạch động cái túi 0/1, cơ sở tuyến tính trên đoạn). Cách làm chuẩn dùng Segment Tree hoặc Sparse Table ($`O(N \log N)`$ hoặc $`O(N \log N \cdot W)`$).
- **Cách tiếp cận phi cổ điển:** Mô phỏng hàng đợi bằng hai ngăn xếp: **ngăn xếp sau** (`S_in`) lưu giá trị gộp hậu tố từ điểm chia sang phải, và **ngăn xếp trước** (`S_out`) lưu giá trị gộp tiền tố từ điểm chia sang trái.
  - `push_back(x)`: đẩy `x` vào `S_in`, cập nhật `agg_in = agg_in ⊕ x`.
  - `pop_front()`: nếu `S_out` rỗng, lần lượt bật từng phần tử khỏi `S_in` và đẩy sang `S_out`, đồng thời tính lại giá trị gộp từ đáy `S_out` lên đỉnh (`O(k)` cho `k` phần tử). Sau đó bật đỉnh của `S_out`.
  - `query()`: kết hợp `S_out.top().agg ⊕ S_in.top().agg` chỉ bằng **đúng một** phép gộp nửa nhóm!
- **Chứng minh thế năng:** Đặt hàm thế năng $`\Phi = |S_{\text{in}}|`$. Mỗi lệnh `push_back` tăng $`\Phi`$ thêm 1 (chi phí khấu hao $`O(1)`$). Một lần tái dựng chuyển $`k`$ phần tử từ `S_in` sang `S_out` tốn $`k`$ phép gộp nhưng giảm $`\Phi`$ đi $`k`$, nên chi phí khấu hao mỗi thao tác chặt là $`O(1)`$ phép gộp nửa nhóm (chẳng hạn tổng $`O(N)`$ cho GCD cửa sổ trượt thay vì $`O(N \log N)`$!).

---

### 1.2 Lý thuyết Đồ thị: Đại số, Định hướng Bậc, và Mẹo Cạnh Ẩn

#### A. Đếm Chu trình 3 đỉnh & 4 đỉnh bằng Định hướng theo Bậc (三元环 / 四元环计数) — `https://oi-wiki.org/graph/rings-count/`

- **Bài toán kinh điển:** Đếm số tam giác ($`C_3`$) hoặc chu trình độ dài 4 ($`C_4`$) trong đơn đồ thị vô hướng $`G = (V, E)`$ gồm $`n`$ đỉnh và $`m`$ cạnh. Liệt kê ngây thơ tốn $`O(n^3)`$ hoặc $`O(nm)`$.
- **Cách tiếp cận phi cổ điển:** Định hướng mọi cạnh vô hướng $`(u, v)`$ từ đầu mút có bậc nhỏ hơn sang đầu mút có bậc lớn hơn (phá hòa theo chỉ số đỉnh):

```math
u \to v \iff \bigl(\deg(u) < \deg(v)\bigr) \lor \bigl(\deg(u) = \deg(v) \land u < v\bigr)
```

- **Chứng minh chặn bậc ra (OI Wiki):**
  - Đồ thị sau định hướng là một DAG đúng nghĩa.
  - Với mọi đỉnh $`u`$, bậc ra thỏa mãn $`\deg^+(u) \le \sqrt{2m}`$.
  - *Chứng minh:* Mọi đỉnh kề ra $`v`$ của $`u`$ đều có $`\deg(v) \ge \deg(u) \ge \deg^+(u)`$. Cộng bậc trên toàn bộ các đỉnh kề ra của $`u`$ thu được $`(\deg^+(u))^2 \le \sum_{u \to v} \deg(v) \le \sum_{w \in V} \deg(w) = 2m`$, suy ra $`\deg^+(u) \le \sqrt{2m}`$.
- **Đếm tam giác ($`O(m \sqrt{m})`$):** Mọi tam giác trong $`G`$ trở thành duy nhất một cấu hình có hướng $`u \to v, u \to w, v \to w`$. Với từng $`u`$, đánh dấu mọi $`u \to v`$, sau đó với từng $`u \to v`$ duyệt $`v \to w`$ và đếm các $`w`$ đã đánh dấu. Tổng số bước lặp:

```math
\sum_{u \in V} \sum_{u \to v} \deg^+(v) = \sum_{(u, v) \in E} \deg^+(v) \le m \sqrt{2m} = O(m \sqrt{m})
```

- **Đếm chu trình 4 đỉnh ($`O(m \sqrt{m})`$):** Mọi chu trình 4 đỉnh có duy nhất một đỉnh $`u`$ đạt hạng lớn nhất theo thứ tự bậc. Liệt kê các đường đi $`u - v \to w`$ (cạnh đầu đi trên đồ thị vô hướng tới mọi $`v`$ có hạng $`< u`$, cạnh sau đi trên DAG có hướng $`v \to w`$ với hạng $`w < u`$). Đếm số cặp đường đi chung hai đầu mút $`(u, w)`$ qua mảng tần suất `cnt[w]` cho chính xác số lượng $`C_4`$ trong $`O(m \sqrt{m})`$.

#### B. Thuật toán Borůvka cho Đồ thị Đầy đủ Ẩn (Borůvka 最小生成树) — `https://oi-wiki.org/graph/mst/`

- **Bài toán kinh điển:** Tìm Cây khung Nhỏ nhất (MST) trên đồ thị đầy đủ $`n = 2 \cdot 10^5`$ đỉnh mà trọng số cạnh được định nghĩa ẩn (ví dụ $`w(u, v) = a_u \oplus a_v`$, khoảng cách Manhattan, hoặc chi phí đoạn). Kruskal ($`O(n^2 \log n)`$) và Prim ($`O(n^2)`$) đều TLE/MLE.
- **Cách tiếp cận phi cổ điển:** Dùng **Thuật toán Borůvka** (mở rộng song song nhiều thành phần liên thông):
  1. Bắt đầu với $`n`$ thành phần liên thông.
  2. Trong mỗi vòng, với từng thành phần $`C`$, truy vấn một cấu trúc dữ liệu (như **0-1 Trie**, Segment Tree, hoặc KD-Tree) để tìm cạnh nhỏ nhất nối $`C`$ với **một đỉnh bất kỳ nằm ngoài** $`C`$ (phá hòa nhất quán theo chỉ số đỉnh để bảo đảm không tạo chu trình).
  3. Gộp các thành phần dọc theo toàn bộ các cạnh đã chọn bằng DSU.
- **Chứng minh chặn số vòng:** Mỗi thành phần hoạt động đều gộp với ít nhất một thành phần khác trong mỗi vòng, nên số thành phần giảm đi ít nhất một nửa sau từng vòng: tối đa $`\lceil \log_2 n \rceil`$ vòng.
- **Ứng dụng cho Xor-MST (CF 888G):** Còn dị biệt hơn — Borůvka trên 0-1 Trie quy giản trực tiếp thành đệ quy từ trên xuống trên Trie: tại mỗi nút bit có cả cây con `0` là $`L`$ và cây con `1` là $`R`$, mọi cạnh nằm trong $`L`$ hoặc trong $`R`$ đều có bit cao nhất nhỏ hơn mọi cạnh bắc ngang $`(L, R)`$, nên MST phải chứa **đúng một** cạnh bắc ngang giữa $`L`$ và $`R`$ (tìm bằng cách truy vấn cây con nhỏ hơn vào Trie của cây con lớn hơn, tổng thời gian $`O(n \log n \log A)`$!).

#### C. Tối ưu hóa Dựng Đồ thị bằng Cây Phân đoạn (Segment-Tree-Optimized Graph Construction / 线段树优化建图) — `https://oi-wiki.org/ds/seg/`

- **Bài toán kinh điển:** Đường đi ngắn nhất (Dijkstra / 0-1 BFS) hoặc Thành phần Liên thông Mạnh (Tarjan) khi cạnh nối một đỉnh $`u`$ tới một đoạn $`[l, r]`$, hoặc từ đoạn $`[l, r]`$ tới $`u`$, hoặc từ đoạn tới đoạn. Trải cạnh trực tiếp sinh ra $`O(n^2)`$ cạnh.
- **Cách tiếp cận phi cổ điển:** Dựng hai Segment Tree dùng chung $`n`$ đỉnh gốc làm các nút lá:
  - **Cây ra (hướng xuống):** cha $`\to`$ con với trọng số $`0`$ (cho phép nối $`u \to [l, r]`$ bằng $`O(\log n)`$ cạnh).
  - **Cây vào (hướng lên):** con $`\to`$ cha với trọng số $`0`$ (cho phép nối $`[l, r] \to u`$ bằng $`O(\log n)`$ cạnh).
  - Với cạnh đoạn-tới-đoạn $`[l_1, r_1] \to [l_2, r_2]`$ trọng số $`w`$, tạo một đỉnh ảo trung gian $`v_{\text{aux}}`$, nối $`[l_1, r_1] \to v_{\text{aux}}`$ (trọng số $`w`$) và $`v_{\text{aux}} \to [l_2, r_2]`$ (trọng số $`0`$), giữ số cạnh ở mức $`O(\log n)`$ thay vì $`O(\log^2 n)`$.
- **Độ phức tạp:** Đưa đồ thị về $`O(n + m)`$ đỉnh và $`O(n + m \log n)`$ cạnh; Dijkstra chạy trong $`O((n + m \log n) \log n)`$.

#### D. Ghép cặp Cực đại trên Đồ thị Tổng quát bằng Ma trận Tutte (Tutte 矩阵与随机化代数匹配) — `https://oi-wiki.org/graph/graph-matching/general-match/`

- **Bài toán kinh điển:** Ghép cặp cực đại trên đồ thị tổng quát không hai phía (lời giải chuẩn: thuật toán Hoa của Edmonds / Edmonds' Blossom với co chu trình lẻ).
- **Cách tiếp cận phi cổ điển:** Quy giản đại số qua **Ma trận Tutte** $`T(G)`$, là ma trận phản đối xứng kích thước $`n \times n`$ trên các biến ẩn $`x_{i, j}`$ ($`i < j`$):

```math
T_{i, j} = \begin{cases} x_{i, j} & \text{if } (i, j) \in E \text{ and } i < j \\ -x_{j, i} & \text{if } (i, j) \in E \text{ and } i > j \\ 0 & \text{otherwise} \end{cases}
```

- **Định lý Tutte (1947) & Định lý Hạng Lovász (1979):**
  - $`G`$ có ghép cặp hoàn hảo khi và chỉ khi $`\det(T(G)) \not\equiv 0`$ như một đa thức nhiều biến.
  - Tổng quát hơn, kích thước ghép cặp cực đại $`\nu(G)`$ bằng đúng một nửa hạng của $`T(G)`$: $`\nu(G) = \frac{1}{2} \operatorname{rank}(T(G))`$.
- **Thuật toán ngẫu nhiên (Bổ đề Schwartz–Zippel):** Thay mỗi $`x_{i, j}`$ bằng một giá trị ngẫu nhiên đều trên trường nguyên tố lớn $`\mathbb{F}_p`$ (ví dụ $`p = 998244353`$ hoặc $`10^9 + 7`$). Xác suất sai số làm tụt hạng không vượt quá $`n / p`$. Tính hạng bằng khử Gauss mất $`O(n^3)`$ (chỉ khoảng 15 dòng code thay vì hơn 100 dòng Blossom!). Kết hợp cập nhật ma trận nghịch đảo của Mucha–Sankowski / Harvey, ta còn có thể truy vết ra bộ ghép cặp thực tế trong $`O(n^3)`$ (trình bày chi tiết trong luận văn Đội tuyển Quốc gia Trung Quốc 2017 của Dương Gia Tề / 杨家齐).

---

### 1.3 Quy hoạch Động & Thuật toán Xâu: Song song hóa Bit, Tính Lồi, và Đa thức

#### A. Tìm kiếm Nhị phân WQS / Aliens Trick (WQS 二分 / 带权二分) — `https://oi-wiki.org/dp/opt/wqs/`

- **Bài toán kinh điển:** Tối ưu hóa một hàm mục tiêu với ràng buộc chọn **đúng** $`k`$ phần tử/đoạn/cạnh (ví dụ: chia mảng thành đúng $`k`$ đoạn, hoặc chọn đúng $`k`$ cạnh trắng trong MST). Quy hoạch động trực tiếp tốn $`O(nk)`$ hoặc $`O(n^2 k)`$.
- **Cách tiếp cận phi cổ điển:** Nếu hàm giá trị tối ưu $`g(x)`$ (chi phí tối ưu khi dùng $`x`$ phần tử) là hàm lồi (hoặc lõm), hãy bỏ ràng buộc $`x = k`$ và gắn thêm một khoản phạt/độ dốc Lagrange $`\lambda`$ cho mỗi phần tử được chọn:

```math
h(\lambda) = \min_{x} \bigl(g(x) - \lambda x\bigr)
```

- **Chứng minh hình học (Đường tiếp tuyến tựa):** Cực tiểu hóa $`g(x) - \lambda x`$ tương đương tìm tung độ gốc của đường thẳng hệ số góc $`\lambda`$ tiếp xúc với bao lồi dưới của tập điểm $`(x, g(x))`$. Vì $`g(x)`$ lồi, điểm tiếp xúc $`x^*(\lambda)`$ đơn điệu theo $`\lambda`$. Tìm kiếm nhị phân theo $`\lambda`$ để đạt $`x^*(\lambda) = k`$, rồi khôi phục $`g(k) = h(\lambda) + \lambda k`$.
- **Bẫy cộng tuyến sống còn (Phòng tránh WRONG_ANSWER):** Khi nhiều giá trị $`x`$ cùng chia sẻ độ dốc tối ưu $`\lambda`$ (đoạn phẳng / các điểm thẳng hàng trên bao lồi), hàm DP không ràng buộc có thể nhảy qua $`k`$. Luôn phá hòa nhất quán (ví dụ: ưu tiên $`x`$ **nhỏ nhất** khi bằng chi phí) và tìm kiếm nhị phân theo biên $`\lambda`$ sao cho $`x_{\min}(\lambda) \le k`$, sau đó tính $`g(k) = h(\lambda) + \lambda k`$ bằng chính mục tiêu $`k`$ (KHÔNG dùng $`x_{\min}(\lambda)`$!).

#### B. Slope Trick (Duy trì Hàm Lồi Tuyến tính Từng khúc / 维护分段线性凸函数) — `https://oi-wiki.org/dp/opt/slope-trick/`

- **Bài toán kinh điển:** Quy hoạch động 2D $`dp[i][x] = \min_{y \le x} dp[i-1][y] + |a_i - x|`$ (ví dụ: biến mảng thành không giảm với tổng chi phí sửa $`L_1`$ nhỏ nhất). Quy hoạch động chuẩn sau nén tọa độ tốn $`O(N^2)`$.
- **Cách tiếp cận phi cổ điển:** Nhận xét $`f_i(x) = dp[i][x]`$ là một **hàm lồi tuyến tính từng khúc** mà độ dốc chỉ đổi tại các điểm gãy nguyên. Biểu diễn ẩn $`f_i(x)`$ bằng giá trị cực tiểu `min_val` và một max-heap `L` lưu các điểm gãy nơi độ dốc tăng thêm 1 (cùng min-heap `R` nếu cần duy trì phần độ dốc dương).
- **Chuyển trạng thái trong $`O(\log N)`$:**
  - Lấy cực tiểu tiền tố $`\min_{y \le x} f(y)`$ chỉ đơn giản là bỏ đi heap độ dốc dương `R` (kẹp độ dốc $`\le 0`$).
  - Cộng thêm $`|x - a_i|`$ đẩy $`a_i`$ hai lần vào `L` (nếu $`a_i \le \max(L)`$), đẩy điểm gãy lớn nhất $`t = \max(L)`$ sang `R` (hoặc loại bỏ nếu đang lấy cực tiểu tiền tố), và cộng $`t - a_i`$ vào `min_val`.
- **Độ phức tạp:** Giảm Quy hoạch động $`O(N^2)`$ xuống thời gian $`O(N \log N)`$ và bộ nhớ $`O(N)`$ chỉ trong khoảng 10 dòng C++.

#### C. Tối ưu Bitset & Song song hóa Bit (Cái túi, LCS, Khớp xâu Động) — `https://oi-wiki.org/lang/bitset/`, `https://oi-wiki.org/dp/knapsack/`, `https://oi-wiki.org/string/match/`

- **Subset Sum với $`\sum a_i = S`$ trong $`O(S \sqrt{S} / w)`$:**
  - *Cổ điển:* Quy hoạch động boolean $`O(NS)`$.
  - *Cách tiếp cận phi cổ điển:* Gom các trọng số bằng nhau ($`c`$ bản sao của trọng số $`v`$) và áp dụng **tách nhị phân (binary splitting)** ($`1, 2, 4, \dots, c - (2^k - 1)`$). Vì $`\sum a_i = S`$, số lượng trọng số phân biệt không quá $`O(\sqrt{S})`$, và sau khi tách nhị phân tổng số vật phẩm chặt hơn cả $`O(\sqrt{S} \log S)`$: phân tích chặt ($`\sum \lfloor \log_2 c_v \rfloor`$ với điều kiện $`\sum v \cdot c_v = S`$) chặn tổng số vật phẩm bởi đúng $`O(\sqrt{S})`$. Áp dụng `dp |= (dp << w)` trên `std::bitset<S + 1>` chạy trong $`O(S \sqrt{S} / w)`$.
- **LCS Song song hóa Bit (Hyyrö 2004 / Crochemore et al. 2001) trong $`O(NM / w)`$:**
  - *Cổ điển:* Bảng Quy hoạch động $`O(NM)`$.
  - *Cách tiếp cận phi cổ điển:* Lưu vector sai phân ngang $`L_i[j] = \text{LCS}(A[1..i], B[1..j]) - \text{LCS}(A[1..i], B[1..j-1]) \in \{0, 1\}`$ dưới dạng bitset $`S`$ độ dài $`M`$. Tiền xử lý mặt nạ xuất hiện $`P[c]`$ của mỗi ký tự $`c`$ trong $`B`$. Với mỗi ký tự $`A[i]`$, đặt $`U = S \mid P[A[i]]`$. Phép trừ vector bit (lan truyền bit mượn mô phỏng chính xác việc kéo giá trị cực đại DP qua các bit `0` liên tiếp!) cho:

```math
S_{\text{new}} = U \mathbin{\&} \neg\bigl(U - ((S \ll 1) \mid 1)\bigr)
```

  - *(Tương đương, dạng 4 phép toán của Hyyrö dùng mặt nạ bù $`V = \neg S`$ và $`X = V \mathbin{\&} P[A[i]]`$: $`V_{\text{new}} = (V + X) \mid (V - X)`$, chỉ tốn đúng 4 phép toán bit/số học trên mỗi word!)* Độ dài LCS cuối cùng là `popcount(S)`.
- **Khớp xâu Động bằng Bitset Shift-And ($`O(NM/w)`$, CF 914F):**
  - *Cổ điển:* KMP/SAM xử lý xâu tĩnh, nhưng bó tay khi từng ký tự trong văn bản `s` bị cập nhật động.
  - *Cách tiếp cận phi cổ điển:* Duy trì 26 bitset `pos[c]` trong đó bit `i` bằng `1` khi và chỉ khi `s[i] == c`. Cập nhật một ký tự chỉ đảo đúng 2 bit trong $`O(1)`$. Để đếm số lần xuất hiện của mẫu `p` trong xâu con `s[l..r]`, khởi tạo `ans.set()` và với `j = 0..|p|-1` thực hiện `ans &= (pos[p[j]] >> j)`. Đếm số bit `1` trong `[l, r - |p| + 1]` mất $`O(N \cdot |p| / w)`$!
- **Khớp xâu có Ký tự Đại diện (Wildcard) bằng FFT ($`O(N \log N)`$) — `https://oi-wiki.org/math/poly/fft/`:**
  - *Cổ điển:* KMP không xử lý được ký tự đại diện (`*` / `?`) vì quan hệ bằng nhau không còn tính bắc cầu!
  - *Cách tiếp cận phi cổ điển:* Ánh xạ ký tự sang số nguyên $`1 \dots 26`$ và ký tự đại diện sang $`0`$. Đảo ngược mẫu $`P`$ thành $`P'`$ và định nghĩa đa thức sai khác:

```math
C(k) = \sum_{j=0}^{m-1} (S_{k+j} - P_j)^2 S_{k+j} P_j = \sum (S^3 P - 2 S^2 P^2 + S P^3)
```

  - Do mọi số hạng đều không âm, $`C(k) = 0`$ khi và chỉ khi $`P`$ khớp với $`S`$ bắt đầu tại $`k`$ (với `0` khớp mọi ký tự). Tính bằng 3 phép tích chập FFT/NTT trong $`O((n + m) \log(n + m))`$.

---

## 2. Luận văn Đội tuyển Quốc gia Trung Quốc (国家集训队论文 / Tuyển tập NOI & IOI Trung Quốc)

1. **许昊然 (2013), 《浅谈数据结构题的几个非经典解法》** (*Bàn về một số lời giải phi cổ điển cho bài toán cấu trúc dữ liệu*, Tuyển tập Luận văn Đội tuyển Quốc gia Trung Quốc IOI 2013):
   - Hệ thống hóa **Tìm kiếm Nhị phân Song song (整体二分)**, **Phân nhóm Nhị phân (二进制分组 / Binary Grouping)** để biến cấu trúc dữ liệu tĩnh thành cấu trúc động online (hệ số khấu hao $`O(\log N)`$), và **Chia để trị theo Thời gian** làm giải pháp gọn nhẹ thay thế các cây 2D/bền bỉ nặng nề.
   - Thiết lập 5 điều kiện hình thức cho Tìm kiếm Nhị phân Song song và chứng minh cận $`O((N + Q) \log V \log N)`$ khi thao tác hoàn tác được khoanh vùng đúng trong bài toán con hiện hành.

2. **王钦石 (2012), 《浅析一类二分方法》** (*Phân tích sơ lược một lớp phương pháp tìm kiếm nhị phân*, Bài tập Đợt 2 Đội tuyển Quốc gia Trung Quốc IOI 2012):
   - Giới thiệu **Tìm kiếm Nhị phân WQS (带权二分 / Aliens Trick)** tới cộng đồng OI Trung Quốc từ trước kỳ thi IOI 2016 Aliens.
   - Cung cấp chứng minh hình học chặt chẽ qua đường tiếp tuyến tựa trên bao lồi của $`(k, f(k))`$ và phân tích cách phá hòa chính xác cho các điểm cộng tuyến.

3. **陈丹琦 (2008), 《从《Cash》谈一类分治算法的应用》** (*Từ bài "Cash" bàn về ứng dụng của một lớp thuật toán chia để trị*, IOI 2008 / Đội tuyển Quốc gia):
   - Khai sinh **Chia để trị CDQ (CDQ 分治)**, minh họa cách giải Quy hoạch động bao lồi động và truy vấn thứ tự bộ phận 3D offline mà không cần cây nhị phân tự cân bằng hay cây phân đoạn lồng nhau.

4. **陈胤伯 (2015), 《浅谈图的匹配算法及其应用》** (*Bàn về các thuật toán ghép cặp trên đồ thị và ứng dụng*, Tuyển tập Luận văn Đội tuyển Quốc gia Trung Quốc IOI 2015) & **杨家齐 (2017), 《基于线性代数的一般图匹配》** (*Ghép cặp đồ thị tổng quát dựa trên đại số tuyến tính*, Luận văn Dự tuyển Đội tuyển Quốc gia Trung Quốc IOI 2017):
   - Trình bày chi tiết cách tiếp cận đại số bằng **Ma trận Tutte** cho ghép cặp cực đại trên đồ thị tổng quát, kết hợp định lý hạng Lovász, đánh giá ngẫu nhiên Schwartz–Zippel trên $`\mathbb{F}_p`$, và khử nghịch đảo ma trận động (cập nhật Sherman–Morrison / theo khối) để dựng bộ ghép cặp cực đại thực tế trong $`O(n^3)`$ mà không cần cài thuật toán Hoa của Edmonds.

5. **袁方舟 (2019), 《浅谈杨氏矩阵在信息学竞赛中的应用》** (*Bàn về ứng dụng của Bảng Young trong lập trình thi đấu*, Luận văn Dự tuyển Đội tuyển Quốc gia Trung Quốc IOI 2019):
   - Kết nối bài toán kinh điển **LIS / $`k`$-LIS** với **Bảng Young (杨表 / Young Tableaux)** qua tương ứng **Robinson–Schensted–Knuth (RSK)** và **Định lý Greene** (tổng độ dài $`k`$ hàng đầu của Bảng Young bằng kích thước lớn nhất của hợp $`k`$ dãy con tăng). Chỉ ra rằng chỉ cần duy trì $`\sqrt{n}`$ hàng đầu của $`P`$ và $`\sqrt{n}`$ hàng đầu của $`P^T`$ là tính được toàn bộ hình dạng Bảng Young trong $`O(n \sqrt{n} \log n)`$.

6. **黄佳旭 (2024), 《浅谈一类基于线段树分治的信息维护算法》** (*Bàn về một lớp thuật toán duy trì thông tin dựa trên chia để trị cây phân đoạn*, Tuyển tập Luận văn Đội tuyển Quốc gia Trung Quốc IOI 2024):
   - Tổng quát hóa **Chia để trị trên Cây Phân đoạn (线段树分治)** vượt ra ngoài xóa offline đơn thuần sang các cấu trúc xóa kiểu hàng đợi online và duy trì monoid/hoàn tác không khả nghịch nói chung, bao gồm **Queue-like Undo** khấu hao (biến một cấu trúc chỉ hỗ trợ hoàn tác kiểu ngăn xếp thành cấu trúc xóa FIFO kiểu hàng đợi với phụ phí khấu hao $`O(\log N)`$ mỗi thao tác).

---

## 3. Danh sách Bài tập đã Kiểm chứng: Codeforces, Luogu & QOJ

> **Kiểm tra loại trừ theo hồ sơ:** Mọi mã bài Codeforces dưới đây đã được đối chiếu với `solved_problem_ids` trong `data/cf_profile.json` (**0 trùng lặp**).

| Nền tảng & Mã bài | Tên bài & Liên kết trực tiếp | Rating / Độ khó | Cổ điển vs. Cách tiếp cận Phi cổ điển | Ràng buộc / Ghi chú chính |
| --- | --- | --- | --- | --- |
| **Luogu P1989** | [【模板】无向图三元环计数](https://www.luogu.com.cn/problem/P1989) | 普及+/提高 (~1600 CF eq.) | Duyệt ngây thơ $`O(n^3)`$ vs. **DAG Định hướng theo Bậc** $`O(m\sqrt{m})`$ | $`n \le 10^5, m \le 2 \cdot 10^5`$ |
| **CF 1695C** | [Zero Path](https://codeforces.com/problemset/problem/1695/C) | 1700 | Bitset subset-sum DP vs. **Nhận xét Tính chẵn lẻ + Liên tục Min/Max** $`O(nm)`$ | $`n, m \le 1000`$, giá trị ô $`\pm 1`$ |
| **CF 1548B** | [Integers Have Friends](https://codeforces.com/problemset/problem/1548/B) | 1800 | Sparse Table / SegTree $`O(n \log n)`$ vs. **Hàng đợi Hai Ngăn xếp (SWAG)** $`O(n)`$ | $`n \le 2 \cdot 10^5`$, GCD mảng hiệu $`> 1`$ |
| **CF 1830B** | [The BOSS Can Count Pairs](https://codeforces.com/problemset/problem/1830/B) | 2000 | Đếm cặp $`O(n^2)`$ vs. **Chặn ngưỡng Căn bậc hai** trên $`\min(a_i, a_j) \le \sqrt{2n}`$ | $`n \le 2 \cdot 10^5`$, $`a_i a_j = b_i + b_j`$ |
| **Luogu P5787** | [【模板】线段树分治 / 二分图](https://www.luogu.com.cn/problem/P5787) | 提高+/省选- (~2100 CF eq.) | Đồ thị động online vs. **Segment Tree trên Thời gian + Rollback DSU** | $`n \le 10^5, m \le 2 \cdot 10^5, k \le 10^5`$ |
| **CF 888G** | [Xor-MST](https://codeforces.com/problemset/problem/888/G) | 2300 | Kruskal $`O(n^2 \log n)`$ vs. **Borůvka + Đệ quy 0-1 Trie** $`O(n \log n \log A)`$ | $`n \le 2 \cdot 10^5, a_i < 2^{30}`$ |
| **CF 755F** | [PolandBall and Gifts](https://codeforces.com/problemset/problem/755/F) | 2300 | Subset sum $`O(nk)`$ vs. **Bitset Subset Sum Tách Nhị phân** $`O(n\sqrt{n}/w)`$ | $`n \le 10^6`$, tổng độ dài chu trình $`= n`$ |
| **CF 713C** | [Sonya and Problem Without a Legend](https://codeforces.com/problemset/problem/713/C) | 2400 | Quy hoạch động $`O(n^2)`$ vs. **Slope Trick (Một Max-Heap)** $`O(n \log n)`$ | $`n \le 3000`$ (chạy tốt tới $`n \le 5 \cdot 10^5`$) |
| **CF 914F** | [Substrings in a String](https://codeforces.com/problemset/problem/914/F) | 2400 | Dynamic Suffix Automaton / Sqrt vs. **Bitset Shift-And** $`O(nq/w)`$ | $`\lvert s \rvert \le 10^5, q \le 10^5, \sum \lvert y \rvert \le 10^5`$ |
| **CF 813F** | [Bipartite Checking](https://codeforces.com/problemset/problem/813/F) | 2500 | Kiểm tra hai phía động online vs. **Segment Tree trên Thời gian + Rollback DSU** | $`n, q \le 10^5`$, bật/tắt cạnh |
| **CF 786B** | [Legacy](https://codeforces.com/problemset/problem/786/B) | 2600 | Dijkstra đồ thị dày $`O(n^2)`$ vs. **Dựng Đồ thị Tối ưu bằng Segment Tree** | $`n, q \le 10^5`$, cạnh điểm-đoạn & đoạn-điểm |
| **Luogu P3527** | [[POI2011] MET-Meteors](https://www.luogu.com.cn/problem/P3527) | 省选/NOI- (~2500 CF eq.) | Tìm kiếm nhị phân từng quốc gia $`O(nk \log k)`$ vs. **Parallel Binary Search + BIT** | $`n, m, k \le 3 \cdot 10^5`$ |
| **Luogu P4389** | [付公主的背包](https://www.luogu.com.cn/problem/P4389) | 省选/NOI- (~2600 CF eq.) | Cái túi vô hạn $`O(nm)`$ vs. **Hàm sinh $`\ln`$ + $`\exp`$ (NTT)** $`O(m \log m)`$ | $`n, m \le 10^5`$, $`\ln(1/(1-x^v)) = \sum_{k \ge 1} \frac{x^{kv}}{k}`$ |
| **QOJ #10706** | [Red-Blue MST](https://qoj.ac/problem/10706) | Universal Cup / ICPC (~2600+ CF eq.) | MST có ràng buộc vs. **WQS Binary Search / Phân hoạch Matroid** | 3rd Universal Cup (Kraków) / Osijek Camp |
| **QOJ #7739** | [Knapsack](https://qoj.ac/problem/7739) | ICPC Nanjing 2023 (~2500+ CF eq.) | Cái túi chuẩn vs. **Tham lam Cấu trúc + Tách Cái túi** | 2023 ICPC Asia Nanjing Regional Contest |

---

## 4. Đối chiếu Quốc tế (CP-Algorithms & Tài liệu Học thuật Gốc)

- **CP-Algorithms — Deleting from a Data Structure in $`O(T(n) \log n)`$:** `https://cp-algorithms.com/data_structures/deleting_from_ds.html`
  - Xác nhận khung Segment Tree trên Thời gian + Rollback DSU (khớp OI Wiki `ds/seg-offline/` và Hoàng Gia Húc 2024).
- **CP-Algorithms — Minimum Stack / Minimum Queue:** `https://cp-algorithms.com/data_structures/stack_queue_minimum.html`
  - Xác nhận cấu trúc Hàng đợi Hai Ngăn xếp (SWAG) khấu hao $`O(1)`$ cho phép toán kết hợp bất kỳ không cần phần tử nghịch đảo (khớp OI Wiki `ds/queue/`).
- **CP-Algorithms — Fast Fourier Transform & String Matching:** `https://cp-algorithms.com/algebra/fft.html`
  - Đối chiếu đa thức khớp xâu ký tự đại diện bằng FFT $`\sum (S_{k+j} - P_j)^2 S_{k+j} P_j = 0`$ trong $`O((n+m)\log(n+m))`$.
- **Heikki Hyyrö (2004), *Bit-Parallel LCS-length Computation Revisited* (AWOCA 2004):**
  - Nguồn học thuật gốc cho công thức truy hồi LCS song song hóa bit 4 phép toán ($`O(NM/w)`$), cải tiến từ Allison–Dix (1986, 6 phép toán) và Crochemore et al. (2001, 5 phép toán).
- **David Pisinger (1999), *Linear Time Algorithms for Knapsack Problems with Bounded Weights* (Journal of Algorithms):**
  - Nguồn học thuật gốc cho **Quy hoạch động Cân bằng (Balanced Dynamic Programming)**, giải Subset Sum với trọng số $`w_i \le C`$ trong thời gian $`O(n \cdot C)`$ (độc lập với mục tiêu $`T`$) bằng cách duy trì cửa sổ trạng thái quanh vật phẩm ngắt có bề rộng $`2C`$. Liên hệ chặt với mẹo **Subset Sum Trộn Ngẫu nhiên (Randomized Shuffling Subset Sum)**: hoán vị ngẫu nhiên $`n`$ vật phẩm giúp tổng tiền tố của tập con tối ưu nằm trong khoảng $`O(\sqrt{n} \cdot C)`$ quanh nội suy tuyến tính $`(i/n) T`$ với xác suất cao (bất đẳng thức Hoeffding/Chernoff), thu hẹp bề rộng trạng thái từ $`T`$ xuống $`O(\sqrt{n} C)`$ (và $`O(n \sqrt{n} C / w)`$ khi kết hợp `bitset`).
