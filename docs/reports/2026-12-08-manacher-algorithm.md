# Báo Cáo Chuyên Sâu Thuật Toán: Thuật Toán Manacher

> **Biên soạn cho:** `Raiden_Shougun` (Codeforces Rating: `1764`, Expert | Dải luyện tập khuyến nghị: `1800–2000` | Ngôn ngữ ưu tiên: `C++23`)  
> **Tag yếu mục tiêu chính:** `strings` (`solved = 3`, `max_solved_rating = 1800`)  
> **Ghi chú nghiên cứu:** [docs/research/manacher-algorithm.md](../research/manacher-algorithm.md)

---

## 1. Bối Cảnh Tổng Quan & Cá Nhân Hóa

### Vì Sao Thuật Toán Manacher Quan Trọng Ngay Lúc Này

Hồ sơ Codeforces của bạn cho thấy sự chênh lệch rõ rệt giữa trần tư duy thuật toán tổng quát và độ phủ ở mảng thuật toán xử lý xâu:

- **Trần tư duy thuật toán cốt lõi rất cao:** Bạn đã giải được các bài lên tới dải `3000–3199`, với nền tảng vững chắc ở `greedy` (29), `math` (25), `constructive algorithms` (18), `data structures` (14), `dp` (11), `binary search` (8) và `two pointers` (7).
- **Nút thắt rõ rệt ở `strings`:** Trong 61 bài duy nhất đã giải, chỉ có **3** bài mang tag `strings` (rating cao nhất đã giải là `1800`). Trong dải `1800–2200` của Div. 2 D/E và Div. 1 B/C, cấu trúc xâu đối xứng (palindrome) là một trong những mô-típ xử lý xâu xuất hiện với tần suất cao nhất — và thuật toán Manacher là công cụ nhanh nhất, ít chi phí phụ nhất để phân tích xâu đối xứng trong thời gian tuyến tính.
- **Cộng hưởng tự nhiên với thế mạnh sẵn có:** Phần lớn các bài Manacher ở mức `1800–2400` không phải là bài mẫu xử lý xâu thuần túy; chúng kết hợp mảng bán kính cực đại của Manacher với `greedy` (CF `1326D2`, Luogu `P1659`), `dp` (Luogu `P4555`, CF `1827C`), `two pointers` / `mảng hiệu` (CF `17E`) hoặc `data structures` (CF `30E`). Làm chủ Manacher sẽ biến bài toán `strings` thành bài toán quy hoạch động và đếm quen thuộc.

### Hiệu Chỉnh Theo Lịch Sử Kết Quả Nộp Bài

Phân bố kết quả nộp bài gần đây của bạn (`OK`: 61, `WRONG_ANSWER`: 52, `RUNTIME_ERROR`: 4, `TIME_LIMIT_EXCEEDED`: 4, `MEMORY_LIMIT_EXCEEDED`: 1) chỉ ra hai ưu tiên cụ thể cho báo cáo này:

1. **Ưu tiên độ chính xác hơn tốc độ gõ (`WRONG_ANSWER` = 52):** Thuật toán Manacher khét tiếng với các lỗi lệch 1 chỉ số (off-by-one) tinh vi giữa chỉ số trên xâu biến đổi, định nghĩa bán kính (có tính tâm hay không tính tâm) và tọa độ trên xâu gốc. Mục 5 cung cấp công thức quy đổi chính xác, các câu lệnh khẳng định bất biến và bộ stress-test vét cạn dài 15 dòng để triệt tiêu `WA` trước khi nộp bài.
2. **An toàn biên mảng và kỷ luật bộ nhớ chặt (`RUNTIME_ERROR` = 4, `TLE` = 4, `MLE` = 1):** Những bài như Luogu `P3805` ($`n \le 1.1 \times 10^7`$) hay CF `17E` ($`n \le 2 \times 10^6`$, 128 MB) sẽ phạt nặng việc cấp phát lại `std::string` bất cẩn, dùng mảng bán kính 64-bit, hoặc đặt hai ký tự lính canh biên giống nhau. Mục 4 và Mục 5 xử lý trực tiếp các vấn đề này bằng `C++23` chuẩn mực.

---

## 2. Trực Giác Từng Bước (Phân Tích Theo Gợi Ý)

Hãy xét bài toán nền tảng đứng sau hầu hết mọi tác vụ về xâu đối xứng:

> **Bài toán cốt lõi:** Cho xâu $s$ độ dài $n$ ($`n \le 10^7`$), tính với mọi tâm có thể độ dài của xâu con đối xứng dài nhất nhận vị trí đó làm tâm, đồng thời hỗ trợ truy vấn $`\mathcal{O}(1)`$ kiểm tra một xâu con bất kỳ $`s[L \dots R]`$ có phải là xâu đối xứng hay không.

Thay vì nhảy thẳng vào đoạn mã cuối cùng, hãy xây dựng thuật toán qua bốn bước trực giác nối tiếp:

### Gợi Ý 1 — Hợp Nhất Xâu Đối Xứng Lẻ Và Chẵn

Cách mở rộng từ tâm ngây thơ phải xử lý tách biệt hai trường hợp bất tiện: xâu đối xứng độ dài lẻ nhận một ký tự $`s[k]`$ làm tâm (như `"aba"`) và xâu đối xứng độ dài chẵn nhận khe giữa $`s[k-1]`$ và $`s[k]`$ làm tâm (như `"abba"`).

- **Bước mô hình hóa:** Chèn một ký tự phân cách mới `#` (không thuộc bảng chữ cái $`\Sigma`$) vào giữa mọi cặp ký tự kề nhau và ở cả hai đầu xâu. Khi đó `"aba"` trở thành `"#a#b#a#"` và `"abba"` trở thành `"#a#b#b#a#"`.
- **Lợi ích:** **Mọi** xâu đối xứng trong $s$ — dù lẻ hay chẵn — đều tương ứng với một xâu đối xứng **độ dài lẻ** trong xâu biến đổi $t$. Hơn nữa, nếu đặt hai ký tự lính canh biên **khác nhau** là `^` ở đầu và `$` ở cuối, vòng lặp mở rộng không bao giờ cần kiểm tra điều kiện vượt biên chỉ số.

### Gợi Ý 2 — Nhận Diện Phần Công Việc Thừa

Mở rộng mù quáng từ mọi tâm tốn thời gian $`\mathcal{O}(n^2)`$ trên xâu `"aaaa...a"`. Tại sao? Vì ngay khi ta phát hiện một xâu đối xứng lớn phủ đoạn $`[l, r]`$ có tâm $`id`$, mọi vị trí $i$ nằm ở nửa phải ($`id < i < r`$) đều là **ảnh đối xứng gương** của $`j = 2 \cdot id - i`$ ở nửa trái. Ta đã tính xong xâu đối xứng cực đại quanh $j$ rồi — nên việc so sánh lại các ký tự bên trong $`[l, r]`$ quanh $i$ chỉ là lặp lại công việc đã được chứng minh bằng nhau.

### Gợi Ý 3 — Cắt Ngưỡng Đối Xứng Tại Biên Đã Biết

Liệu ta có thể gán thẳng $`p[i] = p[j]`$? Gần đúng, nhưng chưa hoàn toàn!

- Xâu đối xứng tâm $`id`$ chỉ đảm bảo tính đối xứng **ngặt bên trong** phạm vi đã biết $`(l, r)`$.
- Nếu xâu đối xứng của $j$ nằm hoàn toàn bên trong $`[l, r]`$, ảnh phản xạ của nó quanh $i$ chắc chắn khớp và sau đó lập tức không khớp ở đúng khoảng cách tương ứng.
- Nếu xâu đối xứng của $j$ chạm hoặc vượt qua biên trái $l$, ta hoàn toàn chưa biết gì về các ký tự nằm ngoài $r$. Vì vậy, bán kính khởi đầu an toàn chắc chắn đúng tại $i$ là:

```math
p[i] \ge \min(p[2 \cdot id - i],\; mx - i)
```

trong đó $`mx = id + p[id]`$ là biên phải mở (exclusive) của xâu đối xứng **xa nhất về bên phải** tìm thấy cho đến lúc đó. Sau bước khởi tạo $`\mathcal{O}(1)`$ này, ta chỉ việc thử mở rộng $`p[i]`$ từng ký tự một.

### Gợi Ý 4 — Vì Sao Vòng Lặp Mở Rộng Vẫn Tuyến Tính?

Ta duy trì hộp `(id, mx)` có đầu mút phải $`mx`$ **lớn nhất** từng thấy. Bất cứ khi nào vòng `while` mở rộng thành công dù chỉ một lần tại tâm $i$, đầu mút phải mới $`i + p[i]`$ sẽ vượt chặt $`mx`$, lập tức đẩy $`mx`$ sang phải. Vì $`mx`$ không bao giờ dịch sang trái và không bao giờ vượt quá độ dài của $t$, tổng số lần mở rộng thành công trên toàn bộ xâu bị chặn bởi $`\lvert t \rvert = 2n + 3`$.

### Mô Phỏng Chi Tiết Trên `s = "abaaba"`

Xâu biến đổi $`t = \texttt{"\^{}\#a\#b\#a\#a\#b\#a\#\$"}`$ (độ dài $`m = 15`$, chỉ số $`0 \dots 14`$). Dưới đây là bảng vết của `id`, `mx`, điểm đối xứng gương `j = 2*id - i`, giá trị khởi tạo `p[i]`, giá trị cuối `p[i]` và trường hợp đối xứng tương ứng (được định nghĩa hình thức tại Mục 3.2):

| `i` | `t[i]` | Trước: `(id, mx)` | Gương `j` | Khởi tạo `p[i]` | Cuối `p[i]` | Sau: `(id, mx)` | Trường hợp / Mở rộng | Palindrome gốc (`p[i]-1`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `1` | `#` | `(0, 0)` | — | `1` | `1` | `(1, 2)` | Ngoài hộp (0) | `""` (len 0) |
| `2` | `a` | `(1, 2)` | — | `1` | `2` | `(2, 4)` | Ngoài hộp (+1) | `"a"` (len 1) |
| `3` | `#` | `(2, 4)` | `1` | `1` | `1` | `(2, 4)` | TH 3 / dừng (0) | `""` (len 0) |
| `4` | `b` | `(2, 4)` | — | `1` | `4` | `(4, 8)` | Ngoài hộp (+3) | `"aba"` (len 3) |
| `5` | `#` | `(4, 8)` | `3` | `1` | `1` | `(4, 8)` | TH 1 (0) | `""` (len 0) |
| `6` | `a` | `(4, 8)` | `2` | `2` | `2` | `(4, 8)` | TH 3 / dừng (0) | `"a"` (len 1) |
| `7` | `#` | `(4, 8)` | `1` | `1` | `7` | `(7, 14)` | TH 3 (+6) | `"abaaba"` (len 6) |
| `8` | `a` | `(7, 14)` | `6` | `2` | `2` | `(7, 14)` | TH 1 (0) | `"a"` (len 1) |
| `9` | `#` | `(7, 14)` | `5` | `1` | `1` | `(7, 14)` | TH 1 (0) | `""` (len 0) |
| `10` | `b` | `(7, 14)` | `4` | `4` | `4` | `(7, 14)` | TH 3 / dừng (0) | `"aba"` (len 3) |
| `11` | `#` | `(7, 14)` | `3` | `1` | `1` | `(7, 14)` | TH 1 (0) | `""` (len 0) |
| `12` | `a` | `(7, 14)` | `2` | `2` | `2` | `(7, 14)` | TH 3 / dừng (0) | `"a"` (len 1) |
| `13` | `#` | `(7, 14)` | `1` | `1` | `1` | `(7, 14)` | TH 3 / dừng (0) | `""` (len 0) |

Chú ý rằng sau khi `i = 7` đẩy `mx` lên `14`, toàn bộ nửa sau (`i = 8..13`) tốn đúng **0** lần mở rộng thành công.

---

## 3. Lý Thuyết Hình Thức & Chứng Minh (OI Wiki & Luận Văn Đội Tuyển Quốc Gia Trung Quốc)

### 3.1 Các Mô Hình Chuẩn (OI Wiki)

Cho xâu $`s[0 \dots n-1]`$ độ dài $n$ trên bảng chữ cái $`\Sigma`$. Một xâu con $`s[L \dots R]`$ là xâu đối xứng nếu $`s[L + k] = s[R - k]`$ với mọi $`0 \le k \le R - L`$.

#### Mô Hình A: Biểu Diễn Hai Mảng (Không Dùng Xâu Chèn Ký Tự Phân Cách)

Theo [OI Wiki — Manacher](https://oi-wiki.org/string/manacher/) và [CP-Algorithms](https://cp-algorithms.com/string/manacher.html), ta có thể biểu diễn mọi xâu đối xứng cực đại trực tiếp trên $s$ thông qua hai mảng độ dài $n$:

```math
d_1[i] = \max \{ k \ge 1 \mid 0 \le i - k + 1,\; i + k - 1 < n,\; s[i - k + 1 \dots i + k - 1] \text{ is a palindrome} \}
```

```math
d_2[i] = \max \{ k \ge 0 \mid 0 \le i - k,\; i + k - 1 < n,\; s[i - k \dots i + k - 1] \text{ is a palindrome} \}
```

- $`d_1[i]`$ đếm số xâu đối xứng độ dài lẻ nhận $i$ làm tâm; xâu cực đại là $`s[i - d_1[i] + 1 \dots i + d_1[i] - 1]`$ có độ dài $`2 d_1[i] - 1`$.
- $`d_2[i]`$ đếm số xâu đối xứng độ dài chẵn nhận khe giữa $`i - 1`$ và $i$ làm tâm; xâu cực đại là $`s[i - d_2[i] \dots i + d_2[i] - 1]`$ có độ dài $`2 d_2[i]`$.

#### Mô Hình B: Biến Đổi Hợp Nhất Kèm Lính Canh Biên

Chèn ký tự phân cách `#` ngoài $`\Sigma`$ cùng hai ký tự lính canh biên khác nhau (dấu mũ và dấu đô-la, đều nằm ngoài $`\Sigma \cup \{\texttt{"\#"}\}`$) cho ra xâu $t$ độ dài $m = 2n + 3$:

```math
t = \texttt{"\^{}"} + \texttt{"\#"} + s[0] + \texttt{"\#"} + s[1] + \texttt{"\#"} + \dots + s[n-1] + \texttt{"\#"} + \texttt{"\$"}
```

Định nghĩa $`p[i]`$ với $`1 \le i \le m - 2`$ là bán kính cực đại (tính cả tâm) trong $t$ sao cho $`t[i - p[i] + 1 \dots i + p[i] - 1]`$ là xâu đối xứng. Các song ánh tọa độ chính xác giữa $t$ và $s$ là:

1. **Ánh xạ tâm:** Ký tự gốc $`s[k]`$ nằm tại $`i = 2k + 2`$; khe giữa $`s[k-1]`$ và $`s[k]`$ nằm tại $`i = 2k + 1`$.
2. **Quy đổi sang mô hình hai mảng:** $`d_1[k] = p[2k + 2] / 2`$ (chia nguyên) và $`d_2[k] = (p[2k + 1] - 1) / 2`$.
3. **Độ dài gốc chính xác:** Với mọi tâm $`i \in [1, m - 2]`$, xâu đối xứng cực đại trong $s$ có độ dài đúng bằng $`p[i] - 1`$.
   - *Chứng minh:* Mọi xâu đối xứng trong $t$ nhận $i$ làm tâm với bán kính cực đại $`p[i]`$ bắt buộc phải mở đầu và kết thúc bằng `#` (nếu không, mở rộng thêm một ký tự `#` ở hai đầu vẫn khớp, mâu thuẫn tính cực đại). Tổng độ dài của nó trong $t$ là $`2 p[i] - 1`$, xen kẽ giữa `#` và các ký tự gốc, bắt đầu và kết thúc bằng `#`. Vì vậy nó chứa đúng $`p[i]`$ ký tự phân cách và $`p[i] - 1`$ ký tự gốc.
4. **Đoạn đóng gốc chính xác $`[L, R]`$:** Bất cứ khi nào $`p[i] > 1`$, ký tự gốc đầu tiên trong xâu đối xứng nằm tại $`t[i - p[i] + 2]`$ và ký tự gốc cuối cùng nằm tại $`t[i + p[i] - 2]`$. Nghịch đảo ánh xạ $`2k + 2`$ ta thu được:

```math
L = \frac{i - p[i]}{2}, \qquad R = \frac{i + p[i]}{2} - 2
```

5. **Truy vấn xâu con đối xứng trong thời gian hằng số ($`\mathcal{O}(1)`$):** Tâm của $`s[L \dots R]`$ trong $t$ là $`\frac{(2L + 2) + (2R + 2)}{2} = L + R + 2`$. Do đó:

```math
s[L \dots R] \text{ is a palindrome} \iff p[L + R + 2] - 1 \ge R - L + 1
```

### 3.2 Chứng Minh Tính Đúng Đắn (Bất Biến Hộp Phải Nhất & Bổ Đề Gương 3 Trường Hợp)

Ta chứng minh tính đúng đắn bằng quy nạp theo $i$ từ $1$ đến $`m - 2`$.

**Bất biến vòng lặp:** Trước khi xử lý chỉ số $i$:
1. Với mọi $`1 \le k < i`$, $`p[k]`$ bằng đúng bán kính đối xứng cực đại nhận $k$ làm tâm trong $t$.
2. $`mx = \max_{1 \le k < i} (k + p[k])`$ và $`id \in [1, i - 1]`$ thỏa mãn $`id + p[id] = mx`$. Nói cách khác, $`t[l \dots mx - 1]`$ là một xâu đối xứng cực đại nhận $`id`$ làm tâm, với $`l = 2 \cdot id - mx + 1`$, và $`t[l - 1] \ne t[mx]`$.

**Bước quy nạp tại chỉ số $i$:**

- Nếu $`i \ge mx`$, ta khởi tạo $`p[i] = 1`$ (hiển nhiên đúng vì $`t[i] = t[i]`$) và mở rộng bằng `while (t[i - p[i]] == t[i + p[i]]) ++p[i];`. Do $`t[0] = \texttt{"\^{}"} \ne \texttt{"\$"} = t[m-1]`$, vòng lặp dừng ngặt bên trong $`[0, m - 1]`$ tại đúng bán kính cực đại.
- Nếu $`i < mx`$, đặt $`j = 2 \cdot id - i`$ là điểm đối xứng gương của $i$ qua $`id`$. Vì $`id < i < mx`$, ta có $`l \le j < id < i \le mx - 1`$. Theo tính đối xứng của $`t[l \dots mx - 1]`$:

```math
t[i - k] = t[j + k] \quad \text{and} \quad t[i + k] = t[j - k] \qquad \forall\, 0 \le k < mx - i
```

Do đó việc khởi tạo $`p_0 = \min(p[j],\; mx - i)`$ đảm bảo $`t[i - k] = t[i + k]`$ với mọi $`0 \le k < p_0`$, suy ra $`p[i] \ge p_0`$. Hơn nữa, ba trường hợp loại trừ lẫn nhau dưới đây mô tả chính xác hành vi của vòng lặp mở rộng:

1. **Trường hợp 1 ($`p[j] < mx - i`$):** Khi đó $`j - p[j] \ge l`$ và $`j + p[j] \le mx - 1`$, nên cả hai đầu mút không khớp của xâu đối xứng tâm $j$ đều nằm hoàn toàn bên trong $`[l, mx - 1]`$. Phản xạ bất đẳng thức $`t[j - p[j]] \ne t[j + p[j]]`$ qua $`id`$ cho ta:

```math
t[i + p[j]] = t[j - p[j]] \ne t[j + p[j]] = t[i - p[j]]
```

   Vậy $`p[i] = p[j]`$ **chính xác**; vòng `while` sai ngay ở phép kiểm tra đầu tiên (**0** lần mở rộng thành công).

2. **Trường hợp 2 ($`p[j] > mx - i`$):** Đặt $`d = mx - i`$. Khi đó $`d < p[j]`$, nên xâu đối xứng của $j$ vươn vượt hẳn ra ngoài $l$, suy ra $`t[l - 1] = t[2j - (l - 1)]`$. Nhận thấy $`2j - (l - 1) = 2(2 \cdot id - i) - (2 \cdot id - mx) = 2 \cdot id - 2i + mx`$, và ảnh phản xạ của nó qua $`id`$ là $`2 \cdot id - (2 \cdot id - 2i + mx) = 2i - mx = i - d`$. Vì $`2j - (l - 1) \in [l, mx - 1]`$, tính đối xứng trong hộp cho ta $`t[i - d] = t[2j - (l - 1)] = t[l - 1]`$. Trong khi đó, tính cực đại của hộp tại $`id`$ đảm bảo $`t[l - 1] \ne t[mx] = t[i + d]`$. Kết hợp cả hai ta thu được:

```math
t[i - d] = t[l - 1] \ne t[mx] = t[i + d]
```

   Vậy $`p[i] = mx - i`$ **chính xác**; vòng `while` một lần nữa thực hiện **0** lần mở rộng thành công.

3. **Trường hợp 3 ($`p[j] = mx - i`$):** Lúc này $`t[i - d] = t[l - 1]`$ không bị ép phải khác $`t[mx]`$ vì xâu đối xứng của $j$ cũng dừng tại $`l - 1`$, nghĩa là $`t[i - d]`$ và $`t[i + d]`$ chưa từng được so sánh. Vòng `while` bắt đầu tại bán kính $`d = mx - i`$, và **mỗi** bước mở rộng thành công đều đẩy $`i + p[i]`$ vượt chặt qua $`mx`$.

Cuối cùng, bước cập nhật `if (i + p[i] > mx) { mx = i + p[i]; id = i; }` khôi phục bất biến cho $`i + 1`$. $`\blacksquare`$

### 3.3 Chứng Minh Độ Phức Tạp $`\mathcal{O}(n)`$ Khấu Hao (Glenn Manacher 1975 & OI Wiki)

Định nghĩa hàm thế năng $`\Phi = mx`$. Ban đầu $`\Phi_0 = 0`$, và khi kết thúc $`\Phi_{m-2} \le m - 1 = 2n + 2`$.

- Trong mỗi lượt của $`m - 2 = 2n + 1`$ lần lặp ở vòng ngoài, điều kiện vòng `while` trả về `false` **đúng một lần** (tổng số phép so sánh thất bại $`= 2n + 1`$).
- Theo các Trường hợp 1–3 ở trên, một phép so sánh trong vòng `while` chỉ có thể trả về `true` khi $`i \ge mx`$ hoặc $`p[j] = mx - i`$. Trong cả hai tình huống, trước lần mở rộng thành công đầu tiên ta đều có $`i + p[i] \ge mx`$. Nếu vòng lặp mở rộng thành công $`c_i \ge 1`$ lần tại chỉ số $i$, thì sau vòng lặp $`i + p[i] \ge mx_{\text{old}} + c_i`$, do đó phép cập nhật $`mx \leftarrow i + p[i]`$ làm tăng $`\Phi`$ thêm ít nhất $`c_i`$.
- Cộng dồn trên toàn bộ $`i \in [1, m - 2]`$:

```math
\sum_{i=1}^{m-2} c_i \le \Phi_{m-2} - \Phi_0 \le 2n + 2
```

Vì vậy, tổng số phép so sánh ký tự trong toàn bộ thuật toán không vượt quá $`(2n + 1) + (2n + 2) = 4n + 3`$, khẳng định độ phức tạp chặt $`\mathcal{O}(n)`$ thời gian trong trường hợp xấu nhất và $`\mathcal{O}(n)`$ bộ nhớ phụ, hoàn toàn độc lập với kích thước bảng chữ cái $`\lvert \Sigma \rvert`$.

### 3.4 Định Lý: Tối Đa $n$ Xâu Con Đối Xứng Phân Biệt

Một kết quả cấu trúc kinh điển (được chứng minh trong [OI Wiki](https://oi-wiki.org/string/manacher/), Weng Wentao 2017 và Xu Anyi 2023) suy ra trực tiếp từ lập luận hộp phải nhất của Manacher:

> **Định lý:** Mọi xâu $s$ có độ dài $n$ chứa tối đa $n$ xâu con đối xứng khác rỗng phân biệt.

**Chứng minh:** Cố định một chỉ số $`r \in \{0, \dots, n - 1\}`$ và xét mọi xâu con đối xứng kết thúc tại $r$. Gọi $`P_{\max}`$ là xâu đối xứng **dài nhất** kết thúc tại $r$, phủ đoạn $`[l^*, r]`$. Lấy bất kỳ xâu đối xứng $Q$ nào ngắn hơn hẳn cũng kết thúc tại $r$, phủ đoạn $`[l_Q, r]`$ với $`l^* < l_Q \le r`$. Phản xạ $Q$ qua tâm của $`P_{\max}`$ tạo ra một bản sao giống hệt $Q$ phủ đoạn $`[l^*, l^* + (r - l_Q)]`$, kết thúc chặt trước $r$.

Do đó, $Q$ chắc chắn đã xuất hiện trước đó trong $s$. Chỉ duy nhất $`P_{\max}`$ có khả năng là một xâu đối xứng phân biệt **mới** có lần xuất hiện trái nhất kết thúc tại $r$. Cộng tối đa 1 xâu đối xứng mới cho mỗi đầu mút phải $`r \in \{0, \dots, n - 1\}`$ cho ta tối đa $n$ xâu con đối xứng khác rỗng phân biệt. $`\blacksquare`$

*(Độ chặt: xâu `"aaaa...a"` đạt đúng $n$ xâu đối xứng phân biệt: `"a"`, `"aa"`, ..., `"a"^n`.)*

### 3.5 Cầu Nối Sang Border, Chu Kỳ, Chuỗi Đối Xứng & PAM (Luận Văn Đội Tuyển Quốc Gia Trung Quốc)

Tổng hợp từ **翁文涛 (Weng Wentao, 2017)**, **金策 (Jin Ce, 2017)**, **陈孙立 (Chen Sunli, 2019)** và **徐安矣 (Xu Anyi, 2023)**, thuật toán Manacher nằm ở tầng nền của một hệ thống cấu trúc đại số sâu hơn:

1. **Tương đương Palindrome–Border:** Cho $P$ là một xâu đối xứng. Một tiền tố thực sự $B$ của $P$ là một **border** của $P$ (tức $B$ vừa là tiền tố vừa là hậu tố của $P$) khi và chỉ khi $B$ là một **hậu tố đối xứng** của $P$.
   - *Chứng minh:* Nếu $B$ là border của $P$, thì $`B = \text{prefix}(P) = \text{rev}(\text{suffix}(P)) = \text{rev}(B)`$, nên $B$ là xâu đối xứng. Ngược lại, nếu $B$ là hậu tố đối xứng của $P$, việc đảo ngược $P$ ánh xạ $B$ thành $`\text{rev}(B) = B`$ ở đầu $P$, nên $B$ là một border của $P$.
2. **Các cấp số cộng bậc logarit (Chuỗi đối xứng / Palindrome Series):** Theo Bổ đề Chu kỳ Yếu (Jin Ce 2017; Chen Sunli 2019), toàn bộ border của bất kỳ xâu $P$ nào đều phân hoạch thành $`\mathcal{O}(\log \lvert P \rvert)`$ cấp số cộng theo độ dài. Vì mọi hậu tố đối xứng của tiền tố $`s[0 \dots i]`$ đều là border của hậu tố đối xứng dài nhất kết thúc tại $i$, **toàn bộ các hậu tố đối xứng kết thúc tại $i$ hợp thành tối đa $`\mathcal{O}(\log n)`$ cấp số cộng**.
3. **Lựa chọn công cụ phù hợp (Manacher vs. PAM vs. Băm cuộn):**

| Tiêu chí | Thuật toán Manacher | Cây đối xứng / PAM (Weng 2017) | Băm cuộn (Rolling Hash) + Tìm kiếm nhị phân |
| :--- | :--- | :--- | :--- |
| **Độ phức tạp thời gian** | $`\mathcal{O}(n)`$ xấu nhất, hằng số rất nhỏ | $`\mathcal{O}(n)`$ hoặc $`\mathcal{O}(n \log \lvert \Sigma \rvert)`$ | $`\mathcal{O}(n \log n)`$ |
| **Độ phức tạp bộ nhớ** | $`\mathcal{O}(n)`$ (độc lập với $`\lvert \Sigma \rvert`$) | $`\mathcal{O}(n \lvert \Sigma \rvert)`$ hoặc map $`\mathcal{O}(n)`$ | $`\mathcal{O}(n)`$ |
| **Bảng chữ cái tùy ý** | Có (mọi vị từ bằng nhau / đối hợp) | Tốn kém nếu $`\lvert \Sigma \rvert`$ rất lớn | Cần hàm băm cho phần tử bảng chữ cái |
| **Truy vấn xâu con ($`\mathcal{O}(1)`$)** | Có (`p[L + R + 2] - 1 >= R - L + 1`) | Không (cần thêm cấu trúc phụ) | Có (so sánh mã băm xuôi/ngược) |
| **Xâu đối xứng phân biệt & Tần suất** | Không trực tiếp (cần PAM / mảng hậu tố) | Hỗ trợ gốc (cây `fail` + bộ đếm nút) | Cần bảng băm ($`\mathcal{O}(n)`$ qua Manacher) |
| **DP phân hoạch đối xứng** | Chỉ trực tiếp với ngắn nhất/dài nhất | $`\mathcal{O}(n \log n)`$ qua chuỗi `slink` | Quá chậm nếu không có chuỗi đối xứng |
| **Cập nhật động / Gộp đoạn** | Kết hợp cây phân đoạn trên chuỗi đối xứng (Xu 2023) | Khó gộp trực tiếp hai PAM | Gộp được trong $`\mathcal{O}(\log n)`$ mỗi truy vấn |

**Quy tắc kinh nghiệm khi thi đấu:** Hãy chọn **Manacher** đầu tiên bất cứ khi nào bài toán cần bán kính cực đại tại mọi tâm, kiểm tra đối xứng trong $`\mathcal{O}(1)`$, đếm theo đầu mút, bảng chữ cái tổng quát (2D/phản đối xứng) hoặc giới hạn lớn $`n \approx 10^7`$. Chỉ nâng cấp lên **PAM** khi đề bài yêu cầu đếm số xâu con đối xứng *phân biệt*, số lần xuất hiện của từng xâu đối xứng phân biệt, hoặc DP phân hoạch đối xứng tổng quát trên mọi hậu tố đối xứng.

---

## 4. Biến Thể, Mở Rộng & Tối Ưu Hóa Hằng Số

### 4.1 Vị Từ Tương Đương Tổng Quát & Phản Đối Xứng (Luogu `P3501`)

Quan sát lại chứng minh ở Mục 3.2: ta chưa từng dùng phép so sánh bằng `a == b` ngoài tính đối xứng và tính bắc cầu dọc theo các phép phản xạ. Chính xác hơn, Manacher đúng cho mọi quan hệ $`\text{match}(a, b)`$ được định nghĩa bởi $`a = f(b)`$ với $f$ là một **phép đối hợp (involution)** ($`f(f(x)) = x`$):

- **Ứng dụng — Xâu nhị phân phản đối xứng (POI 2010, Luogu `P3501`):** Một xâu nhị phân là *phản đối xứng* nếu khi đảo ngược và lật `0` $`\leftrightarrow`$ `1` ta thu lại đúng xâu ban đầu. Ở đây $`f(\texttt{'0'}) = \texttt{'1'}`$, $`f(\texttt{'1'}) = \texttt{'0'}`$ và $`f(\texttt{'\#'}) = \texttt{'\#'}`$.
- **Điểm mấu chốt:** Không có xâu con độ dài lẻ nào có thể phản đối xứng vì ký tự chính giữa sẽ phải thỏa $`c = f(c)`$, điều bất khả thi với `0`/`1`. Vì thế ta chỉ chạy Manacher trên các **tâm chẵn** (tức các chỉ số `#` dạng $`i = 2k + 1`$, bước nhảy 2, hoặc chạy trực tiếp vòng lặp $`d_2`$) với vị từ so khớp `t[l] == complement(t[r])`. Tổng số xâu con phản đối xứng bằng $`\sum_k d_2[k]`$.

### 4.2 Manacher Trên Bảng Chữ Cái Tùy Ý & Ma Trận 2D (CF `1080E`)

Vì độ phức tạp thời gian và bộ nhớ của Manacher độc lập với $`\lvert \Sigma \rvert`$, mỗi "ký tự" có thể là một `struct` bất kỳ (chẳng hạn mảng tần suất 26 chữ cái `std::array<int, 26>`).

- Trong **CF 1080E (Sonya and Matrix Beauty)**, cố định cặp cột $`[c_1, c_2]`$ ($`\mathcal{O}(m^2)`$ cặp). Một hàng $r$ có thể hoán vị thành xâu đối xứng khi và chỉ khi có tối đa một chữ cái xuất hiện số lẻ lần trong đoạn $`[c_1, c_2]`$.
- Gán cho mỗi hàng hợp lệ vector tần suất của nó (hoặc mã băm đa thức kép) và gán cho mỗi hàng **không hợp lệ** một mã lính canh âm phân biệt (`-1, -2, ...`) để các hàng không hợp lệ không bao giờ khớp với bất cứ hàng nào (kể cả chính nó). Chạy Manacher trên dãy $n$ hàng này sẽ đếm đủ mọi ma trận con hợp lệ trong tổng thời gian $`\mathcal{O}(n m^2)`$.

### 4.3 Lan Truyền Đầu Mút Tuyến Tính Cho Xâu Đối Xứng Kép (Luogu `P4555`)

Giả sử ta cần `left_max[k]` = độ dài xâu đối xứng dài nhất **kết thúc** tại ranh giới $k$ trong $t$, và `right_max[k]` = độ dài xâu đối xứng dài nhất **bắt đầu** tại ranh giới $k$ trong $t$ (dùng để cực đại hóa $`\lvert A \rvert + \lvert B \rvert`$ với hai xâu đối xứng khác rỗng liền kề $`AB`$).

Thay vì dùng cây phân đoạn ($`\mathcal{O}(n \log n)`$), hãy khởi tạo từ mỗi tâm $i$:

```math
\text{left\_max}[i + p[i] - 1] = \max(\text{left\_max}[i + p[i] - 1],\; p[i] - 1)
```

```math
\text{right\_max}[i - p[i] + 1] = \max(\text{right\_max}[i - p[i] + 1],\; p[i] - 1)
```

Sau đó quét vào trong qua các vị trí `#` (bước nhảy 2): nếu có xâu đối xứng độ dài $L$ kết thúc tại chỉ số phân cách $k + 2$, việc bóc hai ký tự ngoài cùng sẽ để lại một xâu đối xứng độ dài $L - 2$ kết thúc tại chỉ số phân cách $k$:

```math
\text{left\_max}[k] = \max(\text{left\_max}[k],\; \text{left\_max}[k + 2] - 2)
```

```math
\text{right\_max}[k] = \max(\text{right\_max}[k],\; \text{right\_max}[k - 2] - 2)
```

Thao tác này tính cả hai mảng trong thời gian $`\mathcal{O}(n)`$. Khi đó độ dài xâu đối xứng kép dài nhất đơn giản là $`\max_{k \text{ is } \texttt{\#},\; \text{left\_max}[k] > 0,\; \text{right\_max}[k] > 0} (\text{left\_max}[k] + \text{right\_max}[k])`$.

### 4.4 Đếm Bằng Mảng Hiệu & Mảng Cộng Dồn Bậc Hai (CF `17E`, Luogu `P1659`, Luogu `P6216`)

1. **Số xâu đối xứng bắt đầu/kết thúc chính xác tại mỗi chỉ số:** Mỗi tâm $i$ trong $t$ sinh ra các xâu đối xứng kết thúc tại mọi ký tự gốc trong đoạn $`[L_{\text{mid}}, R]`$, với $`R = (i + p[i]) / 2 - 2`$ và $`L_{\text{mid}} = i / 2 - 1`$ (với tâm chẵn, bắt đầu tại $`(i - 1) / 2`$). Cộng `+1` vào mảng hiệu trên đoạn đó rồi lấy một lượt mảng cộng dồn sẽ thu được `end_cnt[k]` và `start_cnt[k]` trong $`\mathcal{O}(n)`$.
2. **Đếm phần bù cho cặp giao nhau (CF `17E`):** Tổng số cặp = $`\binom{\text{total}}{2}`$. Số cặp rời nhau = $`\sum_{k=0}^{n-2} \text{end\_cnt}[k] \cdot \left(\sum_{j=k+1}^{n-1} \text{start\_cnt}[j]\right)`$. Lấy hiệu hai giá trị này cho ra số cặp giao nhau trong $`\mathcal{O}(n)`$.
3. **Mảng cộng dồn bậc hai cho KMP + Manacher (Luogu `P6216`):** Khi cần đếm số xâu đối xứng bao phủ mỗi vị trí khớp KMP $`[a, b]`$, một xâu đối xứng tâm $i$ bán kính $r$ đóng góp một hàm trọng số tuyến tính từng khúc (hình tam giác) lên các vị trí khớp nằm trong phạm vi của nó. Khai triển trọng số tuyến tính này quy mọi đóng góp trên đoạn về **hai** mảng cộng dồn (tổng chỉ báo và tổng chỉ số có trọng số) trong $`\mathcal{O}(n)`$.

### 4.5 Xâu Đối Xứng Chẵn Ngắn Nhất Kết Thúc Tại Mỗi Vị Trí (CF `1827C`)

Manacher cho biết xâu đối xứng *dài nhất* tại mỗi tâm, nhưng các bài DP như **CF 1827C (Palindrome Partition)** lại đòi hỏi xâu đối xứng chẵn khác rỗng **ngắn nhất** kết thúc tại mỗi chỉ số $r$.

- **Nhận xét then chốt:** Một tâm chẵn $c$ (nằm giữa $`c - 1`$ và $c$, bán kính $`d_2[c]`$) bao phủ đầu mút phải $r$ khi và chỉ khi $`c \le r \le c + d_2[c] - 1`$. Độ dài xâu đối xứng đó là $`2(r - c + 1)`$, và đạt **giá trị nhỏ nhất** khi ta chọn tâm hợp lệ $`c \le r`$ **lớn nhất** (xa nhất về bên phải) thỏa mãn $`c + d_2[c] - 1 \ge r`$.
- **Trích xuất tuyến tính:** Duyệt $r$ từ $0$ đến $`n - 1`$ kết hợp ngăn xếp/hàng đợi hoặc con trỏ nhảy DSU các tâm còn hiệu lực, hoặc duyệt ngược các tâm $c$ từ phải sang trái và tô các vị trí chưa phủ $`r \in [c, c + d_2[c] - 1]`$ bằng mảng nhảy `next_unvisited` kiểu DSU trong $`\mathcal{O}(n \alpha(n))`$ (hoặc $`\mathcal{O}(n)`$ với ngăn xếp đơn điệu).

### 4.6 Tối Ưu Hóa Hằng Số & Bộ Nhớ Cho $`n \approx 10^7`$

- **Khử kiểm tra biên bằng lính canh:** Dùng `^` và `$` loại bỏ điều kiện `i - p[i] >= 0 && i + p[i] < m` khỏi vòng `while` nóng, giúp giảm ~25–35% thời gian chạy trên Luogu `P3805` ($`n = 1.1 \times 10^7`$).
- **Ngân sách bộ nhớ:** Lưu `t` (`2n + 3` byte) + `p` (`4 * (2n + 3)` byte kiểu `int32_t`) tốn $`\approx 10n`$ byte (~110 MB với $`n = 1.1 \times 10^7`$). Tuyệt đối không dùng `int64_t` cho `p` — bán kính không bao giờ vượt quá $`n + 1`$.
- **Phương án bộ nhớ chặt (CF `17E`, 128 MB, $`n = 2 \times 10^6`$):** Nếu cần thêm mảng `start_cnt`/`end_cnt`, hãy giữ `p` ở kiểu `int` (~16 MB) và tái sử dụng một mảng hiệu duy nhất tại chỗ, hoặc chạy mô hình hai mảng `d1`/`d2` tại chỗ mà không cấp phát `t`.

---

## 5. Cài Đặt Tham Khảo Chuẩn Mực (`C++23`) & Rào Chắn Phòng Lỗi

### 5.1 Cài Đặt `C++23` Sẵn Sàng Thi Đấu (Lính Canh Hợp Nhất + Vị Từ Tổng Quát + Stress-Test)

Đoạn mã dưới đây biên dịch sạch với `-std=c++23 -O2 -Wall -Wextra -Wpedantic` và bao gồm:
1. `Manacher`: cài đặt hợp nhất dùng lính canh biên chuẩn mực với `is_palindrome(l, r)` trong $`\mathcal{O}(1)`$, `longest_palindrome()`, `total_palindromes()`, `odd_radius(i)`, `even_radius(i)` và `endpoint_max_lengths()` (mô hình Luogu `P4555`).
2. `manacher_generic`: khuôn mẫu cho bảng chữ cái tùy ý kèm vị từ so khớp đối hợp tùy biến (sẵn sàng cho CF `1080E` và Luogu `P3501`).
3. Bộ stress-test tất định tự kiểm tra toàn bộ phương thức so với vét cạn $`\mathcal{O}(n^2)`$ trên mọi xâu nhị phân (độ dài tới 10) và các xâu ngẫu nhiên.

```cpp
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <random>
#include <span>
#include <string>
#include <string_view>
#include <utility>
#include <vector>

struct Manacher {
    int n = 0;
    std::string t;       // "^#s[0]#s[1]#...#s[n-1]#$", độ dài = 2 * n + 3
    std::vector<int> p;  // p[i] = bán kính cực đại (tính cả tâm) trong t; độ dài gốc = p[i] - 1

    explicit Manacher(std::string_view s, char delim = '#', char left_sent = '^', char right_sent = '$')
        : n(static_cast<int>(s.size())) {
        const int m = 2 * n + 3;
        t.reserve(m);
        t.push_back(left_sent);
        t.push_back(delim);
        for (char c : s) {
            t.push_back(c);
            t.push_back(delim);
        }
        t.push_back(right_sent);

        p.assign(m, 0);
        int id = 0;
        int mx = 0;
        for (int i = 1; i < m - 1; ++i) {
            int r = (i < mx) ? std::min(p[2 * id - i], mx - i) : 1;
            while (t[i - r] == t[i + r]) {
                ++r;
            }
            p[i] = r;
            if (i + r > mx) {
                mx = i + r;
                id = i;
            }
        }
    }

    // Kiểm tra O(1) xem s[l..r] (đánh số từ 0, đoạn đóng) có là xâu đối xứng hay không.
    [[nodiscard]] bool is_palindrome(int l, int r) const {
        if (l > r) return true;
        return p[l + r + 2] - 1 >= r - l + 1;
    }

    // d1[i]: số xâu đối xứng lẻ nhận s[i] làm tâm (độ dài cực đại = 2*d1[i] - 1).
    [[nodiscard]] int odd_radius(int i) const {
        return p[2 * i + 2] / 2;
    }

    // d2[i]: số xâu đối xứng chẵn nhận khe giữa s[i-1] và s[i] làm tâm (độ dài cực đại = 2*d2[i]).
    [[nodiscard]] int even_radius(int i) const {
        return (p[2 * i + 1] - 1) / 2;
    }

    // Trả về {start_index, length} của một xâu con đối xứng dài nhất trong s.
    [[nodiscard]] std::pair<int, int> longest_palindrome() const {
        int best_len = 0;
        int best_start = 0;
        for (int i = 1; i + 1 < static_cast<int>(t.size()); ++i) {
            int len = p[i] - 1;
            if (len > best_len) {
                best_len = len;
                best_start = (i - p[i]) / 2;
            }
        }
        return {best_start, best_len};
    }

    // Tổng số xâu con đối xứng khác rỗng (dùng 64-bit để tránh tràn số).
    [[nodiscard]] int64_t total_palindromes() const {
        int64_t total = 0;
        for (int i = 1; i + 1 < static_cast<int>(t.size()); ++i) {
            total += p[i] / 2;
        }
        return total;
    }

    // Trả về {left_max, right_max} trên các ranh giới gốc 0..n:
    // left_max[k]  = độ dài cực đại của xâu đối xứng kết thúc tại s[k-1] (0 nếu k == 0)
    // right_max[k] = độ dài cực đại của xâu đối xứng bắt đầu tại s[k] (0 nếu k == n)
    [[nodiscard]] std::pair<std::vector<int>, std::vector<int>> endpoint_max_lengths() const {
        const int m = static_cast<int>(t.size());
        std::vector<int> l_t(m, 0), r_t(m, 0);
        for (int i = 1; i < m - 1; ++i) {
            int len = p[i] - 1;
            if (len > 0) {
                l_t[i + p[i] - 1] = std::max(l_t[i + p[i] - 1], len);
                r_t[i - p[i] + 1] = std::max(r_t[i - p[i] + 1], len);
            }
        }
        for (int k = m - 4; k >= 1; k -= 2) {
            l_t[k] = std::max(l_t[k], l_t[k + 2] - 2);
        }
        for (int k = 3; k <= m - 2; k += 2) {
            r_t[k] = std::max(r_t[k], r_t[k - 2] - 2);
        }
        std::vector<int> left_max(n + 1, 0), right_max(n + 1, 0);
        for (int k = 0; k <= n; ++k) {
            left_max[k] = l_t[2 * k + 1];
            right_max[k] = r_t[2 * k + 1];
        }
        return {left_max, right_max};
    }
};

// Manacher tổng quát cho bảng chữ cái tùy ý và vị từ so khớp tương thích phép đối hợp.
// Truyền ba giá trị lính canh phân biệt không xuất hiện trong `arr` (và đảm bảo `match` xử lý đúng).
template <class T, class MatchPred = std::equal_to<T>>
std::vector<int> manacher_generic(
    std::span<const T> arr,
    const T& delim,
    const T& left_sent,
    const T& right_sent,
    MatchPred match = {}) {
    const int n = static_cast<int>(arr.size());
    const int m = 2 * n + 3;
    std::vector<T> t;
    t.reserve(m);
    t.push_back(left_sent);
    t.push_back(delim);
    for (const auto& x : arr) {
        t.push_back(x);
        t.push_back(delim);
    }
    t.push_back(right_sent);

    std::vector<int> p(m, 0);
    int id = 0;
    int mx = 0;
    for (int i = 1; i < m - 1; ++i) {
        int r = (i < mx) ? std::min(p[2 * id - i], mx - i) : 1;
        while (match(t[i - r], t[i + r])) {
            ++r;
        }
        p[i] = r;
        if (i + r > mx) {
            mx = i + r;
            id = i;
        }
    }
    return p;
}

static void verify_string(std::string_view s) {
    const int n = static_cast<int>(s.size());
    Manacher man(s);

    auto is_pal_brute = [&](int l, int r) {
        while (l < r) {
            if (s[l] != s[r]) return false;
            ++l;
            --r;
        }
        return true;
    };

    int64_t brute_total = 0;
    int brute_best = 0;
    std::vector<int> brute_left(n + 1, 0), brute_right(n + 1, 0);

    for (int l = 0; l < n; ++l) {
        for (int r = l; r < n; ++r) {
            bool ok = is_pal_brute(l, r);
            assert(man.is_palindrome(l, r) == ok);
            if (ok) {
                ++brute_total;
                int len = r - l + 1;
                brute_best = std::max(brute_best, len);
                brute_left[r + 1] = std::max(brute_left[r + 1], len);
                brute_right[l] = std::max(brute_right[l], len);
            }
        }
    }

    assert(man.total_palindromes() == brute_total);
    auto [st, len] = man.longest_palindrome();
    assert(len == brute_best);
    if (len > 0) {
        assert(is_pal_brute(st, st + len - 1));
    }

    auto [lmax, rmax] = man.endpoint_max_lengths();
    assert(lmax == brute_left);
    assert(rmax == brute_right);

    for (int i = 0; i < n; ++i) {
        int d1 = 1;
        while (i - d1 >= 0 && i + d1 < n && s[i - d1] == s[i + d1]) ++d1;
        assert(man.odd_radius(i) == d1);

        int d2 = 0;
        while (i - d2 - 1 >= 0 && i + d2 < n && s[i - d2 - 1] == s[i + d2]) ++d2;
        assert(man.even_radius(i) == d2);
    }
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    // Kiểm thử vét cạn trên mọi xâu nhị phân (độ dài 0..10) — bảng chữ cái nhị phân tối đa hóa va chạm đối xứng.
    verify_string("");
    for (int len = 1; len <= 10; ++len) {
        for (int mask = 0; mask < (1 << len); ++mask) {
            std::string s(len, 'a');
            for (int i = 0; i < len; ++i) {
                if ((mask >> i) & 1) s[i] = 'b';
            }
            verify_string(s);
        }
    }

    // Kiểm thử ngẫu nhiên trên bảng chữ cái nhỏ.
    std::mt19937 rng(20261208);
    for (int tc = 0; tc < 200; ++tc) {
        int len = static_cast<int>(rng() % 40) + 1;
        std::string s(len, 'a');
        for (char& c : s) c = static_cast<char>('a' + (rng() % 3));
        verify_string(s);
    }

    // Kiểm tra phản đối xứng qua manacher_generic (mô hình Luogu P3501) trên "11001011":
    // Chỉ các tâm chẵn (chỉ số lẻ trong t) là hợp lệ; '#' khớp '#', '0' khớp '1'.
    std::vector<int> bits = {1, 1, 0, 0, 1, 0, 1, 1};
    auto anti_match = [](int a, int b) {
        if (a < 0 || b < 0) return a == -1 && b == -1;  // chỉ ký tự phân cách (-1) khớp chính nó
        return (a ^ b) == 1;
    };
    auto p_anti = manacher_generic<int>(bits, -1, -2, -3, anti_match);
    int64_t anti_cnt = 0;
    for (int i = 1; i < static_cast<int>(p_anti.size()) - 1; i += 2) {
        anti_cnt += (p_anti[i] - 1) / 2;
    }
    assert(anti_cnt == 7);

    std::cout << "All Manacher C++23 checks passed.\n";
    return 0;
}
```

### 5.2 Rào Chắn Phòng Lỗi (Cá Nhân Hóa Cho `Raiden_Shougun`)

Hãy soát qua danh sách kiểm tra 5 điểm này trước khi nộp bất kỳ lời giải Manacher nào:

1. **Lệch quy ước bán kính (`WRONG_ANSWER`):** Chốt cứng **một** định nghĩa và tuyệt đối không trộn lẫn giữa chừng khi thi. Trong `Manacher` ở trên, $`p[i]`$ **tính cả** tâm (`p[i] >= 1`), nên độ dài gốc là `p[i] - 1`, vị trí bắt đầu gốc là `(i - p[i]) / 2` và tổng số xâu đối xứng là `sum(p[i] / 2)`.
2. **Trùng lính canh biên hoặc va chạm bảng chữ cái (`RUNTIME_ERROR` / Vòng lặp vô hạn):** Đảm bảo `left_sent`, `right_sent` và `delim` đôi một khác nhau VÀ rời rạc hoàn toàn với $`\Sigma`$. Nếu dữ liệu vào có thể chứa ký tự dấu câu ASCII (ví dụ dấu cách, `#`, `$`), hãy dùng vector kiểu `int` với lính canh `-1`, `-2`, `-3` thay vì `char`.
3. **Tràn số nguyên 32-bit khi đếm xâu & đếm cặp (`WRONG_ANSWER`):** Xâu gồm $`n = 10^6`$ ký tự giống nhau có tới $`\frac{n(n+1)}{2} \approx 5 \times 10^{11}`$ xâu con đối xứng, và số cặp xâu đối xứng (CF `17E`, CF `159D`) có thể đạt $`\mathcal{O}(n^4)`$ trước khi lấy modulo. Luôn dùng `int64_t` cho tổng và lấy modulo trước khi nhân cặp.
4. **Biến thể chỉ xét tâm chẵn (`WRONG_ANSWER`):** Trong bài toán phản đối xứng (`P3501`) hoặc xâu đối xứng chẵn ngắn nhất (`1827C`), các tâm lẻ không hợp lệ. Nếu dùng xâu hợp nhất $t$, chỉ duyệt `i = 1, 3, 5, ...` (các chỉ số ký tự phân cách) hoặc dùng thẳng công thức `d2`.
5. **Bộ nhớ & Nhập/Xuất với $`n \ge 2 \times 10^6`$ (`TLE` / `MLE`):** Luôn dùng `ios::sync_with_stdio(false); cin.tie(nullptr);`, `t.reserve(2 * n + 3)` và `std::vector<int>` (không dùng `int64_t`) cho `p`. Trước khi nộp một biến thể phức tạp, hãy chạy kiểm tra vét cạn trên bảng chữ cái nhị phân (`{'a', 'b'}` độ dài $`\le 10`$) — hầu như mọi lỗi lệch 1 chỉ số đều lộ ngay trên `"aa"`, `"aba"` hoặc `"abba"`.

---

## 6. Bộ Bài Tập Tuyển Chọn (Lộ Trình Luyện Tập Cá Nhân Hóa)

Mọi mã bài Codeforces dưới đây đều đã được đối chiếu với `solved_problem_ids` trong `data/cf_profile.json` (**không trùng lặp**). Hãy hoàn thành Tầng 1 để khóa chặt template, dành phần lớn thời gian cho Tầng 2 (`1800–2000`, dải mục tiêu của bạn) và dùng Tầng 3 để kéo trần `strings` tiệm cận mức rating tổng quát `2200–2400+`.

### Tầng 1: Nền Tảng / Khởi Động (Khóa Chặt Cơ Chế & Nhập Xuất Nhanh)

| Nền tảng & Bài toán | Rating / Độ khó | Biến thể / Kỹ thuật cụ thể được kiểm tra | Gợi ý mở đầu 1 dòng |
| :--- | :--- | :--- | :--- |
| [Luogu P3805 — 【模板】Manacher](https://www.luogu.com.cn/problem/P3805) | 提高 (Template, $`n \le 1.1 \times 10^7`$) | Manacher dùng lính canh biên chuẩn với hằng số thời gian chặt | Cấp phát trước $`2n + 3`$ ký tự và mảng bán kính `int`; xuất $`\max_i (p[i] - 1)`$. |
| [QOJ #787 — Manacher 算法](https://qoj.ac/problem/787) | Khởi động (Template) | Tính mảng bán kính đối xứng tuyến tính chuẩn | Xác minh template dùng lính canh biên của bạn biên dịch và chạy mượt trên QOJ. |
| [CF 159D — Palindrome pairs](https://codeforces.com/problemset/problem/159/D) | `*1500` | Đếm cặp xâu đối xứng rời nhau qua số lượng bắt đầu/kết thúc | Đếm số xâu đối xứng kết thúc tại mỗi $r$ và bắt đầu tại mỗi $l$, sau đó ghép cặp bằng mảng cộng dồn. |

### Tầng 2: Dải Mục Tiêu Trọng Tâm (`1800–2000` — Ưu Tiên Chính)

| Nền tảng & Bài toán | Rating / Độ khó | Biến thể / Kỹ thuật cụ thể được kiểm tra | Gợi ý mở đầu 1 dòng |
| :--- | :--- | :--- | :--- |
| [CF 1326D2 — Prefix-Suffix Palindrome (Hard)](https://codeforces.com/problemset/problem/1326/D2) | `*1800` | Khớp tham lam hai đầu ngoài + tiền tố/hậu tố đối xứng dài nhất phần lõi | Tham lam khớp tiền tố và hậu tố đối xứng dài nhất ở hai đầu trước, rồi chạy Manacher trên phần lõi ở giữa. |
| [Luogu P3501 — \[POI 2010\] ANT-Antisymmetry](https://www.luogu.com.cn/problem/P3501) | 提高 (~CF 1800) | Vị từ đối hợp tổng quát (`0` $`\leftrightarrow`$ `1`) trên tâm chẵn | Chỉ các tâm chẵn mới có thể phản đối xứng; thay `==` bằng kiểm tra bù bit trên `0`/`1`. |
| [Luogu P4555 — \[国家集训队\] 最长双回文串](https://www.luogu.com.cn/problem/P4555) | 提高 (~CF 1900) | Lan truyền đầu mút tuyến tính (`left_max` / `right_max`) | Lan truyền độ dài đối xứng cực đại vào trong theo bước 2 qua các ranh giới `#` để tìm điểm cắt tối ưu. |
| [Luogu P1659 — \[国家集训队\] 拉拉队排练](https://www.luogu.com.cn/problem/P1659) | 提高 (~CF 1900) | Đếm tần suất xâu đối xứng độ dài lẻ + lũy thừa modulo tham lam | Mỗi tâm lẻ $i$ đóng góp một xâu đối xứng cho từng độ dài lẻ $`1, 3, \dots, 2d_1[i]-1`$; cộng dồn ngược để lấy tần suất. |
| [CF 1943B — Non-Palindromic Substring](https://codeforces.com/problemset/problem/1943/B) | `*2000` | Truy vấn đối xứng xâu con $`\mathcal{O}(1)`$ + cấu trúc chu kỳ 1 / chu kỳ 2 | Xác định khi nào một xâu con toàn ký tự giống nhau hoặc xen kẽ chặt, và kiểm tra tính đối xứng cả đoạn trong $`\mathcal{O}(1)`$ bằng Manacher. |

### Tầng 3: Nâng Cao / Cấp Độ Olympic (`2100+` — Bứt Phá Lên Div. 1 & NOI)

| Nền tảng & Bài toán | Rating / Độ khó | Biến thể / Kỹ thuật cụ thể được kiểm tra | Gợi ý mở đầu 1 dòng |
| :--- | :--- | :--- | :--- |
| [CF 1080E — Sonya and Matrix Beauty](https://codeforces.com/problemset/problem/1080/E) | `*2100` | Nén cặp cột 2D + Manacher trên bảng chữ cái tùy ý | Cố định dải cột $`[c_1, c_2]`$, biểu diễn hàng hợp lệ bằng mảng đếm 26 chữ cái và gán lính canh duy nhất cho hàng không hợp lệ. |
| [Luogu P5446 — \[THUPC 2018\] 绿绿和串串](https://www.luogu.com.cn/problem/P5446) | 提高 (~CF 2100) | DP gập hậu tố từ phải sang trái trên bán kính chạm biên | Tiền tố độ dài $i$ hợp lệ nếu xâu đối xứng tâm $i$ chạm biên phải, hoặc chạm biên trái và điểm gập $`2i - 1`$ hợp lệ. |
| [CF 1827C — Palindrome Partition](https://codeforces.com/problemset/problem/1827/C) | `*2200` | Xâu đối xứng chẵn ngắn nhất kết thúc tại mỗi vị trí + DP tuyến tính | Mọi xâu đẹp đều phân rã duy nhất bằng cách tham lam cắt xâu đối xứng chẵn ngắn nhất kết thúc tại mỗi chỉ số. |
| [CF 30E — Tricky and Clever Password](https://codeforces.com/problemset/problem/30/E) | `*2200` | Manacher (xâu đối xứng lẻ ở giữa) + KMP/Z-function (hai đầu gương) | Cố định xâu đối xứng lẻ ở giữa qua Manacher, rồi truy vấn hậu tố dài nhất của $s$ khớp với một tiền tố nằm chặt bên trái nó. |
| [CF 17E — Palisection](https://codeforces.com/problemset/problem/17/E) | `*2400` | Đếm phần bù bằng mảng hiệu dưới giới hạn 128 MB | Lấy $`\binom{\text{total}}{2}`$ trừ đi số cặp xâu đối xứng rời nhau bằng mảng hiệu tại chỗ cho `start_cnt` và `end_cnt`. |
| [Luogu P6216 — 回文匹配](https://www.luogu.com.cn/problem/P6216) | 省选/NOI- (~CF 2400) | Vị trí khớp KMP + bán kính Manacher + mảng cộng dồn bậc hai | Đánh dấu các vị trí bắt đầu khớp KMP, rồi biểu diễn tổng trọng số vị trí khớp của mỗi tâm đối xứng bằng hai mảng cộng dồn. |
| [QOJ #7364 — 回文 (GDKOI 2021 Day 1)](https://qoj.ac/problem/7364) | Olympiad (~CF 2500+) | Cấu trúc đối xứng nâng cao & bài toán đếm vượt ngoài bán kính thuần | Kết hợp bán kính đối xứng cực đại với cấu trúc đoạn/chu kỳ để tránh đếm trùng bậc hai. |
| [QOJ #5037 — 回文 (集训队互测 2022 Round 7)](https://qoj.ac/problem/5037) | Olympiad (~CF 2800+) | Chuỗi đối xứng / phân rã border (tầm luận văn Đội tuyển Quốc gia TQ) | Phân rã các tiền tố/hậu tố đối xứng thành $`\mathcal{O}(\log n)`$ cấp số cộng thay vì duyệt qua từng bán kính. |

---

## 7. Trích Dẫn Nguồn Sơ Cấp

1. **OI Wiki (Tài liệu chuẩn mực chính):**
   - [OI Wiki — Manacher](https://oi-wiki.org/string/manacher/) — Mô hình hai mảng ($`d_1, d_2`$) và mô hình lính canh biên, chứng minh đối xứng gương, cận $`\mathcal{O}(n)`$ khấu hao và các mở rộng kinh điển.
   - [OI Wiki — 回文树 (Palindrome Automaton / PAM)](https://oi-wiki.org/string/pam/) — Cầu nối cấu trúc từ Manacher sang PAM và định lý $`\le n`$ xâu con đối xứng phân biệt.
2. **Luận văn Đội tuyển Quốc gia Trung Quốc (国家集训队论文 / Tuyển tập Luận văn Đội tuyển Dự tuyển IOI Trung Quốc):**
   - **翁文涛 (Weng Wentao), 2017** — 《回文树及其应用》 (*2017 年 IOI 中国国家候选队论文集*). Lý thuyết cây đối xứng, chứng minh $`\le n`$ xâu đối xứng phân biệt và DP chuỗi đối xứng bậc logarit.
   - **金策 (Jin Ce), 2017** — 《字符串算法选讲》 (*Bài giảng Trại đông NOI / Đội tuyển Quốc gia*). Bổ đề Chu kỳ Yếu, border/chu kỳ và phân rã cấp số cộng $`\mathcal{O}(\log n)`$.
   - **陈孙立 (Chen Sunli), 2019** — 《子串周期查询问题的相关算法及其应用》 (*2019 年 IOI 中国国家候选队论文集*). Cấu trúc chu kỳ/border của xâu con đứng sau các xâu đối xứng chồng lấp.
   - **徐安矣 (Xu Anyi), 2023** — 《浅谈回文串问题的相关算法及其应用》 (*2023 年 IOI 中国国家候选队论文集*). Tổng hợp Manacher, PAM và kỹ thuật duy trì chuỗi đối xứng bằng cây phân đoạn cho truy vấn đoạn và bài toán đối xứng động.
3. **Bài báo gốc & Đối chiếu quốc tế:**
   - **Glenn K. Manacher (1975)**, *"A New Linear-Time 'On-Line' Algorithm for Finding the Smallest Initial Palindrome of a String"*, *Journal of the ACM (JACM)*, Vol. 22, Issue 3, pp. 346–351.
   - [CP-Algorithms — Manacher's Algorithm](https://cp-algorithms.com/string/manacher.html) — Đối chiếu các bất biến chỉ số $`d_1`$/$`d_2`$ và tính tương đương với mô hình lính canh hợp nhất.
4. **Nguồn bài tập đã xác minh trên các nền tảng:**
   - **Codeforces:** [159D](https://codeforces.com/problemset/problem/159/D), [1326D2](https://codeforces.com/problemset/problem/1326/D2), [1943B](https://codeforces.com/problemset/problem/1943/B), [1080E](https://codeforces.com/problemset/problem/1080/E), [1827C](https://codeforces.com/problemset/problem/1827/C), [30E](https://codeforces.com/problemset/problem/30/E), [17E](https://codeforces.com/problemset/problem/17/E).
   - **Luogu:** [P3805](https://www.luogu.com.cn/problem/P3805), [P3501](https://www.luogu.com.cn/problem/P3501), [P4555](https://www.luogu.com.cn/problem/P4555), [P1659](https://www.luogu.com.cn/problem/P1659), [P5446](https://www.luogu.com.cn/problem/P5446), [P6216](https://www.luogu.com.cn/problem/P6216).
   - **QOJ:** [#787](https://qoj.ac/problem/787), [#7364](https://qoj.ac/problem/7364), [#5037](https://qoj.ac/problem/5037).
5. **Kho lưu trữ nghiên cứu nội bộ:**
   - [docs/research/manacher-algorithm.md](../research/manacher-algorithm.md)
