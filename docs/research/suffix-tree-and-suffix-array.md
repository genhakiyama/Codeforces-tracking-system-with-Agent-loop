# Ghi chú Nghiên cứu Nguồn Gốc: Cây Hậu Tố và Mảng Hậu Tố (Suffix Tree & Suffix Array)

- **Ngày tổng hợp (UTC):** 2026-12-04
- **Chủ đề mục tiêu:** Cây Hậu Tố và Mảng Hậu Tố (Suffix Tree and Suffix Array / 后缀树与后缀数组)
- **Hiệu chuẩn hồ sơ (`data/cf_profile.md`):** `Raiden_Shougun` (Rating 1764, Expert; Khoảng luyện tập khuyến nghị 1800–2000; Ngôn ngữ ưu tiên `C++23`; chủ đề `strings` đã giải = 3, rating cao nhất đã giải = 1800; các verdict không AC chủ đạo: `WRONG_ANSWER` 52/126, `RUNTIME_ERROR` 4/126, `TIME_LIMIT_EXCEEDED` 4/126)
- **Thứ tự ưu tiên nguồn (`SPEC.md` §2.3):**
  1. OI Wiki (`https://oi-wiki.org/`)
  2. Luận văn Đội tuyển Quốc gia Trung Quốc (国家集训队论文 / NOI & IOI China papers)
  3. Codeforces API & Editorials chính thức (`https://codeforces.com/apiHelp`), Luogu (`https://www.luogu.com.cn/`) và QOJ (`https://qoj.ac/`)
  4. Đối chiếu quốc tế (CP-Algorithms, USACO Guide, các bài báo học thuật nền tảng)

---

## 1. Nguồn chính: OI Wiki (`https://oi-wiki.org/`)

### 1.1 Mảng Hậu Tố (Suffix Array) — `https://oi-wiki.org/string/sa/`

#### A. Định nghĩa chuẩn

Cho xâu $S$ có độ dài $n$ đánh chỉ số từ 1, ký hiệu $`\text{suf}(i) = S[i \dots n]`$ là hậu tố bắt đầu tại vị trí $i$ ($`1 \le i \le n`$).

- **`sa[i]` (Mảng hậu tố — Suffix Array):** Vị trí bắt đầu của hậu tố nhỏ thứ $i$ theo thứ tự từ điển của $S$.
- **`rk[i]` (Mảng thứ hạng — Rank Array):** Thứ hạng từ điển (đánh số từ 1) của hậu tố $`\text{suf}(i)`$.
- **Bất biến song ánh nghịch đảo:**

```math
\text{sa}[\text{rk}[i]] = \text{rk}[\text{sa}[i]] = i \qquad \forall i \in \{1, 2, \dots, n\}
```

#### B. Các thuật toán xây dựng và độ phức tạp

1. **Sắp xếp ngây thơ — $`O(n^2 \log n)`$:** Sắp xếp trực tiếp cả $n$ hậu tố; mỗi phép so sánh tốn tối đa $O(n)$ thời gian (sử dụng `std::sort`).
2. **Nhân đôi tiền tố (Prefix Doubling / 倍增算法) — $`O(n \log^2 n)`$ hoặc $`O(n \log n)`$:**
   - Duy trì thứ hạng của các xâu con độ dài $w$: $`S[i \dots \min(i + w - 1, n)]`$ với $`w = 1, 2, 4, \dots`$ cho tới khi $`w \ge n`$.
   - Thứ hạng của xâu con độ dài $`2w`$ bắt đầu tại $i$ được xác định bởi cặp có thứ tự $`(\text{rk}[i],\ \text{rk}[i + w])`$, quy ước $`\text{rk}[j] = 0`$ với mọi $`j > n`$.
   - Dùng `std::sort` cho độ phức tạp $`O(n \log^2 n)`$; thay bằng sắp xếp cơ số / sắp xếp đếm (radix/counting sort) hai lượt đạt thời gian $`O(n \log n)`$ và không gian $O(n)$.
   - **Năm kỹ thuật tối ưu hằng số được ghi nhận trên OI Wiki (`https://oi-wiki.org/string/sa/`):**
     1. *Loại bỏ counting sort cho khóa thứ hai:* Các hậu tố có $`i > n - w`$ mang khóa thứ hai bằng $0$ nên đứng đầu ngay lập tức; các chỉ số còn lại chính là $`\text{sa}[j] - w`$ với mọi $`\text{sa}[j] > w`$ duyệt theo đúng thứ tự `sa` hiện tại.
     2. *Thu hẹp miền giá trị bucket $m$:* Sau mỗi vòng nhân đôi, cập nhật $`m \leftarrow p`$ (số lớp tương đương phân biệt), thu gọn vòng lặp tính tổng tiền tố của counting sort.
     3. *Lưu đệm `px[i] = rk[id[i]]`:* Nạp trước khóa thứ nhất vào mảng liên tiếp trước lượt counting sort để tăng tính cục bộ bộ nhớ đệm L1/L2 (cache locality) và giảm truy cập bộ nhớ ngẫu nhiên.
     4. *Hàm phụ trợ `cmp` khi nén lớp tương đương:* So sánh gọn $`(\text{oldrk}[a], \text{oldrk}[a+w])`$ với $`(\text{oldrk}[b], \text{oldrk}[b+w])`$ tránh rẽ nhánh thừa.
     5. *Dừng sớm khi $`p = n`$:* Ngay khi toàn bộ $n$ hậu tố có thứ hạng phân biệt, mảng `sa` đã hoàn toàn cố định; thoát vòng lặp ngay lập tức.
3. **SA-IS (Suffix Array – Induced Sorting) — $O(n)$:**
   - Nối thêm ký tự canh (sentinel) duy nhất $`\$`$ tại vị trí $`n + 1`$, nhỏ hơn nghiêm ngặt mọi ký tự trong bảng chữ cái.
   - **Phân loại kiểu hậu tố (duyệt từ phải sang trái trong $O(n)$):**
     - Vị trí $`n + 1`$ (sentinel) là **kiểu S (S-type)** (nhỏ hơn hậu tố kề phải).
     - Vị trí $i$ là **kiểu S** nếu $`S[i] < S[i+1]`$, hoặc $`S[i] = S[i+1]`$ và $`i + 1`$ là kiểu S.
     - Vị trí $i$ là **kiểu L (L-type)** (lớn hơn hậu tố kề phải) nếu $`S[i] > S[i+1]`$, hoặc $`S[i] = S[i+1]`$ và $`i + 1`$ là kiểu L.
     - Bất biến bucket cốt lõi: Trong mọi bucket của ký tự $c$, **tất cả các hậu tố kiểu L luôn đứng trước tất cả các hậu tố kiểu S**.
   - **Vị trí LMS (Leftmost S-type) và xâu con LMS:**
     - Vị trí $i$ ($`i > 1`$) là **LMS** nếu $i$ là kiểu S và $`i - 1`$ là kiểu L.
     - Một **xâu con LMS** là $`S[i \dots j]`$ nằm giữa hai vị trí LMS liên tiếp $i$ và $j$ (hoặc riêng ký tự sentinel). Vì không thể có hai vị trí liên tiếp cùng là LMS, số lượng vị trí LMS tối đa là $`\lfloor n / 2 \rfloor`$.
   - **Sắp xếp cảm ứng ba bước (`induced_sort`):**
     1. Đặt các hậu tố LMS vào **cuối (tail)** bucket ký tự tương ứng (ban đầu theo thứ tự tùy ý để sắp xếp xâu con LMS, sau đó theo thứ tự LMS chính xác từ lời gọi đệ quy).
     2. Quét `sa` **từ trái sang phải**: mỗi khi $`\text{sa}[i] - 1`$ là kiểu L, đặt $`\text{sa}[i] - 1`$ vào **đầu (head)** bucket $`S[\text{sa}[i] - 1]`$ và tăng con trỏ đầu.
     3. Quét `sa` **từ phải sang trái**: mỗi khi $`\text{sa}[i] - 1`$ là kiểu S, đặt $`\text{sa}[i] - 1`$ vào **cuối (tail)** bucket $`S[\text{sa}[i] - 1]`$ và giảm con trỏ cuối.
   - **Bài toán con đệ quy và độ phức tạp:** Gán mã số thứ tự từ điển cho các xâu con LMS đã sắp xếp để tạo xâu rút gọn $`S_1`$ có độ dài $`n_1 \le \lfloor n / 2 \rfloor`$. Nếu các mã chưa đôi một khác nhau, gọi đệ quy tính $`\text{SA}(S_1)`$; sau đó chạy `induced_sort` thêm một lần nữa với thứ tự LMS chính xác. Công thức truy hồi:

```math
T(n) = T(\lfloor n / 2 \rfloor) + O(n) = O(n)
```

4. **Thuật toán DC3 / Skew — $O(n)$:**
   - Phân hoạch tập chỉ số thành $`B_{1,2} = \{i : i \bmod 3 \ne 0\}`$ và $`B_0 = \{i : i \bmod 3 = 0\}`$.
   - Sắp xếp cơ số các bộ ba độ dài 3 tại $`B_{1,2}`$, đệ quy dựng SA kích thước $`2n/3`$, suy ra $`B_0`$ bằng counting sort theo $`(S[i], \text{rk}[i+1])`$, rồi trộn $`B_0`$ với $`B_{1,2}`$ trong $O(n)$ nhờ phép so sánh $O(1)$.
   - Truy hồi $`T(n) = T(2n/3) + O(n) = O(n)`$, nhưng hằng số thời gian và bộ nhớ lớn hơn SA-IS trong thực tế thi đấu OI.

#### C. Mảng `height` (LCP) và Định lý Kasai

- **Định nghĩa:** $`\text{height}[i] = \text{lcp}(\text{suf}(\text{sa}[i]),\ \text{suf}(\text{sa}[i-1]))`$ với $`2 \le i \le n`$, và $`\text{height}[1] = 0`$.
- **Định lý LCP (Tính chất giá trị nhỏ nhất trên đoạn):** Với mọi cặp thứ hạng $`1 \le l < r \le n`$:

```math
\text{lcp}(\text{suf}(\text{sa}[l]),\ \text{suf}(\text{sa}[r])) = \min_{l < k \le r} \text{height}[k]
```

  Kết hợp `height` với Bảng thưa (Sparse Table — ST) trả lời truy vấn LCP giữa hai hậu tố bất kỳ trong $O(1)$ sau $`O(n \log n)`$ tiền xử lý (hoặc $O(n)$ tiền xử lý, $O(1)$ truy vấn nhờ Four Russians / Cây Descartes + $`\pm 1`$ RMQ).

- **Bất đẳng thức nền tảng của Kasai (Xây dựng `height` trong $O(n)$):**

```math
\text{height}[\text{rk}[i]] \ge \text{height}[\text{rk}[i - 1]] - 1 \qquad (2 \le i \le n)
```

  *Phác thảo chứng minh:* Đặt $`h = \text{height}[\text{rk}[i-1]]`$. Nếu $`h \le 1`$, bất đẳng thức hiển nhiên đúng. Ngược lại $`h \ge 2`$; gọi $`j = \text{sa}[\text{rk}[i-1] - 1]`$ là hậu tố đứng ngay trước $`\text{suf}(i-1)`$ trong `sa`. Vì $`\text{lcp}(\text{suf}(j), \text{suf}(i-1)) = h \ge 2`$, bỏ ký tự đầu tiên cho ta $`\text{suf}(j+1) < \text{suf}(i)`$ và $`\text{lcp}(\text{suf}(j+1), \text{suf}(i)) = h - 1`$. Do $`\text{sa}[\text{rk}[i] - 1]`$ nằm giữa $`\text{suf}(j+1)`$ và $`\text{suf}(i)`$ theo thứ tự từ điển, Định lý LCP suy ra $`\text{height}[\text{rk}[i]] \ge \text{lcp}(\text{suf}(j+1), \text{suf}(i)) = h - 1`$. Vì con trỏ $k$ giảm tối đa $1$ mỗi bước lặp (tổng cộng tối đa $n$ lần) và không bao giờ vượt quá $n$, tổng số phép so sánh ký tự tối đa là $2n$, đạt độ phức tạp $O(n)$.

#### D. Các ứng dụng kinh điển của SA trên OI Wiki

- **Đếm số xâu con phân biệt:**

```math
\text{Distinct}(S) = \frac{n(n+1)}{2} - \sum_{i=2}^{n} \text{height}[i]
```

- **Khớp mẫu (Pattern matching):** Tìm kiếm nhị phân trên `sa` trong $`O(\lvert P \rvert \log n)`$ (hoặc $`O(\lvert P \rvert + \log n)`$ khi tăng tốc bằng LCP).
- **Dịch vòng nhỏ nhất theo thứ tự từ điển:** Nối $`S + S`$ (hoặc chạy nhân đôi vòng tròn) rồi tìm chỉ số có thứ hạng nhỏ nhất trong $`1 \le i \le n`$.
- **Xâu con dài nhất xuất hiện ít nhất $k$ lần:** Cửa sổ trượt kích thước $`k - 1`$ trên mảng `height` dùng hàng đợi đơn điệu: $`\max_{i} \min_{j=i}^{i+k-2} \text{height}[j]`$.
- **Tổng hợp kiểu trên cây mà không cần dựng Cây hậu tố:** Xử lý `height` theo thứ tự giảm dần bằng Cấu trúc tập rời nhau (DSU) hoặc xử lý tuyến tính bằng ngăn xếp đơn điệu (duyệt ngầm Cây Descartes của `height`, tức chính là Cây hậu tố).

---

### 1.2 Cây Hậu Tố (Suffix Tree) — `https://oi-wiki.org/string/suffix-tree/`

#### A. Định nghĩa chuẩn và chặn cấu trúc

- **Cây Trie hậu tố (Suffix Trie):** Cây Trie chưa nén chứa toàn bộ $n$ hậu tố của $S$. Các nút khác gốc tương ứng 1-1 với mọi xâu con khác rỗng phân biệt của $S$, nhưng có thể tốn tới $`\Theta(n^2)`$ nút và cạnh (ví dụ $`a^k b^k`$).
- **Cây hậu tố tường minh (Explicit Suffix Tree):** Nén mọi chuỗi không phân nhánh của Suffix Trie, chỉ giữ lại các nút có $`\ge 2`$ con hoặc đánh dấu kết thúc của một hậu tố. Mỗi cạnh mang nhãn là một xâu con được lưu trong không gian $O(1)$ dưới dạng cặp chỉ số $`[l, r]`$ trỏ vào $S$.
  - **Chặn số nút / cạnh:** Khi nối thêm ký tự canh duy nhất $`\#`$ vào cuối $S$, cây có đúng $n + 1$ lá và mọi nút trong đều có bậc ra $`\ge 2`$, nên tổng số nút không vượt quá $`2n + 1`$ (và số cạnh không vượt quá $`2n`$).
- **Cây hậu tố ẩn (Implicit Suffix Tree):** Nén các chuỗi và chỉ giữ lại các nút phân nhánh ($`\ge 2`$ con) cùng các lá. Mọi hậu tố là tiền tố của một hậu tố khác sẽ không có lá riêng và được gọi là **hậu tố ẩn (implicit suffix)**. Nối thêm ký tự canh duy nhất $`\#`$ biến cây hậu tố ẩn thành cây hậu tố tường minh nơi mọi hậu tố đều kết thúc tại một lá riêng biệt.

#### B. Thuật toán xây dựng trực tuyến Ukkonen — $`O(n)`$ (hoặc $`O(n \log \lvert \Sigma \rvert)`$)

OI Wiki (`https://oi-wiki.org/string/suffix-tree/`) trình bày thuật toán Ukkonen xây dựng tăng dần từ trái sang phải, duy trì cây hậu tố ẩn $`T_i`$ của tiền tố $`S[1 \dots i]`$:

- **Biểu diễn điểm hoạt động (Active Point):** Duy trì vị trí chèn hiện tại qua bộ ba $`(\text{active\_node},\ \text{active\_edge},\ \text{active\_len})`$ cùng biến `rem` (số hậu tố ẩn đang chờ được chèn tường minh trong pha hiện tại).
- **Ba quy tắc mở rộng** khi nối $`S[i]`$ vào hậu tố $`S[j \dots i-1]`$:
  1. **Quy tắc 1 (Mở rộng lá):** Đường đi kết thúc tại một lá. Kéo dài cạnh lá thêm $`S[i]`$. **Tối ưu (Con trỏ cuối toàn cục — Global End Pointer):** Biểu diễn mọi cạnh lá bằng $`[l, \infty]`$ dùng chung một biến đếm toàn cục giúp toàn bộ các bước Quy tắc 1 trong cả pha diễn ra tự động trong tổng thời gian $O(1)$ (`global_end`).
  2. **Quy tắc 2 (Phân nhánh / Tách cạnh):** Đường đi dừng bên trong một cạnh (hoặc tại nút trong) mà chưa có cạnh chuyển cho $`S[i]`$. Tách cạnh nếu cần (tạo nút trong mới) và gắn thêm cạnh lá mới $`[i, \infty]`$.
  3. **Quy tắc 3 (Điểm dừng / Khớp ẩn — Showstopper):** Ký tự $`S[i]`$ đã tồn tại sẵn trên đường đi. Không làm gì và **kết thúc ngay pha hiện tại**, vì mọi hậu tố ngắn hơn $`S[j' \dots i]`$ ($`j' > j`$) đều đã có mặt ẩn trong cây.
- **Liên kết hậu tố (Suffix Links / 后缀链接):** Với mọi nút trong $u$ đại diện cho $`x\alpha`$ (một ký tự $x$ và xâu $`\alpha`$), liên kết hậu tố $`\text{link}(u)`$ trỏ tới nút trong đại diện cho $`\alpha`$. Nút trong mới tạo trong một pha sẽ nhận liên kết hậu tố tới nút trong kế tiếp được tạo trong cùng pha đó (hoặc trỏ về gốc nếu không còn nút nào).
- **Kỹ thuật Skip/Count và chứng minh thời gian tuyến tính:** Đi qua một cạnh có độ dài $`\ell \le \text{active\_len}`$ nhảy thẳng tới nút con trong $O(1)$ mà không cần duyệt từng ký tự trung gian. Trên toàn bộ $n$ pha:
  - Tổng số lần tách cạnh / tạo lá theo Quy tắc 2 không quá $`2n`$.
  - Tổng số lần kết thúc pha theo Quy tắc 3 không quá $n$.
  - Đi theo một liên kết hậu tố làm giảm độ sâu nút tối đa $1$, còn mỗi bước skip/count làm tăng độ sâu nút thêm $1$ đồng thời giảm `active_len`; do đó tổng số bước nhảy skip/count trong suốt thuật toán là $O(n)$.
  - Độ phức tạp tổng thể: $`O(n \lvert \Sigma \rvert)`$ với mảng chuyển cố định, $`O(n \log \lvert \Sigma \rvert)`$ với map cân bằng, hoặc $O(n)$ với bảng băm / bảng chữ cái hằng số.

#### C. Đẳng cấu quan trọng trong OI: Cây Hậu Tố = Cây Cha của SAM Xâu Đảo Ngược

Như được nhấn mạnh trực tiếp trên OI Wiki (`https://oi-wiki.org/string/suffix-tree/` và `https://oi-wiki.org/string/sam/`):

- Gọi $`S^R`$ là xâu đảo ngược của $S$. Xây dựng **Automat hậu tố (SAM)** của $`S^R`$ trong thời gian $O(n)$.
- **Cây Cha (Parent Tree / Link Tree)** của $`\text{SAM}(S^R)`$ **đẳng cấu** với Cây hậu tố của $S$!
  - Cụ thể, mỗi lớp tương đương *endpos* của các xâu con trong $`S^R`$ tương ứng 1-1 với một lớp tương đương *startpos* trong $S$, mà đó chính xác là một cạnh/nút của Cây hậu tố của $S$.
  - Đảo ngược cạnh từ cha $p$ đến con $u$ trong Cây Cha của $`\text{SAM}(S^R)`$ cho ra đúng nhãn xâu con độ dài $`\text{len}[u] - \text{len}[p]`$ trong $S$, và ký tự đầu tiên $`S[\text{pos}[u] + \text{len}[p]]`$ quyết định thứ tự từ điển của các nút con.
- **Hệ quả thực chiến trong OI:** Trong thi đấu có giới hạn thời gian, dựng Cây hậu tố qua SAM đảo ngược chỉ cần khoảng 25–30 dòng mã với ít trường hợp biên hơn hẳn thuật toán Ukkonen, đồng thời vẫn giữ nguyên độ phức tạp $O(n)$ và số nút $`2n`$.

#### D. Đẳng cấu cấu trúc: Cây Hậu Tố = Cây Descartes của Mảng `height`

Đối chiếu giữa `https://oi-wiki.org/string/sa/` và `https://oi-wiki.org/ds/cartesian-tree/`:

- **Từ SA + `height` sang Cây hậu tố trong $O(n)$:**
  - Dựng **Cây Descartes cực tiểu (min-Cartesian tree)** trên mảng $`\text{height}[2 \dots n]`$ bằng ngăn xếp đơn điệu trong $O(n)$, gắn $n$ lá hậu tố $`\text{sa}[1], \dots, \text{sa}[n]`$ theo đúng thứ tự, rồi co gộp các nút trong kề nhau có cùng giá trị LCP height. Cây nén thu được **trùng khớp hoàn toàn** với Cây hậu tố của $S$.
- **Từ Cây hậu tố sang SA + `height` trong $O(n)$:**
  - Thực hiện DFS theo thứ tự từ điển trên các cạnh của Cây hậu tố (sắp xếp theo ký tự đầu). Thứ tự thăm các lá hậu tố chính xác là **`sa[1..n]`**, và độ sâu xâu của Tổ tiên chung gần nhất (LCA) giữa hai lá liên tiếp $`\text{sa}[i-1]`$ và $`\text{sa}[i]`$ chính xác là **`height[i]`**.

### 1.3 Các trang OI Wiki liên quan

- Suffix Array: `https://oi-wiki.org/string/sa/`
- Suffix Tree: `https://oi-wiki.org/string/suffix-tree/`
- Suffix Automaton (SAM): `https://oi-wiki.org/string/sam/`
- Suffix Balanced Tree (chèn/xóa hậu tố trực tuyến động): `https://oi-wiki.org/string/suffix-balanced-tree/`
- Cartesian Tree: `https://oi-wiki.org/ds/cartesian-tree/`

---

## 2. Nguồn chính: Luận văn Đội tuyển Quốc gia Trung Quốc (国家集训队论文 / NOI & IOI China)

### 2.1 Xu Zhilei (许智磊), 2004 — *《后缀数组》* (IOI 2004 国家集训队论文)

- **Vai trò lịch sử:** Một trong những luận văn Đội tuyển Quốc gia Trung Quốc đầu tiên giới thiệu Mảng hậu tố một cách hệ thống cho thí sinh OI.
- **Đóng góp cốt lõi:**
  - So sánh mức tiêu tốn bộ nhớ nặng nề và cơ chế con trỏ dễ lỗi của Cây hậu tố (Ukkonen/McCreight) với biểu diễn mảng phẳng gọn nhẹ của Mảng hậu tố.
  - Chứng minh cách kết hợp `sa` với mảng `height` tái hiện các truy vấn cốt lõi của Cây hậu tố (LCP, xâu con lặp, xâu con chung của nhiều xâu) với bộ nhớ và độ dài mã nguồn nhỏ hơn nhiều lần.

### 2.2 Luo Suiqian (罗穗骞), 2009 — *《后缀数组——处理字符串的有力工具》* (IOI 2009 国家集训队论文)

- **Vai trò lịch sử:** "Kinh thánh" kinh điển về Mảng hậu tố trong cộng đồng OI Trung Quốc.
- **Đóng góp lý thuyết và thuật toán cốt lõi:**
  - **Nhân đôi vs. DC3:** Cung cấp mẫu cài đặt sạch, sẵn sàng thi đấu cho cả nhân đôi tiền tố $`O(n \log n)`$ (với radix sort) lẫn DC3 $O(n)$, kèm thực nghiệm cho thấy nhân đôi tối ưu hằng số thường nhanh hơn và đơn giản hơn với $`n \le 10^5`$.
  - **Tư duy phân nhóm (Grouping Paradigm / 分组思想):** Hình thức hóa phép quy giản phổ quát cho các bài toán xâu con theo ngưỡng độ dài: để kiểm tra liệu có tồn tại xâu con độ dài $`\ge k`$ thỏa mãn tính chất $P$, phân hoạch `sa` thành các khối liên tiếp cực đại mà mọi giá trị `height[i]` bên trong đều `>= k`. Hai hậu tố có tiền tố chung độ dài $`\ge k`$ **khi và chỉ khi** chúng thuộc cùng một khối.
  - **7 dạng bài kinh điển được hệ thống hóa trong luận văn:**
    1. *Xâu con lặp dài nhất (cho phép chồng lấp):* $`\max_i \text{height}[i]`$.
    2. *Xâu con lặp dài nhất (không chồng lấp):* Tìm kiếm nhị phân theo $k$; trong mỗi nhóm có $`\text{height} \ge k`$, kiểm tra $`\max(\text{sa}) - \min(\text{sa}) \ge k`$ (POJ 1743).
    3. *Xâu con dài nhất xuất hiện ít nhất $K$ lần:* Tìm kiếm nhị phân theo $k$ (hoặc hàng đợi đơn điệu độ rộng $`K - 1`$) kiểm tra kích thước nhóm $`\ge K`$ (POJ 3261).
    4. *Số xâu con phân biệt:* $`\frac{n(n+1)}{2} - \sum \text{height}[i]`$.
    5. *Xâu con đối xứng dài nhất:* Nối $`S + \# + S^R`$ và truy vấn $`\text{lcp}(\text{suf}(i), \text{suf}(2n + 2 - i))`$ qua SA + RMQ.
    6. *Số lần lặp tối đa / xâu lặp nối tiếp (连续重复子串):* Duyệt chu kỳ độ dài $L$, đặt các điểm chốt tại bội của $L$ ($`1, L+1, 2L+1, \dots`$), dùng $`\text{lcp}`$ (và $`\text{lcs}`$ đảo ngược) giữa hai điểm chốt kề nhau để phát hiện toàn bộ $`O(n \log n)`$ cấu trúc lặp (POJ 3693; sau này được tổng quát hóa trong NOI 2016 P1117).
    7. *Xâu con chung dài nhất của $m$ xâu:* Nối tất cả các xâu bằng các ký tự canh phân biệt nằm ngoài bảng chữ cái, rồi kiểm tra một nhóm `height` có chứa hậu tố đến từ đủ $m$ xâu (hoặc hơn $`m/2`$ xâu, POJ 3294) hay không.

### 2.3 Ge Nong (农革), Sen Zhang, Wai Hong Chan, 2009 / 2011 — *Two Efficient Algorithms for Linear Time Suffix Array Construction*

- **Công bố:** Bản hội nghị đầu tiên *Linear Suffix Array Construction by Almost Pure Induced-Sorting* (DCC 2009); bản tạp chí đầy đủ trên *IEEE Transactions on Computers*, Vol. 60, No. 10, pp. 1471–1484 (2011).
- **Đóng góp cốt lõi:**
  - Giới thiệu **SA-IS**, thuật toán chuẩn vàng $O(n)$ cho xây dựng Mảng hậu tố trong cả lập trình thi đấu lẫn tin sinh học.
  - Chứng minh việc sắp xếp các xâu con LMS độ dài biến thiên chỉ bằng một lượt sắp xếp cảm ứng đảm bảo xâu rút gọn $`S_1`$ bảo toàn đúng thứ tự tương đối của các hậu tố LMS, đồng thời giảm kích thước bài toán ít nhất một nửa ($`n_1 \le \lfloor n / 2 \rfloor`$).
  - Đạt độ dài mã gọn (~100 dòng) với tính cục bộ bộ nhớ đệm tốt hơn rõ rệt và bộ nhớ đỉnh thấp hơn DC3 hay thuật toán Farach-Colton.

### 2.4 Chen Lijie (陈立杰, NOI 2012 WC) & Zhang Tianyang (张天扬, 2015 国家集训队论文) — *《后缀自动机》* / *《后缀自动机及其应用》*

- **Đóng góp cốt lõi:**
  - Hình thức hóa phép đẳng cấu giữa **Cây hậu tố** của $S$ và **Cây Cha** của $`\text{SAM}(S^R)`$.
  - Trình bày cách các kỹ thuật trên cây (Phân tách nặng-nhẹ HLD, cây phân đoạn theo thứ tự DFS, Gộp cây phân đoạn và Link-Cut Tree) vận hành trơn tru trên Cây hậu tố qua SAM đảo ngược mà không cần cài đặt thuật toán Ukkonen.

### 2.5 Liu Yanyi (刘研绎), 2015 — *《后缀自动机在字典树上的拓展》* (2015 国家集训队论文)

- **Đóng góp cốt lõi:**
  - Tổng quát hóa các cấu trúc hậu tố từ một xâu tuyến tính sang một cây Trie bất kỳ (Generalized SAM / Generalized Suffix Tree), chứng minh độ phức tạp $`O(\lvert T \rvert \cdot \lvert \Sigma \rvert)`$ khi xây dựng theo BFS và xử lý triệt để các lỗi kinh điển của việc chèn nhiều xâu theo DFS ngây thơ (như trạng thái rỗng/trùng lặp).
  - Cho phép giải tuyến tính các bài toán đếm xâu con trên nhiều xâu và đường đi trên cây (ví dụ BZOJ 3926).

### 2.6 Jin Ce (金策), 2017 — *《字符串算法选讲》* (NOI 2017 冬令营 / WC)

- **Đóng góp cốt lõi:**
  - Thống nhất truy vấn LCP của Mảng hậu tố / Cây hậu tố với **Lý thuyết Border**, **Bổ đề Tuần hoàn Yếu (Weak Periodicity Lemma)** (nếu $p, q$ là chu kỳ của $S$ và $`p + q \le \lvert S \rvert`$ thì $`\gcd(p, q)`$ cũng là chu kỳ), và **Phân tích Lyndon** (thuật toán Duval).
  - Hệ thống hóa kỹ thuật điểm chốt / Runs $`O(n \log n)`$ để đếm các xâu lặp nối tiếp (`AA` / `AABB`) bằng SA xuôi và ngược kết hợp Sparse Table RMQ.

---

## 3. Kho Bài Tập Đã Xác Minh: Codeforces, Luogu và QOJ

Tất cả các mã bài Codeforces dưới đây đều đã được đối chiếu với `data/cf_profile.json` (`solved_problem_ids`) và có **0 bài trùng lặp** với 61 bài đã giải của `Raiden_Shougun`.

### 3.1 Siêu dữ liệu Kho bài tập phân tầng

| Tầng | Nền tảng & Bài toán | Rating / Độ khó | Thẻ chuẩn & Kỹ thuật con | Ràng buộc chính & Ghi chú |
| --- | --- | --- | --- | --- |
| Foundational | [Luogu P3809 【模板】后缀排序](https://www.luogu.com.cn/problem/P3809) | 提高+/省选− (~1600–1700 CF) | Suffix Array (Doubling / SA-IS) | $`n \le 10^6`$; kiểm tra tối ưu hằng số của nhân đôi tiền tố hoặc SA-IS tuyến tính. |
| Foundational | [Luogu P2408 不同子串个数](https://www.luogu.com.cn/problem/P2408) | 提高+/省选− (~1700 CF) | SA + mảng `height` Kasai | $`n \le 10^5`$; áp dụng trực tiếp công thức $`\frac{n(n+1)}{2} - \sum \text{height}[i]`$. |
| Foundational | [Codeforces EDU Suffix Array](https://codeforces.com/edu/course/2/lesson/2) | 1400–1800 CF (EDU không tính rating) | Nhân đôi, radix sort, LCP, tìm kiếm nhị phân | Bộ bài tập tương tác 5 bước giúp luyện chắc cơ chế và trường hợp biên. |
| Core Target | [Codeforces 427D Match & Catch](https://codeforces.com/problemset/problem/427/D) | 1900 | SA + `height` (nối hai xâu) | $`\lvert s_1 \rvert, \lvert s_2 \rvert \le 5000`$; tìm xâu con ngắn nhất xuất hiện duy nhất ở cả hai xâu qua chặn LCP kề nhau. |
| Core Target | [Codeforces 802I Fake News (hard)](https://codeforces.com/problemset/problem/802/I) | 1900 | SA + `height` + Ngăn xếp đơn điệu / Suffix Tree | $`\sum \lvert s \rvert \le 10^5`$; tính $`\sum_{p} \text{occ}(p)^2`$ trên mọi xâu con phân biệt. |
| Core Target | [Codeforces 873F Forbidden Indices](https://codeforces.com/problemset/problem/873/F) | 2000 | Đảo xâu + SA + Ngăn xếp đơn điệu / DSU | $`n \le 2 \cdot 10^5`$; đảo xâu biến vị trí kết thúc bị cấm thành vị trí bắt đầu hậu tố bị cấm; tối đa hóa $`\lvert a \rvert \cdot \text{freq}(a)`$. |
| Core Target | [Luogu P4248 \[AHOI2013\] 差异](https://www.luogu.com.cn/problem/P4248) | 提高+/省选− (~2000 CF) | SA + `height` + Ngăn xếp đơn điệu / DP trên Suffix Tree | $`n \le 5 \cdot 10^5`$; tổng $`\text{len}(i)+\text{len}(j)-2\cdot\text{lcp}(i,j)`$ trên mọi cặp hậu tố. |
| Stretch | [Codeforces 128B String](https://codeforces.com/problemset/problem/128/B) | 2100 | SA / Suffix Tree + xâu con thứ $k$ | $`n \le 10^5,\ k \le 10^5`$; xâu con nhỏ thứ $k$ theo thứ tự từ điển có tính lặp. |
| Stretch | [Codeforces 123D String](https://codeforces.com/problemset/problem/123/D) | 2300 | SA + Ngăn xếp đơn điệu / Suffix Tree | $`n \le 10^5`$; tính $`\sum \frac{f(p)(f(p)+1)}{2}`$ trên mọi xâu con phân biệt. |
| Stretch | [Codeforces 452E Three strings](https://codeforces.com/problemset/problem/452/E) | 2400 | Generalized SA + DSU / Suffix Tree | $`\sum \lvert s_i \rvert \le 3 \cdot 10^5`$; đếm bộ ba xâu con chung độ dài $l$ với mọi $`1 \le l \le \min \lvert s_i \rvert`$. |
| Stretch | [Codeforces 1073G Yet Another LCP Problem](https://codeforces.com/problemset/problem/1073/G) | 2400 | SA + RMQ + Ngăn xếp đơn điệu / Cây hậu tố ảo | $`n, q \le 2 \cdot 10^5`$; tổng $`\text{lcp}(a_i, b_j)`$ trên hai tập truy vấn $A, B$. |
| Stretch | [Luogu P2178 \[NOI2015\] 品酒大会](https://www.luogu.com.cn/problem/P2178) | 省选/NOI− (~2300 CF) | SA + DSU theo `height` giảm dần (tích max/min) | $`n \le 3 \cdot 10^5`$; trọng số âm đòi hỏi duy trì cả `max1, max2` và `min1, min2` trên mỗi thành phần. |
| Stretch | [Luogu P1117 \[NOI2016\] 优秀的拆分](https://www.luogu.com.cn/problem/P1117) | 省选/NOI− (~2400 CF) | SA xuôi/ngược + RMQ + Kỹ thuật điểm chốt | $`n \le 3 \cdot 10^4`$; đếm số cách tách `AABB` bằng điểm chốt $`O(n \log n)`$ và mảng hiệu. |
| Stretch | [Codeforces 666E Forensic Examination](https://codeforces.com/problemset/problem/666/E) | 2600 | Suffix Tree (SAM đảo ngược) + Gộp cây phân đoạn | $`\lvert S \rvert \le 5 \cdot 10^5,\ q \le 5 \cdot 10^5`$; nâng nhị phân trên Suffix Tree + gộp cây phân đoạn tìm tần suất lớn nhất trong $`[l, r]`$. |
| Stretch | [Luogu P4094 \[HEOI2016/TJOI2016\] 字符串](https://www.luogu.com.cn/problem/P4094) | NOI/NOI+/CTS (~2600 CF) | SA + RMQ + Tìm kiếm nhị phân + Persistent Segment Tree | $`n, m \le 10^5`$; LCP lớn nhất giữa $`S[c \dots d]`$ và một xâu con bất kỳ nằm trong $`S[a \dots b]`$. |
| Stretch | [QOJ #6419 Baby's First Suffix Array Problem](https://qoj.ac/problem/6419) | ICPC Nanjing 2020 (~2500–2700 CF) | Suffix Array + LCP + Cấu trúc dữ liệu | Truy vấn thứ hạng hậu tố của xâu con kết hợp thứ tự SA và ràng buộc đoạn. |
| Stretch | [QOJ #16469 Inversion of Suffix Array](https://qoj.ac/problem/16469) | JAG Summer Camp 2025 (~2600+ CF) | Tính chất cấu trúc SA trên xâu lặp $`S^K`$ | Đếm số nghịch thế trong $`\text{SA}(S^K) \bmod 998244353`$. |
| Stretch | [Luogu P4770 \[NOI2018\] 你的名字](https://www.luogu.com.cn/problem/P4770) | NOI/NOI+/CTS (~2900 CF) | Suffix Tree / SAM + Gộp cây phân đoạn | $`\lvert S \rvert \le 5 \cdot 10^5`$; đếm số xâu con phân biệt của $T$ không xuất hiện trong $`S[l \dots r]`$. |

---

## 4. Đối chiếu Quốc tế & Các Bài báo Học thuật Nền tảng

### 4.1 Các bài báo học thuật nền tảng

1. **Udi Manber & Gene Myers (1990 / 1993):** *Suffix Arrays: A New Method for On-Line String Searches*, SODA 1990 / *SIAM Journal on Computing* 22(5):935–948. Giới thiệu Mảng hậu tố và thuật toán nhân đôi tiền tố $`O(n \log n)`$ như một giải pháp thay thế tiết kiệm bộ nhớ cho Cây hậu tố.
2. **Esko Ukkonen (1995):** *On-line construction of suffix trees*, *Algorithmica* 14(3):249–260. Giới thiệu thuật toán xây dựng Cây hậu tố trực tuyến từ trái sang phải đơn giản đầu tiên trong $O(n)$ bằng điểm hoạt động, liên kết hậu tố và cạnh lá mở (dễ hiểu hơn hẳn Weiner 1973 và McCreight 1976).
3. **Toru Kasai, Gunho Lee, Hiroki Arimura, Shinichi Arikawa, & Kunio Park (2001):** *Linear-Time Longest-Common-Prefix Computation in Suffix Arrays and Its Applications*, CPM 2001, LNCS 2089:181–192. Chứng minh $`\text{height}[\text{rk}[i]] \ge \text{height}[\text{rk}[i-1]] - 1`$ và chỉ ra cách mô phỏng trực tiếp phép duyệt từ dưới lên (bottom-up) của Cây hậu tố trong $O(n)$ ngay trên SA + LCP.
4. **Juha Kärkkäinen & Peter Sanders (2003 / 2006):** *Simple Linear Work Suffix Array Construction*, ICALP 2003 / *JACM* 53(6):918–936. Giới thiệu thuật toán tuyến tính $O(n)$ DC3 (Difference Cover 3 / Skew).

### 4.2 Tài liệu lập trình thi đấu quốc tế

- **CP-Algorithms — Suffix Array:** `https://cp-algorithms.com/string/suffix-array.html`
  - Dùng dịch vòng đánh chỉ số từ 0 bằng cách nối ký tự canh (ASCII 0 hoặc nhỏ hơn hẳn `'a'`), sắp xếp các lớp tương đương `c[]` bằng counting sort trong $`O(n \log n)`$ và tính mảng LCP bằng thuật toán Kasai trong $O(n)$ (`lcp[]`).
- **CP-Algorithms — Suffix Tree (Ukkonen's Algorithm):** `https://cp-algorithms.com/string/suffix-tree-ukkonen.html`
  - Cung cấp cài đặt Ukkonen dựa trên mảng lưu `[l, r)`, `par`, `link` và map `next` ở mỗi nút ($`O(n \log \lvert \Sigma \rvert)`$), đồng thời lưu ý rằng Mảng hậu tố hoặc Automat hậu tố thường được ưu tiên hơn trong thi đấu nhờ sự ngắn gọn và tiết kiệm bộ nhớ.
- **CP-Algorithms — Suffix Automaton:** `https://cp-algorithms.com/string/suffix-automaton.html`
  - Xác nhận chéo tính đối ngẫu giữa Cây Cha và Cây hậu tố.
- **USACO Guide — Suffix Array & String Suffix Structures:** `https://usaco.guide/adv/suffix-array` và `https://usaco.guide/adv/string-suffix`
  - Xác nhận cách dùng tiêu chuẩn trong thi đấu gồm nhân đôi tiền tố + Kasai LCP + RMQ, và chuyển đổi giữa Suffix Tree, Suffix Array và Suffix Automaton.

---

## 5. So sánh Cấu trúc & Tổng hợp Các Cạm bẫy Cài đặt

| Biểu diễn | Thời gian dựng | Bộ nhớ | Phụ thuộc bảng chữ cái | Trực tuyến? | Điểm mạnh & Cạm bẫy chính khi thi đấu |
| --- | --- | --- | --- | --- | --- |
| **Suffix Array (Nhân đôi)** | $`O(n \log n)`$ | $O(n)$ (~4–6 số nguyên/$n$) | Độc lập (sau lượt đầu) | Ngoại tuyến | Dễ cài đặt & gỡ lỗi nhất; xử lý tốt bảng chữ cái số nguyên lớn; cẩn thận chỉ số 1-based vs 0-based và tràn mảng `oldrk` (cần cỡ `2n`). |
| **Suffix Array (SA-IS)** | $O(n)$ | $O(n)$ | $`O(n + \lvert \Sigma \rvert)`$ | Ngoại tuyến | Nhanh nhất ở $`n \ge 10^6`$; dễ sai hơn dưới áp lực phòng thi (lỗi sentinel và đặt lại con trỏ đầu/cuối bucket). |
| **Suffix Tree (Ukkonen)** | $O(n)$ | $`O(n \lvert \Sigma \rvert)`$ hoặc $O(n)$ | $`\lvert \Sigma \rvert`$ hoặc $`\log \lvert \Sigma \rvert`$ | Trực tuyến (nối phải) | Cây trực tuyến thực sự với nhãn cạnh tường minh; mật độ lỗi cao nhất (các ca biên `active_len`, `link`, `rem`) và hằng số bộ nhớ lớn. |
| **Suffix Tree qua SAM đảo ngược** | $O(n)$ | $`O(n \lvert \Sigma \rvert)`$ hoặc $O(n)$ | $`\lvert \Sigma \rvert`$ hoặc $`\log \lvert \Sigma \rvert`$ | Trực tuyến (nối trái) | ~30 dòng mã; đúng cấu trúc Cây hậu tố cho HLD, nâng nhị phân và Gộp cây phân đoạn; cần cẩn thận khi đảo xâu và tính độ lệch chỉ số. |
| **Suffix Tree qua SA + Cây Descartes** | $`O(n \log n)`$ hoặc $O(n)$ | $O(n)$ | Độc lập | Ngoại tuyến | Lý tưởng khi cần đồng thời thứ tự từ điển hậu tố (`sa`) và cấu trúc cây; cần co gộp các nút có `height` bằng nhau nếu muốn đúng nút Cây hậu tố. |

### Các cạm bẫy cài đặt cốt lõi (Hiệu chuẩn theo hồ sơ verdict của `Raiden_Shougun`)

- **`WRONG_ANSWER` (52/126 lượt nộp):**
  - *Quên `long long` (`int64_t`):* Tổng số xâu con $`\frac{n(n+1)}{2}`$ và tổng bình phương tần suất (ví dụ CF 802I, Luogu P4248) tràn kiểu `int` 32-bit khi $`n \ge 10^5`$.
  - *Thiếu sentinel / biên hạng bằng nhau:* Trong nhân đôi tiền tố, `oldrk[i + w]` có thể truy cập tới $2n$; luôn cấp phát `oldrk` kích thước $`2n + 5`$ khởi tạo bằng `0` để khóa thứ hai vượt biên luôn nhỏ hơn hẳn mọi thứ hạng hợp lệ.
  - *Xung đột ký tự phân tách khi nối nhiều xâu:* Khi nối $m$ xâu cho SA, mọi ký tự ngăn cách phải **đôi một phân biệt** và nhỏ hơn (hoặc nằm ngoài) bảng chữ cái; dùng chung một ký tự `#` sẽ khiến `lcp` vượt qua ranh giới giữa hai xâu!
  - *Lỗi lệch 1 đơn vị trong Kasai `height`:* `height[1] = 0`, và khi `rk[i] == 1` phải đặt lại `k = 0` và bỏ qua việc đọc `sa[rk[i] - 1]`.
  - *Trọng số âm khi dùng DSU theo `height` (ví dụ NOI 2015 P2178):* Tích của hai số âm có thể lớn hơn tích hai số dương; cần lưu đồng thời `(max1, max2)` và `(min1, min2)` cho mỗi thành phần DSU.
- **`RUNTIME_ERROR` / `MEMORY_LIMIT_EXCEEDED`:**
  - Trong Suffix Tree / SAM, số trạng thái tối đa là $`2n + 1`$ (tuyệt đối không cấp phát cỡ $n$).
  - Khi $`\lvert \Sigma \rvert`$ lớn, tránh dùng `int ch[2*N][26]` hay `int ch[2*N][128]`; thay bằng `std::map`, vector nhỏ đã sắp xếp, hoặc chuyển sang Suffix Array.
- **`TIME_LIMIT_EXCEEDED`:**
  - Luôn dùng `ios::sync_with_stdio(false); cin.tie(nullptr);`.
  - Với nhân đôi tiền tố ở $`n = 10^6`$ (Luogu P3809), áp dụng đầy đủ các tối ưu hằng số của OI Wiki (bỏ counting sort khóa thứ hai, thu hẹp $`m \leftarrow p`$, lưu đệm `px[i] = rk[id[i]]`, và dừng sớm khi $`p = n`$).
