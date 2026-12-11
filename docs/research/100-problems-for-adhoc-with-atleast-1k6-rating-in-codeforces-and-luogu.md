# Ghi Chú Nghiên Cứu Nguồn Gốc: 100 Bài Toán Ad-Hoc (Rating >= 1600) trên Codeforces & Luogu

- **Chủ đề mục tiêu:** 100 bài toán Ad-Hoc, Kiến thiết (Constructive), Tham lam (Greedy), Bất biến (Invariant), Lý thuyết trò chơi (Game Theory) & Tương tác (Interactive) có độ khó `>= 1600` (Codeforces `>= 1600`; Luogu từ mức `普及+/提高` trở lên)
- **Tương thích hồ sơ:** `Raiden_Shougun` (Rating hiện tại `1764`, Dải luyện tập khuyến nghị `1800–2000`, Ngôn ngữ ưu tiên `C++23`, loại trừ tuyệt đối toàn bộ 61 mã bài Codeforces trong `data/cf_profile.json`)
- **Phân bổ bài toán:** 100 bài toán độc nhất đã được xác minh (**60 Codeforces** + **40 Luogu**), tổ chức thành 8 dạng bài ad-hoc kinh điển và 4 bậc độ khó (`1600–1799`, `1800–2099`, `2100–2499`, `2500+`).

---

## 1. Nguồn Ưu Tiên 1: Định Nghĩa Chuẩn, Chứng Minh & Độ Phức Tạp từ OI Wiki

### 1.1 Thuật Toán Kiến Thiết (构造)

- **Liên kết gốc:** [OI Wiki — 构造 (Constructive)](https://oi-wiki.org/basic/constructive/)
- **Định nghĩa chuẩn:** Một bài toán kiến thiết yêu cầu chỉ ra tường minh một nghiệm hợp lệ (dãy số, hoán vị, đồ thị, lưới, hoặc chuỗi thao tác) thỏa mãn các ràng buộc cấu trúc, thay vì chỉ đếm số lượng hay tính một giá trị vô hướng tối ưu.
- **Các trụ cột phương pháp luận cốt lõi (OI Wiki):**
  1. **Khảo sát trường hợp nhỏ & Phân tích tính chẵn lẻ:** Kiểm tra các giá trị `n` nhỏ ($`n \in \{1, 2, 3, 4\}`$) để cô lập các điều kiện cần (tính chẵn lẻ, tổng theo modulo, cận bậc đỉnh) và dự đoán quy luật tổng quát.
  2. **Đối xứng & Gấp đôi (对称与折半):** Xây dựng các khối đối xứng hoặc các cặp triệt tiêu lẫn nhau để các bất biến toàn cục phức tạp tự động biến mất.
  3. **Chia để trị & Quy nạp giảm kích thước (分治与归纳):** Quy giản bài toán kích thước $n$ về kích thước $`n-1`$, $`n-2`$, hoặc $`\lfloor n/2 \rfloor`$ (ví dụ: chia đôi tập màu trong `P7115` hoặc bóc tách `n -> n-4` trong `P5918`).
  4. **Nhiễu động / Điều chỉnh cục bộ (极端情况调整):** Xuất phát từ một trạng thái khả thi thô (hoặc gần khả thi) và áp dụng các phép điều chỉnh cục bộ bảo toàn bất biến cho đến khi mọi ràng buộc đều thỏa mãn.

### 1.2 Thuật Toán Tham Lam & Tham Lam Hoàn Tác (贪心与反悔贪心)

- **Liên kết gốc:** [OI Wiki — 贪心 (Greedy)](https://oi-wiki.org/basic/greedy/)
- **Các kỹ thuật chứng minh chuẩn:**
  1. **Lập luận đổi chỗ hai phần tử kề nhau (邻项交换 / 微元法):** So sánh việc hoán đổi hai phần tử kề nhau $i$ và $j$ trong một lịch trình tối ưu. Đối với `P1080` (国王游戏), đặt $i$ trước $j$ không bao giờ tệ hơn đặt $j$ trước $i$ khi và chỉ khi:

```math
\max\left(\frac{P}{b_i}, \frac{P \cdot a_i}{b_j}\right) \le \max\left(\frac{P}{b_j}, \frac{P \cdot a_j}{b_i}\right) \iff a_i b_i \le a_j b_j
```

     Cạm bẫy chí mạng được ghi nhận trong OI Wiki và `P2123` (皇后游戏): hàm so sánh rút ra từ phép đổi chỗ cục bộ bắt buộc phải thỏa mãn **thứ tự yếu nghiêm ngặt (strict weak ordering)** (phản xạ ngược, phản đối xứng, bắc cầu, và tính bắc cầu của quan hệ không so sánh được) trước khi truyền vào `std::sort`.
  2. **Quy nạp toán học (数学归纳法):** Chứng minh rằng tiền tố gồm $k$ quyết định tham lam luôn có thể mở rộng thành một nghiệm tối ưu toàn cục.
  3. **Tham lam hoàn tác (反悔贪心 / Regret Greedy):** Duy trì các lựa chọn tạm thời trong một hàng đợi ưu tiên (min-heap hoặc max-heap) và cho phép một lựa chọn tốt hơn ở sau *hoàn tác* một lựa chọn kém hơn trước đó (ví dụ: `CF 1526C2`, `P2949`, `P3545`, `P4053`). Trên mảng thẳng hoặc vòng tròn có ràng buộc không chọn hai phần tử kề nhau (`P1484`, `P1792`, `P3620`), việc chọn $`a_i`$ sẽ gộp hai phần tử kề $`l_i, r_i`$ thành một nút hoàn tác duy nhất có giá trị:

```math
v_{\text{regret}} = a_{l_i} + a_{r_i} - a_i
```

     được cài đặt bằng danh sách liên kết đôi kết hợp heap trong thời gian $`O(n \log n)`$.

### 1.3 Mô Phỏng, Nguyên Lý Dirichlet, Lý Thuyết Trò Chơi & Bài Toán Tương Tác

- **Mô phỏng (Simulation):** [OI Wiki — 模拟 (Simulate)](https://oi-wiki.org/basic/simulate/) — nhấn mạnh phân rã theo mô-đun, chuẩn hóa tọa độ/hướng, và tua nhanh bảo toàn bất biến khi mô phỏng ngây thơ vượt quá $`O(n^2)`$ (`CF 1707B`, `P7078`).
- **Nguyên lý Dirichlet (抽屉原理 / Pigeonhole Principle):** [OI Wiki — 抽屉原理 (Pigeonhole Principle)](https://oi-wiki.org/math/combinatorics/pigeonhole-principle/) — đặt $`n+1`$ đối tượng vào $n$ ngăn kéo buộc phải có ít nhất một ngăn chứa $`\ge 2`$ đối tượng. Trong các bài ad-hoc, nguyên lý này đảm bảo sự tồn tại của các số dư modulo bằng nhau (`CF 1994D`), giá trị trùng lặp (`CF 1451E2`), hoặc các lớp màu có kích thước bị chặn (`CF 1450C2`, `CF 1534D`).
- **Lý thuyết trò chơi tổ hợp (博弈论):** [OI Wiki — 博弈论简介 (Game Theory)](https://oi-wiki.org/math/game-theory/) — trò chơi công bằng (impartial games), định lý Sprague-Grundy ($`\mathrm{SG}(G_1 + G_2) = \mathrm{SG}(G_1) \oplus \mathrm{SG}(G_2)`$), trò chơi Wythoff (`P2252`), Staircase Nim (`P2575`, `P5363`), và Anti-Nim (`P4279`).
- **Bài toán tương tác (交互题):** [OI Wiki — 交互题 (Interactive)](https://oi-wiki.org/intro/interactive/) — tính toán ngân sách truy vấn, đẩy bộ đệm đầu ra (`std::endl` / `std::flush`), và phòng thủ trước trình chấm thích nghi (`CF 1503B`, `CF 1370F2`, `CF 1815B`).

---

## 2. Nguồn Ưu Tiên 2: Tuyển Tập Luận Văn Đội Tuyển Quốc Gia Trung Quốc (国家集训队论文)

1. **蒋凌宇 (2021), 《信息学竞赛中构造题的常用解题方法》, *2021年信息学奥林匹克中国国家集训队论文集*.**
   - **Đóng góp cốt lõi:** Hệ thống hóa việc giải bài toán kiến thiết xoay quanh ba công cụ có tính tái sử dụng cao:
     - **Nguyên lý Dirichlet (抽屉原理):** Phân hoạch các phần tử thành $k$ lớp đồng dư/lớp màu rồi chọn lớp nhỏ nhất hoặc lớn nhất để thỏa mãn các cận trên/cận dưới chặt (`CF 1450C2`, `CF 1534D`, `CF 1994D`, `P8866`).
     - **Cây DFS (深度优先搜索树):** Trong mọi đồ thị vô hướng, mọi cạnh ngoài cây đều là cạnh ngược (không tồn tại cạnh chéo). Điều này lập tức mang lại một chu trình ngắn hoặc một tập độc lập hai phía lớn (`CF 1364D`), hay một thứ tự co cạnh trên cây khung (`CF 1515F`).
     - **Đệ quy & Quy nạp (递归与归纳):** Giảm $n$ bằng cách bóc dần đỉnh/khối trong khi vẫn bảo toàn bất biến về bậc hoặc tính chẵn lẻ (`P7115`, `P5918`, `CF 1368E`).

2. **邓明扬 (2021), 《一类调整算法在信息学竞赛中的应用》, *2021年信息学奥林匹克中国国家集训队论文集*.**
   - **Đóng góp cốt lõi:** Hình thức hóa **Phương pháp điều chỉnh (调整法)** cho các bài toán tối ưu và kiến thiết: bắt đầu từ một cấu trúc tùy ý (có thể chưa khả thi hoặc chưa tối ưu), định nghĩa một **đơn biến / hàm thế năng** chặt $`\Phi(S)`$, và chứng minh mọi phép điều chỉnh cục bộ đều cải thiện chặt $`\Phi(S)`$ mà vẫn nằm trong không gian trạng thái cho tới khi đạt tối ưu toàn cục hoặc kiến thiết hợp lệ. Đây là nền tảng trực tiếp của lập luận đổi chỗ, tham lam hoàn tác, và các chứng minh kiến thiết bằng hoán đổi cục bộ.

3. **方奇 (2002), 《浅谈必要条件的应用》, *2002年信息学奥林匹克中国国家集训队论文集*.**
   - **Đóng góp cốt lõi:** Chứng minh rằng trong các bài toán ad-hoc và kiến thiết, việc tìm ra các **điều kiện cần** chặt (tính chẵn lẻ, cận tổng, bậc cực trị, chướng ngại cục bộ) thường thu hẹp không gian nghiệm mạnh đến mức điều kiện cần đó trở thành **điều kiện đủ** luôn (ví dụ: `CF 1349B`, `CF 1290B`, `CF 1515F`, `CF 1730D`).

4. **江鹏 (2000), 《探索构造法解题模式》, *2000年信息学奥林匹克中国国家集训队论文集*.**
   - **Đóng góp cốt lõi:** Hệ thống phân loại kinh điển ban đầu về các mẫu thiết kế kiến thiết trong OI: công thức đại số trực tiếp, mở rộng quy nạp, và quy giản về các cấu trúc đồ thị/tổ hợp đã biết.

5. **杨旻旻 (2002), 《构造法——解题的最短路径》, *2002年信息学奥林匹克中国国家集训队论文集*.**
   - **Đóng góp cốt lõi:** Khai thác tính đối xứng, tính chẵn lẻ và các lối tắt dựa trên bất biến giúp bỏ qua tìm kiếm nặng nề hoặc quy hoạch động.

6. **贾志豪 (2009), 《组合游戏略述——浅谈SG游戏的若干拓展及变形》, *2009年信息学奥林匹克中国国家集训队论文集*.**
   - **Đóng góp cốt lõi:** Chứng minh chặt chẽ cho Anti-SG (Định lý SJ, giải trực tiếp `P4279`), Multi-SG / Trò chơi phân tách (`P3185`), và các phép quy giản Staircase Nim (`P2575`, `P5363`).

7. **周源 (2005), 《压去冗余缩得精华——浅谈信息学竞赛中的“压缩法”》, *IOI 2005 中国国家集训队论文集*.**
   - **Đóng góp cốt lõi:** Trình bày cách nén các trạng thái tương đương, các đoạn toàn số 0, hoặc các thành phần liên thông để loại bỏ dư thừa và làm lộ ra các bất biến tuyến tính/gần tuyến tính (`CF 1707B`, `P6185`, `P7323`).

---

## 3. Nguồn Ưu Tiên 3: Bộ Dữ Liệu 100 Bài Toán Đã Xác Minh (60 Codeforces + 40 Luogu)

### Bảng Quy Đổi Độ Khó (Codeforces sang Luogu)

| Bậc | Rating Codeforces | Mức Độ Khó Luogu | Màu | Số Lượng Bài Trong Bộ |
| --- | --- | --- | --- | --- |
| Bậc 1 (Khởi đầu >= 1600) | `1600–1799` | `普及+/提高` | Xanh lá (绿) | 25 (12 CF + 13 Luogu) |
| Bậc 2 (Dải mục tiêu cốt lõi) | `1800–2099` | `提高+/省选−` | Xanh dương (蓝) | 45 (29 CF + 16 Luogu) |
| Bậc 3 (Nâng cao) | `2100–2499` | `省选/NOI−` | Tím (紫) | 25 (16 CF + 9 Luogu) |
| Bậc 4 (Thử thách Olympic) | `2500+` | `NOI/NOI+/CTSC` / Tím khó | Đen (黑) | 5 (3 CF + 2 Luogu) |

Toàn bộ 60 mã bài Codeforces đã được đối chiếu với `data/cf_profile.json` (`solved_problem_ids`): **0 bài trùng lặp**. Mọi bài Codeforces đều có rating chính thức `>= 1600`; mọi bài Luogu đều có mức độ khó chính thức từ `普及+/提高` trở lên.

---

### Dạng 1: Bất Biến, Tính Chẵn Lẻ & Đơn Biến (不变量、奇偶性与单调量) — 14 Bài

| # | Nền tảng & Mã bài | Tên bài | Rating / Mức Luogu | Tag chuẩn | Bất biến cốt lõi / Quan sát khởi đầu |
| --- | --- | --- | --- | --- | --- |
| 1 | [CF 1398C](https://codeforces.com/problemset/problem/1398/C) | Good Subarrays | `1600` | math, dp, data structures | Viết lại $`P_r - P_l = r - l`$ thành $`P_r - r = P_l - l`$ rồi đếm các tiền tố đã dịch chuyển bằng nhau. |
| 2 | [CF 1555D](https://codeforces.com/problemset/problem/1555/D) | Say No to Palindromes | `1600` | brute force, constructive, dp, strings | Không có xâu đối xứng độ dài 2 hoặc 3 suy ra chu kỳ 3; so sánh với cả 6 hoán vị của `abc`. |
| 3 | [CF 1707B](https://codeforces.com/problemset/problem/1707/B) | Difference Array | `1900` | brute force, implementation, sortings | Nén các số 0 ở đầu thành một biến đếm; tổng phần tử giảm nhanh nên số phần tử khác 0 luôn rất nhỏ. |
| 4 | [CF 1909D](https://codeforces.com/problemset/problem/1909/D) | Split Plus K | `1900` | greedy, math, number theory | Dịch mọi $`a_i \mapsto a_i - k`$; phép tách bảo toàn dấu và chia về các bội của $`\gcd(a_i - k)`$. |
| 5 | [CF 1349B](https://codeforces.com/problemset/problem/1349/B) | Orac and Medians | `2000` | constructive, greedy, math | Điều kiện cần và đủ: $k$ có mặt trong $a$, và tồn tại hai phần tử $`\ge k`$ cách nhau $`\le 2`$. |
| 6 | [CF 1730D](https://codeforces.com/problemset/problem/1730/D) | Prefixes and Suffixes | `2200` | constructive, strings | Đảo tiền tố/hậu tố bảo toàn đa tập các cặp không thứ tự $`\{\{s_i, t_{n+1-i}\}\}`$; kiểm tra tính chẵn của số lần xuất hiện. |
| 7 | [CF 1270E](https://codeforces.com/problemset/problem/1270/E) | Divide Points | `2300` | constructive, geometry, math | Phân hoạch theo $`(x+y) \bmod 2`$; nếu mọi điểm cùng tính chẵn lẻ, thực hiện phép dịch affine rồi chia đôi. |
| 8 | [CF 1450C2](https://codeforces.com/problemset/problem/1450/C2) | Errich-Tac-Toe (Hard Version) | `2300` | constructive, math | Tô màu ô theo $`(i+j) \bmod 3`$; theo nguyên lý Dirichlet, tồn tại một cặp lớp màu chỉ cần đổi $`\le \lfloor k/3 \rfloor`$ quân. |
| 9 | [CF 1630D](https://codeforces.com/problemset/problem/1630/D) | Flipping Range | `2400` | dp, greedy, number theory | Chỉ có $`g = \gcd(b_1, \dots, b_m)`$ có ý nghĩa; tính chẵn lẻ số phần tử âm trong từng lớp $`i \bmod g`$ bị ràng buộc cùng nhau. |
| 10 | [Luogu P9869](https://www.luogu.com.cn/problem/P9869) | [NOIP2023] 三值逻辑 | `普及+/提高` (~1700) | 并查集, 图论, 思维 | Theo dõi giá trị biểu thức cuối cùng của từng biến theo biến ban đầu; chu trình phủ định lẻ ép giá trị thành `U`. |
| 11 | [Luogu P6185](https://www.luogu.com.cn/problem/P6185) | [NOI Online #1 提高组] 序列 | `提高+/省选−` (~1900) | 并查集, 二分图, 思维 | Co các cạnh loại 2 (bảo toàn tổng); các cạnh loại 1 tạo thành các thành phần hai phía bảo toàn tổng đan dấu. |
| 12 | [Luogu P9753](https://www.luogu.com.cn/problem/P9753) | [CSP-S 2023] 消消乐 | `提高+/省选−` (~1900) | 栈, 哈希, 思维 | Hai tiền tố có cùng trạng thái ngăn xếp rút gọn giới hạn một xâu con triệt tiêu được; đếm bằng con trỏ nhảy. |
| 13 | [Luogu P6186](https://www.luogu.com.cn/problem/P6186) | [NOI Online #1 提高组] 冒泡排序 | `提高+/省选−` (~2000) | 树状数组, 逆序对, 思维 | Gọi $`c_i`$ là số phần tử lớn hơn $`p_i`$ đứng bên trái nó; mỗi lượt nổi bọt biến đổi $`c_i \mapsto \max(0, c_i - 1)`$. |
| 14 | [Luogu P8819](https://www.luogu.com.cn/problem/P8819) | [CSP-S 2022] 星战 | `提高+/省选−` (~2000) | 哈希, 随机化, 图论 | Điều kiện thỏa mãn khi và chỉ khi mọi đỉnh có bậc ra bằng 1; gán trọng số ngẫu nhiên cho đỉnh và duy trì tổng trọng số vào. |

---

### Dạng 2: Thuật Toán Kiến Thiết — Nguyên Lý Dirichlet, Đệ Quy & Quy Nạp (构造：抽屉原理、递归与归纳) — 14 Bài

| # | Nền tảng & Mã bài | Tên bài | Rating / Mức Luogu | Tag chuẩn | Kỹ thuật kiến thiết cốt lõi / Quan sát khởi đầu |
| --- | --- | --- | --- | --- | --- |
| 15 | [CF 1835A](https://codeforces.com/problemset/problem/1835/A) | k-th equality | `1700` | brute force, implementation, math | Duyệt $a$ tăng dần; các giá trị $b$ hợp lệ tạo thành một đoạn đóng có độ dài tính được trong $`O(1)`$. |
| 16 | [CF 1290B](https://codeforces.com/problemset/problem/1290/B) | Irreducible Anagrams | `1800` | constructive, strings | Đáp án là `Yes` khi và chỉ khi độ dài là 1, hai ký tự đầu cuối khác nhau, hoặc xâu con có $`\ge 3`$ ký tự phân biệt. |
| 17 | [CF 1381B](https://codeforces.com/problemset/problem/1381/B) | Unmerge | `1800` | constructive, dp | Cắt hoán vị tại mỗi cực đại tiền tố mới; các khối không thể tách rời, quy về bài toán tổng tập con bằng $n$. |
| 18 | [CF 1428D](https://codeforces.com/problemset/problem/1428/D) | Bouncing Boomerangs | `1900` | constructive, greedy, implementation | Quét từ phải sang trái: ghép `2` với một `1` chưa ghép, và ghép `3` với bất kỳ `3`, `2`, hoặc `1` chưa ghép. |
| 19 | [CF 1453D](https://codeforces.com/problemset/problem/1453/D) | Checkpoints | `1900` | constructive, greedy, probabilities | Một khối `100...0` độ dài $d$ đóng góp kỳ vọng $`2^{d+1}-2`$; phân tích số chẵn $k$ một cách tham lam. |
| 20 | [CF 1656D](https://codeforces.com/problemset/problem/1656/D) | K-good | `1900` | constructive, math, number theory | Phân tích $`2n = 2^{t+1} \cdot m`$ với $m$ lẻ; thử $`k = \min(2^{t+1}, m)`$ (vô nghiệm khi và chỉ khi $n$ là lũy thừa của 2). |
| 21 | [CF 1994D](https://codeforces.com/problemset/problem/1994/D) | Funny Game | `1900` | constructive, dsu, graphs, number theory | Làm ngược từ $`x = n-1`$ về `1`; theo Dirichlet, hai trong $`x+1`$ thành phần liên thông có cùng $`a_u \bmod x`$. |
| 22 | [CF 1537E2](https://codeforces.com/problemset/problem/1537/E2) | Erase and Extend (Hard Version) | `2200` | greedy, strings, z-function | Duy trì độ dài tiền tố tốt nhất $p$; ngay khi $`s[i] > s[i \bmod p]`$, dừng cắt ngay lập tức. |
| 23 | [CF 1368E](https://codeforces.com/problemset/problem/1368/E) | Ski Accidents | `2500` | constructive, graphs, greedy | Phân hoạch DAG thành 3 trạng thái (0, 1, xóa-2); bậc ra $`\le 2`$ đảm bảo số đỉnh bị xóa không vượt quá $`4n/7`$. |
| 24 | [Luogu P4753](https://www.luogu.com.cn/problem/P4753) | River Jumping | `普及+/提高` (~1700) | 构造, 贪心 | Lấy xen kẽ các viên đá giữa lượt đi và lượt về sao cho mọi khoảng cách liên tiếp đều $`\ge s`$. |
| 25 | [Luogu P3599](https://www.luogu.com.cn/problem/P3599) | Koishi Loves Construction | `提高+/省选−` (~2100) | 构造, 数论 | Nhiệm vụ 1 ($n$ chẵn): đan dấu $`+i, -i \pmod n`$. Nhiệm vụ 2 ($n$ nguyên tố hoặc 4): dùng $`i \cdot (i-1)^{-1} \bmod n`$. |
| 26 | [Luogu P5918](https://www.luogu.com.cn/problem/P5918) | [FJOI2015] 金币换位问题 | `省选/NOI−` (~2200) | 构造, 递归 | Giải $`n \le 7`$ bằng tay/BFS; với $`n \ge 8`$, dùng 4 bước bóc 4 cặp rồi đệ quy về $`n-4`$. |
| 27 | [Luogu P7115](https://www.luogu.com.cn/problem/P7115) | [NOIP2020] 移球游戏 | `省选/NOI−` (~2400) | 构造, 分治 | Phân hoạch nhị phân các màu thành `<= mid` và `> mid`; tách từng cột bằng cột đệm rỗng trong $`O(nm \log n)`$. |
| 28 | [Luogu P8866](https://www.luogu.com.cn/problem/P8866) | [NOIP2022] 喵了个喵 | `省选/NOI−` (~2500) | 构造, 栈, 模拟 | Giữ 1 ngăn xếp rỗng cho $`k = 2n-2`$; với $`k = 2n-1`$, nhìn trước phần tử đáy tiếp theo để đặt lá bài lẻ. |

---

### Dạng 3: Tham Lam, Đổi Chỗ Phần Tử Kề & Phương Pháp Hoàn Tác/Điều Chỉnh (贪心、邻项交换与反悔调整法) — 14 Bài

| # | Nền tảng & Mã bài | Tên bài | Rating / Mức Luogu | Tag chuẩn | Ý tưởng tham lam / Đổi chỗ / Hoàn tác cốt lõi |
| --- | --- | --- | --- | --- | --- |
| 29 | [CF 1526C2](https://codeforces.com/problemset/problem/1526/C2) | Potions (Hard Version) | `1600` | data structures, greedy | Uống mọi bình thuốc; nếu máu tụt xuống dưới 0, hoàn tác bình âm nhất bằng cách lấy ra từ min-heap. |
| 30 | [CF 1380D](https://codeforces.com/problemset/problem/1380/D) | Berserk And Fireball | `1800` | constructive, greedy, math | Xử lý độc lập các khoảng giữa các phần tử giữ lại; kiểm tra cực đại khoảng có vượt quá cả hai biên hay không. |
| 31 | [CF 1475D](https://codeforces.com/problemset/problem/1475/D) | Cleaning the Phone | `1800` | binary search, greedy, sortings, two pointers | Sắp xếp nhóm chi phí 1 và chi phí 2 giảm dần; duyệt tiền tố nhóm 1 và thu hẹp tiền tố nhóm 2 bằng hai con trỏ. |
| 32 | [CF 1361B](https://codeforces.com/problemset/problem/1361/B) | Johnny and Grandmaster | `2000` | greedy, math, sortings | Sắp xếp số mũ $`k_i`$ giảm dần; tham lam triệt tiêu hiệu $`d`$, chặn trên $`d`$ ngay khi nó vượt quá $n$. |
| 33 | [CF 1479B2](https://codeforces.com/problemset/problem/1479/B2) | Painting the Array II | `2100` | constructive, dp, greedy | Khi $`a_i`$ không khớp đuôi nào, ghi đè lên đuôi có lần xuất hiện tiếp theo trong $a$ xa nhất (quy tắc Belady). |
| 34 | [Luogu P1080](https://www.luogu.com.cn/problem/P1080) | [NOIP2012 提高组] 国王游戏 | `普及+/提高` (~1600) | 贪心, 排序, 高精度 | Đổi chỗ hai phần tử kề chứng minh sắp xếp tăng dần theo $`a_i \cdot b_i`$ tối thiểu hóa phần thưởng lớn nhất. |
| 35 | [Luogu P1248](https://www.luogu.com.cn/problem/P1248) | 加工生产调度 | `普及+/提高` (~1600) | 贪心, 排序 | Quy tắc Johnson: sắp xếp theo $`\min(a_i, b_i)`$, đặt nhóm $`a_i \le b_i`$ ở đầu và $`a_i > b_i`$ ở cuối. |
| 36 | [Luogu P2949](https://www.luogu.com.cn/problem/P2949) | [USACO09OPEN] Work Scheduling G | `普及+/提高` (~1700) | 反悔贪心, 堆 | Sắp xếp công việc theo hạn chót $`D_i`$; đẩy lợi nhuận vào min-heap và thay phần tử nhỏ nhất khi số lượng vượt $`D_i`$. |
| 37 | [Luogu P3045](https://www.luogu.com.cn/problem/P3045) | [USACO12FEB] Cow Coupons G | `提高+/省选−` (~1900) | 反悔贪心, 堆 | So sánh việc mua con bò giá gốc rẻ nhất tiếp theo với việc thu hồi phiếu giảm giá bằng cách bù $`P_j - C_j`$ cho con trước. |
| 38 | [Luogu P3545](https://www.luogu.com.cn/problem/P3545) | [POI 2012] HUR-Warehouse Store | `提高+/省选−` (~1900) | 反悔贪心, 堆 | Phục vụ khách nếu đủ hàng; ngược lại, đổi với đơn đã phục vụ lớn nhất trong max-heap nếu đơn hiện tại nhỏ hơn. |
| 39 | [Luogu P1484](https://www.luogu.com.cn/problem/P1484) | 种树 | `提高+/省选−` (~2000) | 反悔贪心, 链表, 堆 | Chọn nút lớn nhất $i$, xóa hai láng giềng $`l_i, r_i`$, và chèn nút hoàn tác có giá trị $`a_{l_i} + a_{r_i} - a_i`$. |
| 40 | [Luogu P2123](https://www.luogu.com.cn/problem/P2123) | 皇后游戏 | `提高+/省选−` (~2000) | 贪心, 邻项交换 | Phân hoạch theo $`\mathrm{sgn}(a_i - b_i)`$ thành 3 nhóm (`< 0`, `= 0`, `> 0`) để khôi phục thứ tự yếu nghiêm ngặt. |
| 41 | [Luogu P1792](https://www.luogu.com.cn/problem/P1792) | [国家集训队] 种树 | `提高+/省选−` (~2100) | 反悔贪心, 链表, 堆 | Tham lam hoàn tác trên danh sách liên kết đôi vòng tròn; vô nghiệm khi và chỉ khi $`2m > n`$. |
| 42 | [Luogu P3620](https://www.luogu.com.cn/problem/P3620) | [APIO/CTSC2007] 数据备份 | `省选/NOI−` (~2200) | 反悔贪心, 链表, 堆 | Lấy các khoảng cách kề $`d_i = x_{i+1} - x_i`$ rồi chọn $K$ khoảng cách không kề nhau có tổng nhỏ nhất bằng gộp hoàn tác. |

---

### Dạng 4: Tư Duy Đồ Thị & Cây / Cây DFS & Kiến Thiết Euler (图论/树上思维与 DFS 树构造) — 12 Bài

| # | Nền tảng & Mã bài | Tên bài | Rating / Mức Luogu | Tag chuẩn | Quan sát đồ thị / cây cốt lõi |
| --- | --- | --- | --- | --- | --- |
| 43 | [CF 1702E](https://codeforces.com/problemset/problem/1702/E) | Split Into Two Sets | `1600` | dfs and similar, dsu, graphs | Dựng đồ thị trên các cặp domino; hợp lệ khi và chỉ khi mọi đỉnh có bậc 2 và mọi chu trình có độ dài chẵn. |
| 44 | [CF 1283F](https://codeforces.com/problemset/problem/1283/F) | DIY Garland | `1700` | constructive, greedy, trees | Đảo ngược mảng đầu vào; gắn đỉnh chưa dùng có trọng số lá nhỏ nhất vào từng đỉnh cha tương ứng. |
| 45 | [CF 1338B](https://codeforces.com/problemset/problem/1338/B) | Edge Weight Assignment | `1800` | constructive, dfs and similar, greedy, trees | Số trọng số phân biệt nhỏ nhất là 1 nếu mọi lá cùng độ sâu chẵn lẻ, ngược lại là 3; lớn nhất là $`n - 1 - \text{số lá dư}`$. |
| 46 | [CF 1363E](https://codeforces.com/problemset/problem/1363/E) | Tree Shuffling | `1900` | dfs and similar, greedy, trees | Lan truyền $`a_v \leftarrow \min(a_v, a_{\text{parent}})`$ từ trên xuống; triệt tiêu các cặp lệch `0->1` và `1->0` từ dưới lên. |
| 47 | [CF 1817B](https://codeforces.com/problemset/problem/1817/B) | Fish Graph | `1900` | brute force, constructive, dfs, graphs | Cố định đỉnh tâm $u$ có $`\deg(u) \ge 4`$; tìm một chu trình qua $u$ rồi cắt bỏ dây cung để chừa lại 2 láng giềng bên ngoài. |
| 48 | [CF 1842D](https://codeforces.com/problemset/problem/1842/D) | Tenzing and His Animal Friends | `1900` | constructive, graphs, greedy | Tính đường đi ngắn nhất $`d(n, u)`$ từ người bạn bị loại trừ $n$; kích hoạt các tập theo từng lớp tăng dần của $`d`$. |
| 49 | [CF 1364D](https://codeforces.com/problemset/problem/1364/D) | Ehab's Last Corollary | `2100` | constructive, dfs, graphs, trees | Dựng cây DFS: chọn chu trình cạnh ngược ngắn nhất nếu độ dài $`\le k`$, ngược lại tô 2 màu rừng/cây cảm sinh. |
| 50 | [CF 1515F](https://codeforces.com/problemset/problem/1515/F) | Phoenix and Earthquake | `2600` | constructive, dfs, dsu, graphs, greedy | Khả thi khi và chỉ khi $`\sum a_i \ge (n-1)x`$; trên cây khung bất kỳ, gộp trước các cạnh có $`a_u + a_v \ge x`$, hoãn các cạnh khác về cuối. |
| 51 | [Luogu P5022](https://www.luogu.com.cn/problem/P5022) | [NOIP2018 提高组] 旅行 | `提高+/省选−` (~1900) | 贪心, DFS, 基环树 | Sắp xếp danh sách kề; với đồ thị một chu trình ($`m = n`$), thử xóa lần lượt từng cạnh chu trình và so sánh thứ tự DFS. |
| 52 | [Luogu P9755](https://www.luogu.com.cn/problem/P9755) | [CSP-S 2023] 种树 | `提高+/省选−` (~2000) | 二分, 贪心, 树 | Chặt nhị phân tổng số ngày $T$; tính hạn trồng muộn nhất $`l_u`$, siết $`l_{\text{fa}} = \min(l_{\text{fa}}, l_u - 1)`$, rồi sắp xếp. |
| 53 | [Luogu P5049](https://www.luogu.com.cn/problem/P5049) | [NOIP2018 提高组] 旅行 加强版 | `省选/NOI−` (~2200) | 贪心, 基环树 | Loại bỏ bước xóa cạnh $`O(n^2)`$: khi duyệt chu trình, quay lui đúng một lần khi và chỉ khi đỉnh chu trình kế lớn hơn nhánh dự phòng. |
| 54 | [Luogu P6628](https://www.luogu.com.cn/problem/P6628) | [省选联考 2020 B 卷] 丁香之路 | `省选/NOI−` (~2300) | 欧拉回路, 最小生成树, 贪心 | Ghép cặp liên tiếp các đỉnh bậc lẻ dọc theo trục số để cân bằng bậc chẵn, sau đó nối các thành phần bằng MST cạnh kề. |

---

### Dạng 5: Phép Toán Bit, XOR & Kiến Thiết Đại Số (位运算、异或与代数构造) — 12 Bài

| # | Nền tảng & Mã bài | Tên bài | Rating / Mức Luogu | Tag chuẩn | Quan sát bit / đại số cốt lõi |
| --- | --- | --- | --- | --- | --- |
| 55 | [CF 1325D](https://codeforces.com/problemset/problem/1325/D) | Ehab the Xorcist | `1700` | bitmasks, constructive, greedy, number theory | Đặt $`x = (v - u)/2`$; luôn giải được bằng $`\le 3`$ số (`u, x, x`), hoặc 2 số khi và chỉ khi $`(u \mathbin{\&} x) = 0`$. |
| 56 | [CF 1368D](https://codeforces.com/problemset/problem/1368/D) | AND, OR and square sum | `1700` | bitmasks, greedy, math | Thao tác chỉ di chuyển các bit 1 mà không đổi tổng số bit 1 ở từng vị trí; tính lồi của $`x^2`$ ưu tiên dồn tối đa bit 1. |
| 57 | [CF 1995C](https://codeforces.com/problemset/problem/1995/C) | Squaring | `1800` | greedy, implementation, math | Theo dõi trực tiếp số lần bình phương $`c_i`$ bằng cách so sánh $`a_{i-1}`$ và $`a_i`$ qua bình phương lặp mà không cần số lớn. |
| 58 | [CF 1715D](https://codeforces.com/problemset/problem/1715/D) | 2+ doors | `1900` | bitmasks, graphs, greedy | Giải độc lập từng bit: ép các bit 0 bắt buộc từ ràng buộc `OR = 0`, sau đó tham lam đặt 0 từ trái sang phải. |
| 59 | [CF 1416C](https://codeforces.com/problemset/problem/1416/C) | XOR Inverse | `2000` | bitmasks, data structures, divide and conquer | Chọn bit thứ $k$ của $x$ chỉ ảnh hưởng đến các cặp nghịch thế có bit khác nhau cao nhất là $k$; tối ưu độc lập từng bit. |
| 60 | [CF 1392E](https://codeforces.com/problemset/problem/1392/E) | Omkar and Duck | `2100` | bitmasks, constructive, interactive | Đặt $`A[i][j] = (i \bmod 2) \cdot 2^{i+j}`$; bit thứ $`i+j+1`$ của tổng đường đi xác định duy nhất bước tiếp theo đi phải hay xuống. |
| 61 | [CF 1466F](https://codeforces.com/problemset/problem/1466/F) | Euclid's Nightmare | `2100` | bitmasks, dsu, graphs, greedy | Mỗi vector có $`\le 2`$ bit 1 trong $`\mathbb{F}_2^m`$; mô hình hóa thành cạnh nối (dùng đỉnh giả 0) và lấy rừng khung bằng DSU. |
| 62 | [CF 1615D](https://codeforces.com/problemset/problem/1615/D) | X(or)-mas Tree | `2200` | bitmasks, dfs, dsu, graphs, trees | Chỉ tính chẵn lẻ của popcount quan trọng: $`\mathrm{pop}(x \oplus y) \equiv \mathrm{pop}(x) \oplus \mathrm{pop}(y) \pmod 2`$; giải bằng tô 2 màu. |
| 63 | [CF 1874B](https://codeforces.com/problemset/problem/1874/B) | Jellyfish and Math | `2400` | bitmasks, bfs, brute force, meet-in-the-middle | Mỗi vị trí bit chỉ có 8 bộ ba đầu vào $`(a_k, b_k, m_k)`$; ánh xạ từng bộ ba sang cặp đích rồi BFS bảng 4 trạng thái. |
| 64 | [Luogu P6824](https://www.luogu.com.cn/problem/P6824) | 「EZEC-4」可乐 | `提高+/省选−` (~1900) | 位运算, Trie, 差分 | Với mỗi $`a_i`$, tập nghiệm của $`x \oplus a_i \le k`$ tách thành $`O(\log V)`$ đoạn thẳng hàng; quét bằng mảng hiệu. |
| 65 | [Luogu P5590](https://www.luogu.com.cn/problem/P5590) | 赛车游戏 | `提高+/省选−` (~2000) | 差分约束, 图论 | Thu gọn về các đỉnh vừa đến được từ 1 vừa đi tới được $n$; áp đặt $`1 \le d_v - d_u \le 9`$ bằng hệ ràng buộc hiệu SPFA. |
| 66 | [Luogu P7323](https://www.luogu.com.cn/problem/P7323) | [WC2021] 括号路径 | `省选/NOI−` (~2400) | 并查集, 启发式合并, 图论 | Hai đỉnh có cùng cạnh vào cùng màu từ cùng một đỉnh thì đi qua lại lẫn nhau được; gộp bằng DSU + hàng đợi. |

---

### Dạng 6: Tương Tác, Giới Hạn Truy Vấn & Trình Chấm Thích Nghi (交互与查询限制思维题) — 8 Bài

| # | Nền tảng & Mã bài | Tên bài | Rating / Mức Luogu | Tag chuẩn | Chiến lược ngân sách truy vấn / thích nghi cốt lõi |
| --- | --- | --- | --- | --- | --- |
| 67 | [CF 1503B](https://codeforces.com/problemset/problem/1503/B) | 3-Coloring | `1700` | constructive, games, interactive | Bàn cờ hai phía: đặt màu 1 vào ô đen, màu 2 vào ô trắng; khi một phía đầy, dùng màu 3 tự do cho phía còn lại. |
| 68 | [CF 1556D](https://codeforces.com/problemset/problem/1556/D) | Take a Guess | `1800` | bitmasks, constructive, interactive, math | Dùng $`a + b = (a \mathbin{\lor} b) + (a \mathbin{\&} b)`$ trên các cặp `(1,2), (2,3), (1,3)` để giải $`a_1, a_2, a_3`$, sau đó hỏi `(1, i)`. |
| 69 | [CF 1486C2](https://codeforces.com/problemset/problem/1486/C2) | Guessing the Greatest (Hard Version) | `1900` | binary search, interactive | Hỏi `[1, n]` tìm lớn nhì $p$; hỏi `[1, p]` một lần để xác định phía chứa cực đại, rồi chặt nhị phân ra ngoài từ $p$. |
| 70 | [CF 1534D](https://codeforces.com/problemset/problem/1534/D) | Lost Tree | `1900` | constructive, interactive, trees | Hỏi đỉnh 1 để phân đôi cây theo tính chẵn lẻ khoảng cách; hỏi mọi đỉnh trong lớp màu nhỏ hơn ($`\le \lfloor n/2 \rfloor`$). |
| 71 | [CF 1815B](https://codeforces.com/problemset/problem/1815/B) | Sum Graph | `2100` | constructive, graphs, interactive, trees | Thêm cạnh với $`x = n+1`$ và $`x = n`$ tạo thành một đường đi Hamilton duy nhất; tìm một đầu mút rồi hỏi mọi khoảng cách từ nó. |
| 72 | [CF 1520F2](https://codeforces.com/problemset/problem/1520/F2) | Guess the K-th Zero (Hard Version) | `2200` | binary search, data structures, interactive | Lưu đệm số lượng số 0 tiền tố theo khối kích thước 16 (hoặc cây phân đoạn lười) và cập nhật đệm sau mỗi lần đổi `0 -> 1`. |
| 73 | [CF 1451E2](https://codeforces.com/problemset/problem/1451/E2) | Bitwise Queries (Hard Version) | `2400` | bitmasks, constructive, interactive | Hỏi $`n-1`$ phép XOR với $`a_1`$; theo Dirichlet hoặc có hai vị trí bằng nhau (1 phép `AND`), hoặc có hai vị trí XOR ra $`n-1`$ (2 phép `AND`). |
| 74 | [CF 1370F2](https://codeforces.com/problemset/problem/1370/F2) | The Hidden Pair (Hard Version) | `2500` | binary search, dfs, interactive, trees | Hỏi mọi đỉnh để tìm một điểm $r$ trên đường đi và khoảng cách $d$; chặt nhị phân đỉnh sâu hơn trong $`[\lceil d/2 \rceil, d]`$, rồi hỏi tầng sâu $d$ từ nó. |

---

### Dạng 7: Lý Thuyết Trò Chơi, Đối Xứng & Chiến Lược Bắt Chước (博弈、对称与模仿策略) — 12 Bài

| # | Nền tảng & Mã bài | Tên bài | Rating / Mức Luogu | Tag chuẩn | Bất biến lý thuyết trò chơi / đối xứng cốt lõi |
| --- | --- | --- | --- | --- | --- |
| 75 | [CF 1451D](https://codeforces.com/problemset/problem/1451/D) | Circle Game | `1700` | games, geometry, math | Tìm điểm đường chéo xa nhất $`(tk, tk)`$ trong hình tròn; người đi trước thắng khi và chỉ khi $`((t+1)k)^2 + (tk)^2 \le d^2`$ (đối xứng). |
| 76 | [CF 1396B](https://codeforces.com/problemset/problem/1396/B) | Stoned Game | `1800` | brute force, games, greedy | Người đi trước thắng nếu $`\max a_i > \sum a_j - \max a_i`$ (thống trị một đống), ngược lại thắng thua phụ thuộc tính chẵn lẻ của $`\sum a_i`$. |
| 77 | [CF 1383B](https://codeforces.com/problemset/problem/1383/B) | GameGame | `1900` | bitmasks, dp, games, greedy | Xét bit cao nhất có số lượng lẻ $`c_1`$; nếu $`c_1 \equiv 1 \pmod 4`$ người đầu thắng, ngược lại người đầu thắng khi và chỉ khi số lượng bit 0 là $`c_0`$ lẻ. |
| 78 | [CF 1404B](https://codeforces.com/problemset/problem/1404/B) | Tree Tag | `1900` | dfs, games, trees | Alice thắng ngay nếu $`\mathrm{dist}(a,b) \le d_a`$, $`2 d_a \ge \text{đường kính}`$, hoặc $`d_b \le 2 d_a`$; ngược lại Bob chạy thoát mãi mãi. |
| 79 | [CF 1527B2](https://codeforces.com/problemset/problem/1527/B2) | Palindrome Game (hard version) | `1900` | constructive, games | Khi xâu chưa đối xứng, Alice có thể ép Bob tốn tiền bằng cách đảo xâu cho tới khi đối xứng, quy về bài toán xâu đối xứng. |
| 80 | [Luogu P1288](https://www.luogu.com.cn/problem/P1288) | 取数游戏 II | `普及+/提高` (~1600) | 博弈论, 思维 | Trên chu trình, xóa sạch một cạnh về 0 ép đối thủ đi tiếp; người đầu thắng khi và chỉ khi có một hướng chạm cạnh 0 sau số bước lẻ. |
| 81 | [Luogu P2252](https://www.luogu.com.cn/problem/P2252) | [SHOI2002] 取石子游戏 (威佐夫博弈) | `普及+/提高` (~1700) | 博弈论, 数学 | Các trạng thái thua của Wythoff thỏa mãn $`a_k = \lfloor k \cdot \phi \rfloor, b_k = a_k + k`$ với $`\phi = (1 + \sqrt{5})/2`$. |
| 82 | [Luogu P4279](https://www.luogu.com.cn/problem/P4279) | [SHOI2008] 小约翰的游戏 | `普及+/提高` (~1700) | Anti-Nim, 博弈论 | Định lý Anti-Nim (贾志豪 2009): người đầu thắng khi và chỉ khi $`(\bigoplus a_i \neq 0 \land \max a_i > 1) \lor (\bigoplus a_i = 0 \land \max a_i \le 1)`$. |
| 83 | [Luogu P2575](https://www.luogu.com.cn/problem/P2575) | 高手过招 | `提高+/省选−` (~1900) | 阶梯博弈, 博弈论 | Các khối quân liên tiếp ngăn bởi ô trống hành xử như Staircase Nim; lấy XOR kích thước các khối ở vị trí lẻ tính từ phải sang. |
| 84 | [Luogu P3185](https://www.luogu.com.cn/problem/P3185) | [HNOI2007] 分裂游戏 | `提高+/省选−` (~2000) | SG函数, 博弈论 | Mỗi đồng xu đơn lẻ là một trò chơi con độc lập với $`\mathrm{SG}(i) = \mathrm{mex}\{\mathrm{SG}(j) \oplus \mathrm{SG}(k) \mid i < j \le k\}`$. |
| 85 | [Luogu P5363](https://www.luogu.com.cn/problem/P5363) | [SDOI2019] 移动金币 | `省选/NOI−` (~2300) | 阶梯博弈, DP, 组合 | Song ánh khoảng trống giữa các đồng xu sang các đống Staircase Nim; đếm trạng thái thua (XOR chẵn ở các bậc lẻ) từng bit bằng DP. |
| 86 | [Luogu P7078](https://www.luogu.com.cn/problem/P7078) | [CSP-S 2020] 贪吃蛇 | `NOI/NOI+/CTSC` (~2600) | 博弈论, 双端队列, 贪心 | Giai đoạn 1: rắn mạnh nhất ăn cho đến khi trở thành yếu nhất; Giai đoạn 2: tính chẵn lẻ chuỗi đệ quy ép chết quyết định điểm dừng. |

---

### Dạng 8: Hoán Vị, Sắp Xếp, Đoạn & Tư Duy Lưới/Ma Trận (排列、排序、区间与网格思维题) — 14 Bài

| # | Nền tảng & Mã bài | Tên bài | Rating / Mức Luogu | Tag chuẩn | Quan sát cấu trúc / sắp xếp / lưới cốt lõi |
| --- | --- | --- | --- | --- | --- |
| 87 | [CF 1365D](https://codeforces.com/problemset/problem/1365/D) | Solve The Maze | `1700` | constructive, dfs, graphs, greedy | Chặn tường toàn bộ 4 ô trống kề mọi ô `B`, sau đó BFS từ `(n, m)` để kiểm tra mọi `G` đều đến được và không có `B` nào đến được. |
| 88 | [CF 1430E](https://codeforces.com/problemset/problem/1430/E) | String Reversal | `1700` | data structures, greedy, strings | Ghép các ký tự giống nhau theo đúng thứ tự tương đối (không để hai ký tự giống nhau cắt nhau); đáp án là số nghịch thế của mảng chỉ số đích. |
| 89 | [CF 1375D](https://codeforces.com/problemset/problem/1375/D) | Replace by MEX | `1900` | brute force, constructive, sortings | Nếu $`\mathrm{MEX} < n`$, đặt nó vào vị trí `MEX`; nếu $`\mathrm{MEX} = n`$, ghi đè vào một vị trí sai chỗ bất kỳ để phá chu trình ($`\le 2n`$ bước). |
| 90 | [CF 1391D](https://codeforces.com/problemset/problem/1391/D) | 505 | `2000` | bitmasks, constructive, dp, greedy | Mọi lưới con $`4 \times 4`$ đều vô nghiệm theo tính chẵn lẻ (4 khối $`2 \times 2`$ lẻ cộng lại thành chẵn); với $`\min(n,m) \le 3`$, DP trạng thái bit theo cột. |
| 91 | [CF 1672F1](https://codeforces.com/problemset/problem/1672/F1) | Array Shuffling | `2000` | constructive, graphs, greedy | Độ buồn lớn nhất là $`n - \max \text{freq}`$; tạo các chu trình rời nhau bằng cách xoay vòng các phần tử gom theo thứ hạng tần suất. |
| 92 | [CF 1408D](https://codeforces.com/problemset/problem/1408/D) | Searchlights | `2200` | binary search, data structures, greedy, sortings | Với mỗi cặp tên trộm–đèn pha, ghi nhận $`\Delta y`$ cần thiết cho mỗi $`\Delta x`$; lấy cực đại hậu tố của $`\Delta y`$ để tối thiểu hóa $`\Delta x + \Delta y`$. |
| 93 | [CF 1630C](https://codeforces.com/problemset/problem/1630/C) | Paint the Middle | `2200` | greedy, sortings, two pointers | Giữ các đoạn xuất hiện đầu/cuối `[L[x], R[x]]`; tham lam nhảy đến đoạn có đầu mút phải lớn nhất (phủ đoạn). |
| 94 | [Luogu P1966](https://www.luogu.com.cn/problem/P1966) | [NOIP2013 提高组] 火柴排队 | `普及+/提高` (~1600) | 排序, 逆序对, 贪心 | Theo bất đẳng thức hoán vị, ghép các phần tử cùng thứ hạng của `a` và `b`; số lần đổi chỗ tối thiểu bằng số nghịch thế. |
| 95 | [Luogu P11232](https://www.luogu.com.cn/problem/P11232) | [CSP-S 2024] 超速检测 | `普及+/提高` (~1600) | 模拟, 贪心, 区间选点 | Quy đổi động học của từng xe vượt tốc thành đoạn chỉ số camera `[L, R]`; tối thiểu hóa số camera giữ lại bằng tham lam đầu mút phải. |
| 96 | [Luogu P4053](https://www.luogu.com.cn/problem/P4053) | [JSOI2007] 建筑抢修 | `普及+/提高` (~1700) | 反悔贪心, 排序, 堆 | Sắp xếp công trình theo hạn sụp đổ $`T_2`$; sửa chữa tham lam và bỏ công trình tốn thời gian nhất từ max-heap khi vượt hạn. |
| 97 | [Luogu P7915](https://www.luogu.com.cn/problem/P7915) | [CSP-S 2021] 回文 | `普及+/提高` (~1700) | 贪心, 双端队列, 思维 | Cố định lựa chọn đầu tiên (`L` hoặc `R`) sẽ tách mảng còn lại thành hai ngăn xếp có đáy phải được lấy ra theo thứ tự ngược. |
| 98 | [Luogu P8818](https://www.luogu.com.cn/problem/P8818) | [CSP-S 2022] 策略游戏 | `普及+/提高` (~1700) | 贪心, 博弈, ST表 | Lựa chọn tối ưu của Alice nằm trong 4 ứng viên: lớn nhất, nhỏ nhất, không âm nhỏ nhất, và âm lớn nhất trong $`A[l_1..r_1]`$. |
| 99 | [Luogu P4653](https://www.luogu.com.cn/problem/P4653) | [CEOI 2017] Sure Bet | `普及+/提高` (~1800) | 贪心, 双指针, 排序 | Sắp xếp cả hai nhóm bóng đèn giảm dần; luôn mở rộng nhóm có tổng hiện tại nhỏ hơn để tối đa hóa $`\min(S_A, S_B) - (i+j)`$. |
| 100 | [Luogu P4155](https://www.luogu.com.cn/problem/P4155) | [SCOI2015] 国旗计划 | `提高+/省选−` (~2000) | 贪心, 倍增, 区间覆盖 | Nhân đôi vòng tròn thành `[1, 2M]`, tính trước đoạn chồng lấn vươn xa nhất `nxt[i]`, rồi nâng nhị phân để phủ độ dài $M$. |

---

## 4. Nguồn Ưu Tiên 4: Đối Chiếu Quốc Tế

- **USACO Guide — Ad Hoc Problems:** [https://usaco.guide/bronze/ad-hoc](https://usaco.guide/bronze/ad-hoc) — nhấn mạnh việc thử nghiệm có hệ thống trên trường hợp nhỏ, nhận diện bất biến, và tái biểu diễn trạng thái bằng hình học/toán học.
- **USACO Guide — Greedy Algorithms with Sorting:** [https://usaco.guide/silver/greedy-sorting](https://usaco.guide/silver/greedy-sorting) — đối chiếu các lập luận đổi chỗ, lập lịch đoạn, và lập lịch theo hạn chót.
- **Codeforces API Reference:** [https://codeforces.com/apiHelp](https://codeforces.com/apiHelp) — lược đồ siêu dữ liệu bài toán chính thức (`contestId`, `index`, `name`, `rating`, `tags`).
- **Luogu Problemset:** [https://www.luogu.com.cn/problem/list](https://www.luogu.com.cn/problem/list) — các bậc độ khó chính thức của Luogu (`普及+/提高`, `提高+/省选−`, `省选/NOI−`, `NOI/NOI+/CTSC`) và hệ thống tag tiếng Trung chuẩn (`构造`, `贪心`, `博弈论`, `思维`).
