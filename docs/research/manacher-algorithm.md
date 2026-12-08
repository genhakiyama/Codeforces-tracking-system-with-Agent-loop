# Ghi Chú Nghiên Cứu: Thuật Toán Manacher

> **Chủ đề:** Thuật toán Manacher (Xâu con đối xứng dài nhất & Toàn bộ bán kính đối xứng cực đại)  
> **Ngữ cảnh hồ sơ:** Cá nhân hóa cho tài khoản Codeforces `Raiden_Shougun` (Rating 1764, Expert; Dải luyện tập khuyến nghị: 1800–2000; Tag cốt lõi còn yếu: `strings`, đã giải = 3, rating cao nhất đã giải = 1800; Ngôn ngữ ưu tiên: `C++23`).  
> **Trạng thái xác minh:** Đã đối chiếu nguồn sơ cấp theo đúng thứ tự ưu tiên (OI Wiki, Luận văn Đội tuyển Quốc gia Trung Quốc, Codeforces/Luogu/QOJ, CP-Algorithms). Không trùng lặp bất kỳ bài nào với `solved_problem_ids` trong `data/cf_profile.json`.

---

## 1. Bản Đồ Nguồn Sơ Cấp (Theo Thứ Tự Ưu Tiên)

1. **OI Wiki (Định nghĩa chuẩn, chứng minh, biến thể & độ phức tạp):**
   - [OI Wiki — Manacher](https://oi-wiki.org/string/manacher/)
   - [OI Wiki — 回文树 (Palindrome Automaton / PAM)](https://oi-wiki.org/string/pam/)
2. **Luận văn Đội tuyển Quốc gia Trung Quốc (国家集训队论文 / Tuyển tập Luận văn Đội tuyển Dự tuyển IOI Trung Quốc):**
   - **翁文涛 (Weng Wentao), 2017** — 《回文树及其应用》 (*2017 年 IOI 中国国家候选队论文集*). Thiết lập cầu nối cấu trúc giữa mảng bán kính đối xứng cực đại của Manacher, Cây đối xứng (Palindromic Tree / PAM), liên kết hậu tố (`fail`), phân rã theo cấp số cộng logarit của các hậu tố đối xứng, cùng các tối ưu hóa DP và cấu trúc bền vững (persistence).
   - **陈孙立 (Chen Sunli), 2019** — 《子串周期查询问题的相关算法及其应用》 (*2019 年 IOI 中国国家候选队论文集*). Phát triển lý thuyết chu kỳ (period) và tiền-hậu tố trùng khớp (border) của xâu con, lý giải mối liên hệ đại số giữa các xâu đối xứng chồng lấp và các đoạn lặp tuần hoàn (periodic runs).
   - **徐安矣 (Xu Anyi), 2023** — 《浅谈回文串问题的相关算法及其应用》 (*2023 年 IOI 中国国家候选队论文集*). Tổng hợp thuật toán Manacher cùng PAM và kỹ thuật duy trì các cấp số cộng tiền tố/hậu tố đối xứng trên cây phân đoạn (segment tree) cho bài toán truy vấn đoạn và cập nhật động.
   - *(Tài liệu bổ sung Trại đông NOI / Bài giảng Đội tuyển)* **金策 (Jin Ce), 2017** — 《字符串算法选讲》. Trình bày chứng minh chặt chẽ cho Bổ đề Chu kỳ Yếu (Weak Periodicity Lemma), lý thuyết Border/Period và phân rã chuỗi đối xứng bậc logarit của các hậu tố đối xứng.
3. **Bài báo gốc & Tài liệu nền tảng luyện tập:**
   - **Glenn K. Manacher (1975)**, *"A New Linear-Time 'On-Line' Algorithm for Finding the Smallest Initial Palindrome of a String"*, *Journal of the ACM (JACM)*, Vol. 22, Issue 3, pp. 346–351. (Sau đó được tổng quát hóa để tìm toàn bộ xâu con đối xứng cực đại trong thời gian tuyến tính, ví dụ bởi Apostolico, Breslauer và Galil, 1995.)
   - **Codeforces** (`https://codeforces.com/problemset`), **Luogu** (`https://www.luogu.com.cn/`) và **QOJ** (`https://qoj.ac/`): đã xác minh siêu dữ liệu bài toán, giới hạn dữ liệu, mức độ khó/rating và bộ tag (xem Mục 6).
4. **Đối chiếu quốc tế:**
   - [CP-Algorithms — Manacher's Algorithm](https://cp-algorithms.com/string/manacher.html) — đối chiếu giữa cách cài đặt hai mảng riêng biệt $`d_1`$/$`d_2`$ và cách hợp nhất bằng ký tự lính canh cùng các bất biến chỉ số chính xác.

---

## 2. Định Nghĩa Chuẩn & Mô Hình Hóa (OI Wiki & CP-Algorithms)

Cho xâu $`s[0 \dots n-1]`$ có độ dài $n$ trên bảng chữ cái $`\Sigma`$. Một xâu con $`s[L \dots R]`$ là **xâu đối xứng (palindrome)** nếu $`s[L + k] = s[R - k]`$ với mọi $`0 \le k \le R - L`$.

### 2.1 Mô Hình Hai Mảng (Không Chèn Ký Tự Phân Cách)

Theo [OI Wiki — Manacher](https://oi-wiki.org/string/manacher/) và [CP-Algorithms](https://cp-algorithms.com/string/manacher.html), ta có thể biểu diễn mọi xâu con đối xứng cực đại trực tiếp trên $s$ bằng hai mảng độ dài $n$:

- **Xâu đối xứng độ dài lẻ ($`d_1`$):** $`d_1[i]`$ là số lượng xâu đối xứng độ dài lẻ nhận chỉ số $i$ làm tâm (tương đương nửa độ dài cực đại tính cả tâm):

```math
d_1[i] = \max \{ k \ge 1 \mid 0 \le i - k + 1 \text{ and } i + k - 1 < n \text{ and } s[i - k + 1 \dots i + k - 1] \text{ is a palindrome} \}
```

  Xâu đối xứng lẻ cực đại tại tâm $i$ là $`s[i - d_1[i] + 1 \dots i + d_1[i] - 1]`$, có độ dài $`2 d_1[i] - 1`$.

- **Xâu đối xứng độ dài chẵn ($`d_2`$):** $`d_2[i]`$ là số lượng xâu đối xứng độ dài chẵn nhận khe giữa $`i - 1`$ và $i$ làm tâm (với $i$ là tâm bên phải):

```math
d_2[i] = \max \{ k \ge 0 \mid 0 \le i - k \text{ and } i + k - 1 < n \text{ and } s[i - k \dots i + k - 1] \text{ is a palindrome} \}
```

  Xâu đối xứng chẵn cực đại tại khe $`(i - 1, i)`$ là $`s[i - d_2[i] \dots i + d_2[i] - 1]`$, có độ dài $`2 d_2[i]`$.

### 2.2 Biến Đổi Hợp Nhất Kèm Ký Tự Phân Cách & Lính Canh Biên

Như được nhấn mạnh trong [OI Wiki — Manacher](https://oi-wiki.org/string/manacher/), khi chèn một ký tự phân cách `#` (không thuộc bảng chữ cái $`\Sigma`$) vào giữa mọi cặp ký tự kề nhau và ở hai đầu xâu, cộng thêm hai ký tự lính canh biên **khác nhau** ngoài bảng chữ cái (dấu mũ ở chỉ số 0 và dấu đô-la ở cuối), ta thu được xâu biến đổi $t$ có độ dài $m = 2n + 3$:

```math
t = \texttt{"\^{}"} + \texttt{"\#"} + s[0] + \texttt{"\#"} + s[1] + \texttt{"\#"} + \dots + s[n-1] + \texttt{"\#"} + \texttt{"\$"}
```

- Mỗi ký tự gốc $`s[k]`$ nằm tại chỉ số $`2k + 2`$ trong $t$ (tâm độ dài lẻ).
- Mỗi khe giữa $`s[k-1]`$ và $`s[k]`$ nằm tại chỉ số $`2k + 1`$ trong $t$ (tâm độ dài chẵn).
- Gọi $`p[i]`$ là bán kính trong $t$ (tính cả tâm $i$) sao cho $`t[i - p[i] + 1 \dots i + p[i] - 1]`$ là xâu đối xứng cực đại nhận $i$ làm tâm trong $t$.
- **Ánh xạ tương ứng chính xác:**
  - Độ dài xâu đối xứng cực đại tương ứng trong xâu gốc $s$ luôn bằng $`p[i] - 1`$.
  - Đoạn đóng đánh số từ 0 tương ứng trong $s$ là $`[L, R]`$ với:

```math
L = \frac{i - p[i]}{2}, \qquad R = \frac{i + p[i]}{2} - 2 \quad (\text{valid whenever } p[i] > 1)
```

  - Do $`t[0] = \texttt{"\^{}"} \ne \texttt{"\$"} = t[m-1]`$, vòng lặp mở rộng `while (t[i - p[i]] == t[i + p[i]]) ++p[i];` tự động dừng mà không cần kiểm tra biên chỉ số tường minh, giúp giảm đáng kể lỗi đoán sai nhánh (branch misprediction) trên dữ liệu lớn (ví dụ Luogu `P3805` với $`n \le 1.1 \times 10^7`$).

---

## 3. Bất Biến Cốt Lõi, Chứng Minh Tính Đúng Đắn & Phân Tích Độ Phức Tạp

### 3.1 Bất Biến Hộp Đối Xứng Phải Nhất

Trong quá trình duyệt $i$ từ $1$ đến $`m - 2`$, ta duy trì xâu đối xứng có tâm $`id`$ với **biên phải lớn nhất** đã gặp tính đến thời điểm hiện tại. Có hai quy ước tương đương thường xuất hiện trong tài liệu sơ cấp:

- **Quy ước nửa mở (dạng hợp nhất trên OI Wiki):** $`mx = id + p[id]`$, tức là $`t[2 \cdot id - mx + 1 \dots mx - 1]`$ là xâu đối xứng.
- **Quy ước đoạn đóng (dạng $`d_1`$/$`d_2`$ trên OI Wiki & CP-Algorithms):** duy trì đoạn đóng $`[l, r]`$ của xâu đối xứng xa nhất về bên phải, với tâm $`(l + r) / 2`$.

### 3.2 Bổ Đề Đối Xứng Gương & Tính Đúng Đắn Của Bước Khởi Tạo

Giả sử $`i < mx`$ (tương đương $`i \le r`$). Đặt $`j = 2 \cdot id - i`$ là điểm đối xứng gương của $i$ qua tâm $`id`$. Vì $`t[2 \cdot id - mx + 1 \dots mx - 1]`$ đối xứng nên:

```math
t[i - k] = t[j + k] \quad \text{and} \quad t[i + k] = t[j - k] \qquad \forall\, 0 \le k < mx - i
```

Do đó, mọi xâu đối xứng tâm $j$ nằm hoàn toàn bên trong hộp phải nhất $`(2 \cdot id - mx, mx)`$ đều phản xạ nguyên vẹn sang một xâu đối xứng tâm $i$:

```math
p[i] \ge \min(p[2 \cdot id - i],\; mx - i)
```

Có đúng ba trường hợp loại trừ nhau xảy ra (như phân tích trong OI Wiki và Glenn Manacher, 1975):

1. **Nằm hoàn toàn bên trong ($`p[j] < mx - i`$):** Cặp ký tự không khớp $`t[j - p[j]] \ne t[j + p[j]]`$ nằm hẳn bên trong hộp, nên ảnh phản xạ $`t[i + p[j]] \ne t[i - p[j]]`$ cũng không khớp ngay lập tức. Suy ra $`p[i] = p[j]`$ chính xác; vòng `while` thực hiện **0** lần mở rộng thành công.
2. **Vượt quá biên trái ($`p[j] > mx - i`$):** Xâu đối xứng tại $j$ vươn quá biên trái $`l = 2 \cdot id - mx + 1`$. Vì bản thân hộp dừng mở rộng tại cặp $`(l - 1, mx)`$, ta có $`t[l - 1] \ne t[mx]`$. Nhờ tính đối xứng của xâu tâm $j$, ta có $`t[l - 1] = t[2j - (l - 1)] = t[2i - mx]`$, suy ra $`t[2i - mx] \ne t[mx]`$. Vậy $`p[i] = mx - i`$ chính xác; vòng `while` một lần nữa thực hiện **0** lần mở rộng thành công.
3. **Chạm đúng biên trái ($`p[j] = mx - i`$):** Ký tự $`t[mx]`$ chưa từng được so sánh với $`t[2i - mx]`$. Quá trình mở rộng bắt đầu từ bán kính $`mx - i`$, và **mỗi** bước mở rộng thành công đều làm tăng chặt $`i + p[i]`$ vượt quá $`mx`$, dẫn đến cập nhật ngay $`mx \leftarrow i + p[i]`$ và $`id \leftarrow i`$.

### 3.3 Chứng Minh Độ Phức Tạp Thời Gian & Bộ Nhớ $`\mathcal{O}(n)`$ Khấu Hao

Chọn hàm thế năng $`\Phi = mx`$ (bị chặn bởi $`0 \le mx \le m - 1`$).

- Ở mỗi lượt của vòng `for` ngoài, vòng `while` thực hiện tối đa $`1`$ phép so sánh ký tự thất bại.
- Mọi phép so sánh ký tự **thành công** bên trong vòng `while` chỉ xảy ra khi $`i + p[i] \ge mx`$ (Trường hợp 3 hoặc $`i \ge mx`$), nên sau $c$ lần so sánh thành công, giá trị $`mx`$ tăng thêm ít nhất $c$ (tức $`i + p[i]`$ vượt chặt giá trị $`mx`$ cũ).
- Vì $`mx`$ đơn điệu không giảm và bị chặn trên bởi $`m = 2n + 3`$, tổng số phép so sánh ký tự thành công trong toàn bộ thuật toán không vượt quá $`2n + 2`$.
- Tổng số phép so sánh ký tự tối đa là $`2m = 4n + 6`$, chứng minh độ phức tạp tuyến tính chặt: thời gian $`\mathcal{O}(n)`$ và bộ nhớ phụ $`\mathcal{O}(n)`$.

---

## 4. Tính Chất Lý Thuyết Sâu (OI Wiki & Luận Văn Đội Tuyển Quốc Gia Trung Quốc)

### 4.1 Cận Trên Số Lượng Xâu Con Đối Xứng Phân Biệt ($`\le n`$)

Một định lý kinh điển được chứng minh trực tiếp qua thuật toán Manacher (trích dẫn trong OI Wiki, 翁文涛 2017 và 徐安矣 2023):

- **Định lý:** Mọi xâu $s$ độ dài $n$ chứa tối đa $n$ xâu con đối xứng khác rỗng phân biệt.
- **Chứng minh qua bất biến Manacher:** Giả sử xâu đối xứng $P$ kết thúc tại vị trí $r$ **lần đầu tiên** (lần xuất hiện trái nhất). Nếu $P$ nằm hoàn toàn bên trong hộp phải nhất hiện tại $`[L, R]`$ với $`r \le R`$, thì phép phản xạ $P$ qua tâm của $`[L, R]`$ sẽ tạo ra một bản sao y hệt của $P$ kết thúc chặt trước $r$, mâu thuẫn với giả thiết $r$ là điểm kết thúc trái nhất của $P$. Do đó, mọi xâu đối xứng phân biệt mới phát hiện bắt buộc phải mở rộng biên phải $R$ (tức xuất hiện tại một đầu mút phải $r$ mới). Vì mỗi vị trí $`r \in \{0, \dots, n-1\}`$ chỉ có thể là điểm kết thúc của tối đa một xâu đối xứng phân biệt **mới** (chính là hậu tố đối xứng dài nhất kết thúc tại $r$; mọi hậu tố đối xứng ngắn hơn kết thúc tại $r$ đều bị phản xạ vào bên trong hậu tố dài nhất đó nên đã xuất hiện từ trước), tổng số xâu con đối xứng khác rỗng phân biệt không vượt quá $n$.

### 4.2 Cầu Nối Cấu Trúc Sang Border, Chu Kỳ & Chuỗi Đối Xứng (翁文涛 2017, 陈孙立 2019, 金策 2017, 徐安矣 2023)

- **Tương đương giữa Palindrome và Border:** Với mọi xâu đối xứng $P$, một tiền tố thực sự $B$ của $P$ là một **border** (tiền-hậu tố trùng khớp) của $P$ khi và chỉ khi $B$ cũng là một **hậu tố đối xứng** (và tiền tố đối xứng) của $P$.
- **Phân rã theo cấp số cộng bậc logarit:** Theo Bổ đề Chu kỳ Yếu (金策 2017; 陈孙立 2019), toàn bộ các border của một xâu — và do đó toàn bộ các hậu tố đối xứng của bất kỳ tiền tố $`s[0 \dots i]`$ nào — đều phân hoạch thành $`\mathcal{O}(\log n)`$ cấp số cộng theo độ dài (gọi là **chuỗi đối xứng / palindrome series**).
- **So sánh Manacher và Cây đối xứng (PAM):**
  - **Manacher** hoạt động offline/bán-online, tính bán kính cực đại tại mọi tâm với hằng số thời gian cực nhỏ trong $`\mathcal{O}(n)`$ thời gian và $`\mathcal{O}(n)`$ bộ nhớ (độc lập với kích thước bảng chữ cái $`\lvert \Sigma \rvert`$, dùng được ngay cả cho bảng chữ cái số nguyên/vector tùy ý như CF `1080E`), đồng thời trả lời truy vấn *"liệu $`s[L \dots R]`$ có đối xứng không?"* trong $`\mathcal{O}(1)`$ nhờ công thức:

```math
s[L \dots R] \text{ is a palindrome} \iff p[L + R + 2] - 1 \ge R - L + 1
```

  - **PAM (Eertree)** (Rubinchik & Shur 2015; 翁文涛 2017) hoạt động online hoàn toàn, quản lý các xâu con đối xứng **phân biệt**, số lần xuất hiện và cây liên kết `fail` / `slink` (series link), cho phép giải bài toán DP phân hoạch đối xứng trong $`\mathcal{O}(n \log n)`$, nhưng tốn $`\mathcal{O}(n \lvert \Sigma \rvert)`$ hoặc $`\mathcal{O}(n \log \lvert \Sigma \rvert)`$ bộ nhớ/thời gian cho các cạnh chuyển trạng thái.
  - **Mở rộng động / Truy vấn đoạn (徐安矣 2023):** Kết hợp đối xứng kiểu Manacher với cây phân đoạn quản lý $`\mathcal{O}(\log n)`$ cấp số cộng tiền tố/hậu tố đối xứng cho phép gộp đoạn, hỗ trợ cập nhật điểm hoặc truy vấn đối xứng trên đoạn — nơi PAM thuần túy khó gộp trực tiếp.

---

## 5. Biến Thể, Mở Rộng & Tối Ưu Hóa Hằng Số

1. **Quan hệ tương đương tổng quát (Phản đối xứng / Hàm so khớp tùy biến):**
   - Chứng minh đối xứng gương của Manacher chỉ yêu cầu vị từ so khớp $`\text{match}(a, b)`$ là một **quan hệ đối xứng tương thích phép đối hợp** (cụ thể, $`\text{match}(a, b) \iff \text{match}(b, a)`$ và dọc theo chuỗi phản xạ nếu $`\text{match}(x, y)`$, $`\text{match}(y, z)`$, $`\text{match}(z, w)`$ thì phép truyền đối xứng gương được bảo toàn).
   - **Ứng dụng (Luogu `P3501` — POI 2010 ANT-Antisymmetry):** Một xâu nhị phân là phản đối xứng nếu đảo ngược xâu và lật bit `0` $`\leftrightarrow`$ `1` thu lại chính nó. Chỉ các tâm **độ dài chẵn** mới hợp lệ, với vị từ so sánh `s[l] != s[r]` (tương đương `s[l] == (s[r] ^ 1)`). Lưu ý rằng tâm độ dài lẻ không bao giờ phản đối xứng vì ký tự chính giữa không thể bằng phần bù của chính nó.
2. **Manacher 2D / Bảng chữ cái tùy ý (CF `1080E` — Sonya and Matrix Beauty):**
   - Manacher không phụ thuộc vào $`\lvert \Sigma \rvert = 26`$. Mỗi "ký tự" có thể là một vector tần suất 26 phần tử (hoặc giá trị băm đa thức của nó), còn các hàng "không hợp lệ" được gán mã lính canh duy nhất để không bao giờ khớp với bất kỳ hàng nào khác.
3. **Xâu đối xứng dài nhất kết thúc/bắt đầu tại mỗi vị trí (Luogu `P4555` — 最长双回文串):**
   - Sau khi chạy Manacher trên $t$, với mỗi tâm $i$, đầu mút phải $`i + p[i] - 1`$ có xâu đối xứng độ dài ít nhất $`p[i] - 1`$. Gán `left_max[i + p[i] - 1] = max(..., p[i] - 1)` rồi lan truyền từ phải sang trái / từ trái sang phải:

```math
\text{left\_max}[k] = \max(\text{left\_max}[k],\; \text{left\_max}[k + 2] - 2)
```

   - Lan truyền tương tự cho `right_max` từ các đầu mút trái. Cách này tìm được xâu đối xứng dài nhất kết thúc/bắt đầu tại mọi ranh giới trong thời gian $`\mathcal{O}(n)`$ mà không cần bất kỳ cấu trúc dữ liệu nào.
4. **Đếm xâu đối xứng theo đầu mút bằng mảng hiệu (CF `17E`, Luogu `P1659`, Luogu `P6216`):**
   - Mỗi tâm $i$ đóng góp $`+1`$ vào số lượng xâu đối xứng kết thúc trên đoạn $`[i, i + p[i] - 1]`$ (và bắt đầu trên đoạn $`[i - p[i] + 1, i]`$). Một lần lấy mảng cộng dồn trên mảng hiệu cho ra ngay số lượng bắt đầu/kết thúc chính xác trong $`\mathcal{O}(n)`$.
   - Với tổng có trọng số trên mọi xâu đối xứng bao phủ các vị trí khớp KMP (Luogu `P6216`), khai triển trọng số hình tam giác $`\min(k - L + 1, R - k + 1)`$ rút gọn về **mảng cộng dồn bậc hai** trong $`\mathcal{O}(n)`$.
5. **Xâu đối xứng ngắn nhất bắt đầu/kết thúc tại mỗi vị trí (CF `1827C`):**
   - Trong khi Manacher cho biết xâu đối xứng *dài nhất* tại mỗi tâm, việc tìm xâu đối xứng chẵn khác rỗng *ngắn nhất* kết thúc tại mỗi vị trí $r$ vẫn làm được trong $`\mathcal{O}(n)`$ (dùng DSU / ngăn xếp đơn điệu / quét các tâm $i$ phủ qua $r$) vì tâm hợp lệ xa nhất về bên phải $`c < r`$ phủ được $r$ sẽ cực tiểu hóa $`2(r - c)`$.
6. **Tối ưu hóa bộ nhớ & hằng số cho $`n \approx 10^7`$ (Luogu `P3805`, CF `17E`):**
   - Khi giới hạn bộ nhớ chặt (CF `17E`: 128 MB, $`n \le 2 \times 10^6`$; Luogu `P3805`: $`n \le 1.1 \times 10^7`$), cần tránh chi phí cấp phát lại của `std::string`, hoặc chạy **dạng hai mảng tại chỗ** (`d1`, `d2`) hay cấp phát trước `std::vector<int>` / mảng tĩnh (`2 * n + 3` ký tự + bán kính kiểu `int`) kết hợp `ios::sync_with_stdio(false); cin.tie(nullptr);`.

---

## 6. Bộ Bài Tập Thực Hành Đã Xác Minh (Codeforces, Luogu, QOJ)

Mọi mã bài Codeforces dưới đây đều đã được kiểm tra chéo với `solved_problem_ids` trong `data/cf_profile.json` (**không trùng lặp**).

| Phân tầng | Nền tảng & Bài toán | Rating / Độ khó | Ràng buộc & Tag | Biến thể / Kỹ thuật cụ thể được kiểm tra |
| :--- | :--- | :--- | :--- | :--- |
| Nền tảng | [Luogu P3805 — 【模板】Manacher](https://www.luogu.com.cn/problem/P3805) | 提高 (Template) | $`n \le 1.1 \times 10^7`$; `Manacher` | Manacher tuyến tính chuẩn dùng lính canh biên và nhập xuất nhanh |
| Nền tảng | [QOJ #787 — Manacher 算法](https://qoj.ac/problem/787) | Khởi động (Template) | Bài mẫu tuyến tính chuẩn | Kiểm tra cài đặt sạch trên hệ thống chấm QOJ |
| Nền tảng | [CF 159D — Palindrome pairs](https://codeforces.com/problemset/problem/159/D) | `*1500` | $`n \le 2000`$; `dp`, `strings` | Đếm cặp xâu đối xứng rời nhau bằng mảng đếm đầu/cuối từ Manacher |
| Mục tiêu trọng tâm | [CF 1326D2 — Prefix-Suffix Palindrome (Hard)](https://codeforces.com/problemset/problem/1326/D2) | `*1800` | $`\sum n \le 10^6`$; `strings`, `greedy`, `hashing` | Khớp tham lam hai đầu ngoài + tìm tiền tố/hậu tố đối xứng dài nhất phần lõi bằng Manacher |
| Mục tiêu trọng tâm | [Luogu P3501 — \[POI 2010\] ANT-Antisymmetry](https://www.luogu.com.cn/problem/P3501) | 提高 (~CF 1800) | $`n \le 5 \times 10^5`$; `Manacher`, `hashing` | Vị từ tương đương tổng quát (`0` $`\leftrightarrow`$ `1`) chỉ trên các tâm chẵn |
| Mục tiêu trọng tâm | [Luogu P4555 — \[国家集训队\] 最长双回文串](https://www.luogu.com.cn/problem/P4555) | 提高 (~CF 1900) | $`n \le 10^5`$; `Manacher`, `dp` | Lan truyền độ dài tại đầu mút (`left_max` / `right_max`) để tách thành hai xâu đối xứng liền kề |
| Mục tiêu trọng tâm | [Luogu P1659 — \[国家集训队\] 拉拉队排练](https://www.luogu.com.cn/problem/P1659) | 提高 (~CF 1900) | $`n \le 10^6`$; `Manacher`, `greedy` | Đếm tần suất xâu đối xứng lẻ qua mảng hiệu + lũy thừa nhanh theo modulo |
| Mục tiêu trọng tâm | [CF 1943B — Non-Palindromic Substring](https://codeforces.com/problemset/problem/1943/B) | `*2000` | $`\sum n, \sum q \le 2 \times 10^5`$; `strings`, `math`, `hashing` | Kiểm tra đối xứng xâu con trong $`\mathcal{O}(1)`$ bằng Manacher + cấu trúc chu kỳ 1 / chu kỳ 2 |
| Trọng tâm / Nâng cao | [CF 1080E — Sonya and Matrix Beauty](https://codeforces.com/problemset/problem/1080/E) | `*2100` | $`n, m \le 250`$; `strings`, `bitmasks`, `hashing` | Nén cặp cột 2D + Manacher trên bảng chữ cái tổng quát dạng vector 26 chiều |
| Nâng cao | [Luogu P5446 — \[THUPC 2018\] 绿绿和串串](https://www.luogu.com.cn/problem/P5446) | 提高 (~CF 2100) | $`\sum n \le 5 \times 10^6`$; `Manacher` | Quy hoạch động gập hậu tố từ phải sang trái dựa trên các bán kính Manacher chạm biên xâu |
| Nâng cao | [CF 1827C — Palindrome Partition](https://codeforces.com/problemset/problem/1827/C) | `*2200` | $`\sum n \le 5 \times 10^5`$; `dp`, `data structures`, `strings` | Manacher + xâu đối xứng chẵn ngắn nhất kết thúc tại mỗi chỉ số + DP tuyến tính |
| Nâng cao | [CF 30E — Tricky and Clever Password](https://codeforces.com/problemset/problem/30/E) | `*2200` | $`n \le 10^5`$; `strings`, `binary search`, `data structures` | Manacher cho xâu đối xứng lẻ ở giữa + KMP/Z-function cho tiền tố-hậu tố đối xứng + tiền tố cực đại |
| Nâng cao | [CF 17E — Palisection](https://codeforces.com/problemset/problem/17/E) | `*2400` | $`n \le 2 \times 10^6`$, 128 MB; `strings`, `combinatorics` | Đếm phần bù các cặp xâu đối xứng giao nhau bằng mảng hiệu Manacher dưới giới hạn bộ nhớ chặt |
| Nâng cao / Olympic | [Luogu P6216 — 回文匹配](https://www.luogu.com.cn/problem/P6216) | 省选/NOI- (~CF 2400) | $`n, m \le 3 \times 10^6`$; `KMP`, `Manacher`, `prefix sums` | Kết hợp vị trí khớp KMP với bán kính Manacher bằng mảng cộng dồn bậc hai |
| Nâng cao / Olympic | [QOJ #7364 — 回文 (GDKOI 2021 Day 1)](https://qoj.ac/problem/7364) | Olympiad (~CF 2500+) | Chọn đội tuyển tỉnh; `strings`, `palindromes` | Cấu trúc đối xứng nâng cao và bài toán đếm vượt ngoài truy vấn bán kính cơ bản |
| Nâng cao / Olympic | [QOJ #5037 — 回文 (集训队互测 2022 Round 7)](https://qoj.ac/problem/5037) | Olympiad (~CF 2800+) | Thi nội bộ Đội tuyển Quốc gia; `palindromes` | Phân rã cấu trúc đối xứng cấp cao gắn với các luận văn Đội tuyển Quốc gia Trung Quốc |

---

## 7. Cạm Bẫy Cài Đặt & Rào Chắn Phòng Lỗi (Cá Nhân Hóa Cho `Raiden_Shougun`)

Dựa trên phân bố kết quả nộp bài của người dùng (`WRONG_ANSWER`: 52, `RUNTIME_ERROR`: 4, `TIME_LIMIT_EXCEEDED`: 4, `MEMORY_LIMIT_EXCEEDED`: 1):

1. **Lỗi lệch 1 chỉ số khi ánh xạ (`WRONG_ANSWER`):** Luôn xác định rõ liệu $`p[i]`$ có tính cả tâm (`p[i] >= 1`, độ dài gốc `p[i] - 1`) hay không tính tâm (`r[i] >= 0`, độ dài gốc `r[i]`). Trộn lẫn hai quy ước sẽ làm sai công thức `L = (i - p[i]) / 2`, `R = (i + p[i]) / 2 - 2` và truy vấn $`\mathcal{O}(1)`$ dạng `p[L + R + 2] - 1 >= R - L + 1`.
2. **Hai lính canh biên giống nhau (`RUNTIME_ERROR` / Vòng lặp vô hạn):** Hai lính canh ở hai đầu của $t$ BẮT BUỘC phải khác nhau, đồng thời khác `#` và khác mọi ký tự trong $`\Sigma`$ (ví dụ `^`, `#`, `$` cho chữ cái tiếng Anh thường; hoặc ba số âm phân biệt `-1, -2, -3` cho bảng chữ cái số nguyên tùy ý). Nếu `t[0] == t[m - 1]`, vòng `while` sẽ truy cập vượt biên mảng.
3. **Tràn số nguyên 32-bit (`WRONG_ANSWER`):** Tổng số xâu con đối xứng trong xâu độ dài $n$ có thể đạt tới $`\binom{n+1}{2} \approx 5 \times 10^{11}`$ (với $`n = 10^6`$), và số cặp xâu đối xứng (CF `17E`, CF `159D`) có thể đạt $`\mathcal{O}(n^4)`$ trước khi lấy modulo. Luôn cộng dồn kết quả bằng `long long` (`int64_t`).
4. **Giới hạn bộ nhớ & Cấp phát `std::string` (`MEMORY_LIMIT_EXCEEDED` / `TIME_LIMIT_EXCEEDED`):** Với $`n \ge 2 \times 10^6`$, xâu $t$ có kích thước $`2n + 3`$. Cần cấp phát trước `t.reserve(2 * n + 3)` và tránh lưu mảng bán kính 64-bit không cần thiết (`int` là đủ vì $`p[i] \le n + 1`$).
5. **Stress-test tất định:** Luôn đối chiếu kết quả Manacher (`p`, `d1`, `d2`, cùng các mảng dẫn xuất `left_max`/`right_max` hay mảng hiệu) với hàm vét cạn mở rộng tâm $`\mathcal{O}(n^2)`$ dài khoảng 10 dòng trên các xâu nhỏ ngẫu nhiên thuộc bảng chữ cái $`\{a, b\}`$ (bảng chữ cái nhị phân tối đa hóa va chạm đối xứng và phơi bày lỗi biên ngay lập tức).
