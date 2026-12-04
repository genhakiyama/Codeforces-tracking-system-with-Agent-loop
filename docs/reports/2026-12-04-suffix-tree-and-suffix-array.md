# Báo Cáo Thuật Toán Chuyên Sâu: Cây Hậu Tố và Mảng Hậu Tố (Suffix Tree & Suffix Array)

> **Biên soạn cho:** `Raiden_Shougun` (Codeforces Rating: 1764, Expert | Khoảng mục tiêu: 1800–2000 | Ngôn ngữ ưu tiên: `C++23`)
> **Ghi chú nghiên cứu gốc:** [suffix-tree-and-suffix-array.md](../research/suffix-tree-and-suffix-array.md)
> **Ngày:** 2026-12-04

---

## 1. Bối Cảnh Tổng Quan & Cá Nhân Hóa

### Vì sao Cây Hậu Tố và Mảng Hậu Tố quan trọng với `Raiden_Shougun`

Quỹ đạo Codeforces hiện tại của bạn cho thấy đà tăng trưởng rất nhanh qua các vòng Div. 2 và Div. 3 gần đây (`1240 -> 1395 -> 1513 -> 1613 -> 1648 -> 1764`, đạt đỉnh hạng 154 tại Round 1137). Trần năng lực giải bài của bạn đã vươn tới vùng 2400–3199 ở các chủ đề `greedy` (29 bài), `math` (25 bài), `constructive algorithms` (18 bài), `data structures` (14 bài) và `divide and conquer` (bài khó nhất đã giải: 3000).

Tuy nhiên, `data/cf_profile.md` chỉ ra một điểm nghẽn cấu trúc rõ rệt có thể cản trở sự ổn định trong **Khoảng mục tiêu cốt lõi 1800–2000** (và mục tiêu Candidate Master từ 1900+ sắp tới):

- **Chủ đề `strings` chưa được luyện đủ:** Mới có **3 bài đã giải** với mức rating cao nhất là **1800**.
- **Tính cộng hưởng với các chủ đề cốt lõi còn yếu:** `dsu` (2 bài, tối đa 1800) và `segment trees` (0 bài) cũng đang thiếu thực hành. Mảng hậu tố (Suffix Array) và Cây hậu tố (Suffix Tree) mang lại đòn bẩy đặc biệt cao vì các bài xâu nâng cao kết hợp trực tiếp chỉ mục xâu với **DSU** (gộp theo `height` giảm dần), **ngăn xếp đơn điệu / Cây Descartes**, **tìm kiếm nhị phân** (vốn đã là thế mạnh: 8 bài đã giải) và **cây phân đoạn** (cây phân đoạn bền vững và gộp cây phân đoạn).
- **Hiệu chuẩn theo ngôn ngữ và mẫu lỗi:**
  - **Ngôn ngữ ưu tiên:** `C++23 (GCC 14-64, msys2)` (115/126 lượt nộp). Toàn bộ mã nguồn mẫu bên dưới đều viết bằng `C++23` chuẩn mực, không có hành vi bất định (UB).
  - **Verdict không AC chủ đạo:** `WRONG_ANSWER` chiếm **52/126 lượt nộp (41.3%)**, vượt xa `RUNTIME_ERROR` (4), `TIME_LIMIT_EXCEEDED` (4) và `MEMORY_LIMIT_EXCEEDED` (1). Các cấu trúc hậu tố nổi tiếng dễ gặp lỗi lệch chỉ số 1 đơn vị (off-by-one), tràn số 32-bit khi cộng tổng số xâu con và xung đột ký tự canh khi nối nhiều xâu. Do đó, Mục 5 đi kèm mẫu `C++23` sạch với danh sách kiểm tra bất biến nghiêm ngặt và quy trình kiểm thử sinh test ngẫu nhiên (stress-testing).

---

## 2. Trực Giác Từng Bước (Phương Pháp Gợi Ý Trước)

### 2.1 Vì sao lập chỉ mục xâu con ngây thơ thất bại — và hai phép nén đối ngẫu

Mọi xâu con của một xâu $S$ độ dài $n$ đều là **tiền tố của một hậu tố nào đó** của $S$. Nếu chèn tất cả $n$ hậu tố của $S$ vào một cây Trie chuẩn (**Cây Trie hậu tố — Suffix Trie**), mỗi xâu con khác rỗng phân biệt tương ứng 1-1 với một nút khác gốc. Đáng tiếc là một xâu như $`S = a^k b^k`$ có tới $`\Theta(n^2)`$ xâu con phân biệt và $`\Theta(n^2)`$ nút Trie, vượt xa cả giới hạn thời gian lẫn bộ nhớ khi $`n \ge 10^5`$.

Có hai cách đối ngẫu để nén Suffix Trie xuống không gian $O(n)$:

1. **Nén đường đi dưới dạng cây (Cây hậu tố — Suffix Tree):** Co gọn mọi chuỗi cực đại không phân nhánh gồm các nút bậc 1 thành một cạnh duy nhất mang nhãn là cặp chỉ số $`[l, r]`$ trỏ vào $S$. Sau khi nối thêm một ký tự canh (sentinel) kết thúc duy nhất $`\$`$, cây có đúng $`n + 1`$ lá và mọi nút trong đều có ít nhất 2 con, kéo theo tổng số nút tối đa là $`2n + 1`$.
2. **Trải phẳng tập lá thành mảng (Mảng hậu tố — Suffix Array + `height`):** Bỏ toàn bộ con trỏ cây bên trong, chỉ lưu:
   - `sa[i]`: vị trí bắt đầu của hậu tố nhỏ thứ $i$ theo thứ tự từ điển (chính là thứ tự thăm lá của phép duyệt DFS theo thứ tự từ điển trên Cây hậu tố).
   - `height[i]`: Tiền tố chung dài nhất (LCP) của hai hậu tố kề nhau đã sắp xếp `sa[i - 1]` và `sa[i]` (chính là độ sâu xâu của Tổ tiên chung gần nhất — LCA — giữa hai lá kề nhau trong Cây hậu tố).

### 2.2 Minh họa trực tiếp trên `S = "banana"`

Với xâu đánh chỉ số từ 1 `S = "banana"` ($`n = 6`$):

| `i` | `sa[i]` | Hậu tố `S[sa[i]..6]` | `height[i]` | Ý nghĩa trong Cây hậu tố |
| --- | --- | --- | --- | --- |
| 1 | 6 | `a` | 0 | Lá đầu tiên theo DFS từ điển |
| 2 | 4 | `ana` | 1 | LCA(`a`, `ana`) = `"a"` (độ sâu 1) |
| 3 | 2 | `anana` | 3 | LCA(`ana`, `anana`) = `"ana"` (độ sâu 3) |
| 4 | 1 | `banana` | 0 | LCA(`anana`, `banana`) = `""` (gốc, độ sâu 0) |
| 5 | 5 | `na` | 0 | LCA(`banana`, `na`) = `""` (gốc, độ sâu 0) |
| 6 | 3 | `nana` | 2 | LCA(`na`, `nana`) = `"na"` (độ sâu 2) |

Hãy quan sát cách mảng `height` mã hóa trọn vẹn hình học phân nhánh của Cây hậu tố: đoạn $`[2, 3]`$ có $`\text{height}[3] = 3`$, tương ứng nút trong `"ana"` chứa 2 lá; mở rộng sang $`[1, 3]`$ làm giá trị nhỏ nhất hạ xuống $`\text{height}[2] = 1`$, tương ứng nút trong `"a"` chứa 3 lá.

### 2.3 Phân tích theo từng gợi ý: Bài mục tiêu cốt lõi (`CF 802I — Fake News (hard)`, 1900)

**Đề bài:** Cho xâu $S$ ($`\lvert S \rvert \le 10^5`$), tính $`\sum_{p} \text{occ}(p)^2`$ trên tất cả các xâu con khác rỗng phân biệt $p$ của $S$, trong đó $`\text{occ}(p)`$ là số lần xuất hiện của $p$ trong $S$.

Hãy đi qua từng gợi ý trước khi xem phép quy giản đầy đủ:

- **Gợi ý 1 (Hình học trong `sa`):** Chọn một xâu con $p$ bất kỳ. Mọi lần xuất hiện của $p$ nằm ở đâu trong mảng hậu tố đã sắp xếp `sa`?
  - *Nhận xét cốt lõi:* Chúng tạo thành đúng một **đoạn liên tiếp** $`[L, R]`$ trong `sa` đặc trưng bởi $`\min_{L < k \le R} \text{height}[k] \ge \lvert p \rvert`$. Do đó $`\text{occ}(p) = R - L + 1`$.
- **Gợi ý 2 (Tránh liệt kê $`\Theta(n^2)`$):** Nhiều xâu con chia sẻ đúng cùng một đoạn xuất hiện $`[L, R]`$ (ví dụ `"an"` và `"ana"` trong `"banana"` đều xuất hiện tại $`\{2, 4\}`$, tức đoạn `sa` là $`[2, 3]`$). Làm thế nào đếm gộp toàn bộ một nhóm xâu con cùng đoạn xuất hiện?
  - *Bước mô hình hóa (Hai góc nhìn tương đương):*
    - **Góc nhìn Cây hậu tố:** Mỗi nút khác gốc $u$ của Cây hậu tố đại diện cho $`\text{len}(u) - \text{len}(\text{parent}(u))`$ xâu con phân biệt cùng có chung số lượng lá $`\text{sz}(u)`$. Vì vậy đáp án đơn giản là:

```math
\sum_{u \ne \text{root}} \bigl(\text{len}(u) - \text{len}(\text{parent}(u))\bigr) \cdot \text{sz}(u)^2
```

    - **Góc nhìn SA + `height`:** Tách các cặp vị trí xuất hiện thành cặp trùng nhau ($`i = j`$, đóng góp tổng số xâu con là $`\frac{n(n+1)}{2}`$) và cặp phân biệt không thứ tự ($`i < j`$, mỗi cặp đóng góp $`2 \cdot \text{lcp}(\text{suf}(\text{sa}[i]), \text{suf}(\text{sa}[j]))`$ vì cả $`(i, j)`$ lẫn $`(j, i)`$ đều đếm mọi tiền tố chung độ dài $`\le \text{lcp}`$). Suy ra:

```math
\sum_{p} \text{occ}(p)^2 = \frac{n(n+1)}{2} + 2 \sum_{1 \le l < r \le n} \min_{l < k \le r} \text{height}[k]
```

- **Gợi ý 3 (Thuật toán & Độ phức tạp):** Làm sao tính $`\sum_{l < r} \min_{l < k \le r} \text{height}[k]`$ trong thời gian tuyến tính?
  - *Cơ chế:* Mỗi `height[k]` là giá trị nhỏ nhất của mọi cặp $`(l, r)`$ với $`l \in [\text{prev}(k), k - 1]`$ và $`r \in [k, \text{next}(k) - 1]`$, tìm được trong $O(n)$ nhờ **ngăn xếp đơn điệu** (phá hòa nghiêm ngặt ở đúng một phía: `<` bên trái, `<=` bên phải). Tổng độ phức tạp: $`O(n \log n)`$ với SA nhân đôi, hoặc $O(n)$ với SA-IS / Cây hậu tố qua SAM đảo ngược.

---

## 3. Lý Thuyết Hình Thức & Chứng Minh

### 3.1 Định nghĩa chuẩn và Bất biến song ánh

Theo [OI Wiki — Suffix Array](https://oi-wiki.org/string/sa/), xét xâu $S$ độ dài $n$ đánh chỉ số từ 1 trên bảng chữ cái có thứ tự $`\Sigma`$, và ký hiệu $`\text{suf}(i) = S[i \dots n]`$ với $`1 \le i \le n`$.

- **`sa[i]`:** Vị trí bắt đầu của hậu tố nhỏ thứ $i$ theo thứ tự từ điển.
- **`rk[i]`:** Thứ hạng từ điển (đánh số từ 1) của $`\text{suf}(i)`$.
- **Bất biến song ánh nghịch đảo:**

```math
\text{sa}[\text{rk}[i]] = \text{rk}[\text{sa}[i]] = i \qquad \forall i \in \{1, 2, \dots, n\}
```

- **`height[i]` (Mảng LCP):**

```math
\text{height}[1] = 0, \qquad \text{height}[i] = \text{lcp}\bigl(\text{suf}(\text{sa}[i]),\ \text{suf}(\text{sa}[i - 1])\bigr) \quad (2 \le i \le n)
```

### 3.2 Tính đúng đắn và độ phức tạp của Nhân đôi tiền tố (`O(n log n)`)

Do Manber và Myers (1990) giới thiệu và Luo Suiqian (2009) phổ biến rộng rãi trong cộng đồng OI Trung Quốc, thuật toán nhân đôi tiền tố tính quy nạp các thứ hạng lớp tương đương $`\text{rk}_w[i]`$ của các xâu con độ dài $w$: $`S[i \dots \min(i + w - 1, n)]`$ với $`w = 1, 2, 4, \dots`$.

- **Bước quy nạp:** Quy ước $`\text{rk}_w[j] = 0`$ với mọi $`j > n`$. Vì xâu rỗng nhỏ hơn nghiêm ngặt mọi ký tự khác rỗng, với hai chỉ số bất kỳ $`i, j \in \{1, \dots, n\}`$:

```math
S[i \dots \min(i + 2w - 1, n)] < S[j \dots \min(j + 2w - 1, n)]
\iff
\bigl(\text{rk}_w[i],\ \text{rk}_w[i + w]\bigr) <_{\text{lex}} \bigl(\text{rk}_w[j],\ \text{rk}_w[j + w]\bigr)
```

- **Độ phức tạp:** Mỗi vòng nhân đôi sắp xếp $n$ cặp số nguyên trong $`[0, m]`$ ($`m \le n`$) bằng sắp xếp đếm / cơ số (counting / radix sort) hai lượt trong $`O(n + m) = O(n)`$. Do $w$ tăng gấp đôi sau mỗi vòng, thuật toán chạy tối đa $`\lceil \log_2 n \rceil`$ vòng, đạt thời gian $`O(n \log n)`$ và bộ nhớ $O(n)$.

### 3.3 Lý thuyết & Chứng minh Sắp xếp cảm ứng SA-IS (`O(n)`)

Được Ge Nong, Sen Zhang và Wai Hong Chan đề xuất (DCC 2009; *IEEE Trans. Comput.* 2011) và trình bày chi tiết trên [OI Wiki — Suffix Array](https://oi-wiki.org/string/sa/), **SA-IS** đạt thời gian xấu nhất $O(n)$ với hằng số thực tế nhỏ nhất.

Nối thêm ký tự canh duy nhất $`\$`$ tại vị trí $`n + 1`$, nhỏ hơn nghiêm ngặt mọi ký tự trong $`\Sigma`$.

1. **Phân loại kiểu S / kiểu L (duyệt phải-sang-trái trong $O(n)$):**
   - Vị trí $`n + 1`$ là **kiểu S (S-type — Smaller)**.
   - Với $`i = n, n - 1, \dots, 1`$:
     - $i$ là **kiểu S** nếu $`S[i] < S[i + 1]`$, hoặc $`S[i] = S[i + 1]`$ và $`i + 1`$ là kiểu S.
     - $i$ là **kiểu L (L-type — Larger)** nếu $`S[i] > S[i + 1]`$, hoặc $`S[i] = S[i + 1]`$ và $`i + 1`$ là kiểu L.
2. **Bổ đề (Bất biến thứ tự trong bucket):** Trong mọi bucket ứng với ký tự $c$, **mọi hậu tố kiểu L đều nhỏ hơn theo thứ tự từ điển so với mọi hậu tố kiểu S**.
   - *Chứng minh:* Giả sử $`\text{suf}(i)`$ là kiểu L và $`\text{suf}(j)`$ là kiểu S với $`S[i] = S[j] = c`$. Gọi $`k_i`$ là vị trí đầu tiên sau $i$ có $`S[k_i] \ne c`$ (nên $`S[k_i] < c`$) và $`k_j`$ là vị trí đầu tiên sau $j$ có $`S[k_j] \ne c`$ (nên $`S[k_j] > c`$). Nếu $`k_i - i = k_j - j`$, chúng khác nhau lần đầu tại $`S[k_i] < c < S[k_j]`$. Nếu $`k_i - i < k_j - j`$, chúng khác nhau lần đầu tại nơi $`\text{suf}(i)`$ mang $`S[k_i] < c`$ còn $`\text{suf}(j)`$ vẫn là $c$. Nếu $`k_i - i > k_j - j`$, chúng khác nhau lần đầu tại nơi $`\text{suf}(i)`$ mang $c$ còn $`\text{suf}(j)`$ mang $`S[k_j] > c`$. Trong cả ba trường hợp, $`\text{suf}(i) < \text{suf}(j)`$. $`\square`$
3. **Vị trí LMS và tính chất giảm một nửa kích thước:** Vị trí $i$ ($`i > 1`$) là **LMS (Leftmost S-type)** nếu $i$ là kiểu S và $`i - 1`$ là kiểu L. Vì hai vị trí LMS không thể đứng kề nhau (nếu $i$ là kiểu S thì $`i + 1`$ không thể có hàng xóm bên trái kiểu L), số lượng vị trí LMS thỏa mãn $`n_1 \le \lfloor n / 2 \rfloor`$.
4. **Tính đúng đắn của `induced_sort` ba bước:**
   - *Bước 1:* Đặt tất cả các hậu tố LMS vào **cuối (tail)** bucket ký tự tương ứng theo thứ tự đã sắp xếp.
   - *Bước 2 (Cảm ứng kiểu L, duyệt từ trái sang phải):* Quét `sa` từ $`1`$ đến $`n + 1`$. Mỗi khi `sa[i]` đã được điền và `sa[i] - 1` là kiểu L, ghi `sa[i] - 1` vào **đầu (head)** bucket $`S[\text{sa}[i] - 1]`$ và tăng con trỏ đầu. Vì mọi hậu tố kiểu L $`\text{suf}(p)`$ đều thỏa $`\text{suf}(p + 1) < \text{suf}(p)`$, vị trí $`p + 1`$ chắc chắn nằm bên trái $p$ trong `sa` và đã được xử lý trước. Do phép quét duyệt $`p + 1`$ theo thứ tự từ điển tăng dần, các hậu tố kiểu L có cùng ký tự đầu được đặt vào đúng thứ tự tăng dần.
   - *Bước 3 (Cảm ứng kiểu S, duyệt từ phải sang trái):* Khôi phục các con trỏ cuối bucket kiểu S và quét `sa` từ $`n + 1`$ lùi về $1$. Mỗi khi `sa[i] - 1` là kiểu S, ghi `sa[i] - 1` vào **cuối (tail)** bucket $`S[\text{sa}[i] - 1]`$ và giảm con trỏ cuối. Vì mọi hậu tố kiểu S $`\text{suf}(p)`$ đều thỏa $`\text{suf}(p + 1) > \text{suf}(p)`$, vị trí $`p + 1`$ nằm bên phải $p$ và đã được đặt sẵn; quét từ phải sang trái đặt mọi hậu tố kiểu S vào đúng vị trí cuối cùng (ghi đè lên các vị trí LMS ban đầu bằng vị trí chính xác).
5. **Sắp xếp xâu con LMS và công thức truy hồi tuyến tính:** Một **xâu con LMS** là $`S[i \dots j]`$ nằm giữa hai vị trí LMS liên tiếp $i < j$ (cộng thêm riêng ký tự sentinel $`\$`$). Nong et al. (2011) chứng minh rằng chạy `induced_sort` một lần với các vị trí LMS đặt theo thứ tự tùy ý ở cuối bucket sẽ sắp xếp toàn bộ **xâu con LMS** theo thứ tự từ điển (so sánh cả ký tự lẫn kiểu S/L khi bằng nhau). Gán mã nguyên cho các xâu con LMS phân biệt tạo ra xâu rút gọn $`S_1`$ độ dài $`n_1 \le \lfloor n / 2 \rfloor`$. Nếu mọi mã đều duy nhất, $`\text{SA}(S_1)`$ thu được ngay; ngược lại, gọi đệ quy trên $`S_1`$ để lấy đúng thứ tự hậu tố LMS rồi chạy `induced_sort` thêm một lần nữa:

```math
T(n) = T(\lfloor n / 2 \rfloor) + O(n) = O(n)
```

### 3.4 Định lý LCP và Chứng minh Thuật toán Kasai `O(n)` cho `height`

#### Định lý 1 (Định lý LCP)

Với mọi cặp thứ hạng $`1 \le l < r \le n`$:

```math
\text{lcp}\bigl(\text{suf}(\text{sa}[l]),\ \text{suf}(\text{sa}[r])\bigr) = \min_{l < k \le r} \text{height}[k]
```

*Chứng minh:* Đặt $`m = \min_{l < k \le r} \text{height}[k]`$. Mọi cặp kề nhau $`(\text{suf}(\text{sa}[k - 1]), \text{suf}(\text{sa}[k]))`$ với $`l < k \le r`$ đều khớp ít nhất $m$ ký tự đầu tiên, nên theo tính bắc cầu $`\text{suf}(\text{sa}[l])`$ và $`\text{suf}(\text{sa}[r])`$ khớp ít nhất $m$ ký tự, suy ra $`\text{lcp} \ge m`$. Ngược lại, gọi $`k^*`$ là vị trí đạt cực tiểu $`m = \text{height}[k^*]`$. Nếu $`\text{suf}(\text{sa}[l])`$ và $`\text{suf}(\text{sa}[r])`$ khớp tới $`m + 1`$ ký tự, thì vì `sa` đã sắp xếp theo thứ tự từ điển, mọi hậu tố nằm giữa — đặc biệt là $`\text{suf}(\text{sa}[k^* - 1])`$ và $`\text{suf}(\text{sa}[k^*])`$ — cũng phải chung tiền tố độ dài $`m + 1`$ đó, mâu thuẫn với $`\text{height}[k^*] = m`$. Vậy $`\text{lcp} = m`$. $`\square`$

#### Định lý 2 (Bất đẳng thức nền tảng của Kasai, Kasai et al. 2001)

Với mọi $`2 \le i \le n`$:

```math
\text{height}[\text{rk}[i]] \ge \text{height}[\text{rk}[i - 1]] - 1
```

*Chứng minh:* Đặt $`h = \text{height}[\text{rk}[i - 1]]`$. Nếu $`h \le 1`$, bất đẳng thức hiển nhiên đúng vì $`\text{height}[\cdot] \ge 0`$. Ngược lại $`h \ge 2`$. Gọi $`j = \text{sa}[\text{rk}[i - 1] - 1]`$ là hậu tố đứng liền trước $`\text{suf}(i - 1)`$ trong `sa`. Vì $`\text{suf}(j) < \text{suf}(i - 1)`$ và LCP của chúng là $`h \ge 2`$, chúng chung ký tự đầu tiên $`S[j] = S[i - 1]`$. Xóa ký tự đầu tiên này vẫn bảo toàn thứ tự từ điển và làm giảm LCP đi 1:

```math
\text{suf}(j + 1) < \text{suf}(i) \qquad \text{và} \qquad \text{lcp}\bigl(\text{suf}(j + 1),\ \text{suf}(i)\bigr) = h - 1
```

Do đó $`\text{rk}[j + 1] \le \text{rk}[i] - 1 < \text{rk}[i]`$. Áp dụng Định lý 1 cho đoạn $`[\text{rk}[j + 1], \text{rk}[i]]`$ ta có:

```math
\text{height}[\text{rk}[i]] \ge \min_{\text{rk}[j + 1] < k \le \text{rk}[i]} \text{height}[k] = \text{lcp}\bigl(\text{suf}(j + 1),\ \text{suf}(i)\bigr) = h - 1
```

*Chứng minh độ phức tạp khấu hao:* Duy trì $`k = \text{height}[\text{rk}[i - 1]]`$ khi $i$ chạy từ $1$ đến $n$. Trước khi tính $`\text{height}[\text{rk}[i]]`$, giảm $k$ tối đa 1 đơn vị (nếu $`k > 0`$) rồi tăng $k$ chừng nào hai ký tự còn khớp. Vì $k$ giảm tối đa $n$ lần trong toàn bộ vòng lặp và không bao giờ vượt quá $n$, $k$ chỉ có thể tăng tối đa $2n$ lần, cho thời gian $O(n)$. $`\square`$

### 3.5 Chặn kích thước Cây Hậu Tố & Chứng minh Khấu hao `O(n)` của Ukkonen

Theo [OI Wiki — Suffix Tree](https://oi-wiki.org/string/suffix-tree/) và Ukkonen (1995):

- **Chặn số nút:** Nối thêm ký tự canh duy nhất $`\$`$ đảm bảo không có hậu tố nào là tiền tố của hậu tố khác, nên Cây hậu tố tường minh có đúng $`n + 1`$ lá. Mọi nút trong (ngoại trừ có thể là gốc khi $`n = 0`$) đều có bậc ra $`\ge 2`$. Bằng quy nạp theo số lá $L$, một cây có gốc gồm $L$ lá và không có nút trong bậc 1 có tối đa $`L - 1`$ nút trong, nên tổng số nút $`\le 2L - 1 = 2n + 1`$ và số cạnh $`\le 2n`$.
- **Xây dựng trực tuyến Ukkonen:** Dựng cây hậu tố ẩn $`T_i`$ của $`S[1 \dots i]`$ từ trái sang phải nhờ **điểm hoạt động (active point)** $`(\text{active\_node}, \text{active\_edge}, \text{active\_len})`$ và bộ đếm hậu tố đang chờ `rem`:
  1. **Quy tắc 1 (Mở rộng lá):** Lưu mỗi cạnh lá dưới dạng $`[l, \text{global\_end}]`$. Tăng biến đếm cuối toàn cục đúng một lần mỗi pha giúp mở rộng đồng thời mọi lá hiện có trong $O(1)$.
  2. **Quy tắc 2 (Tách cạnh / Phân nhánh):** Nếu điểm hoạt động chưa có cạnh chuyển theo $`S[i]`$, tách cạnh (nếu `active_len > 0`) để tạo một nút trong mới và gắn lá mới $`[i, \text{global\_end}]`$. Nối nút trong vừa tạo trước đó trong cùng pha tới nút trong mới tạo bằng **liên kết hậu tố (suffix link)** ($`\text{link}(x\alpha) = \alpha`$).
  3. **Quy tắc 3 (Điểm dừng — Showstopper):** Nếu $`S[i]`$ đã nối tiếp được tại điểm hoạt động, kết thúc pha ngay lập tức — mọi hậu tố ngắn hơn đều đã hiện diện trong cây.
- **Chứng minh khấu hao $O(n)$ bằng hàm thế:** Định nghĩa hàm thế $`\Phi = \text{depth}(\text{active\_node})`$, trong đó độ sâu đo theo số cạnh cây.
  - Mỗi bước Quy tắc 2 tạo ra một lá (tổng cộng tối đa $n$ lần) và đi theo một liên kết hậu tố, làm giảm $`\Phi`$ tối đa 1 đơn vị (vì nếu $`x\alpha`$ có $d$ tổ tiên thì bỏ ký tự $x$ vẫn còn ít nhất $`d - 1`$ tổ tiên cho $`\alpha`$).
  - Mỗi bước **skip/count** nhảy qua trọn một cạnh có độ dài $`\ell \le \text{active\_len}`$, làm tăng $`\Phi`$ thêm 1 đồng thời giảm `active_len` đi $`\ell`$.
  - Vì luôn có $`\Phi \ge 0`$, Quy tắc 2 xảy ra tối đa $n$ lần (và Quy tắc 3 tối đa $n$ lần), tổng số bước nhảy skip/count trên toàn bộ $n$ pha là $O(n)$. Tổng thời gian là $`O(n \log \lvert \Sigma \rvert)`$ với map cân bằng hoặc $O(n)$ với bảng chữ cái hằng số.

### 3.6 Đại Thống Nhất: Hai Phép Đẳng Cấu Cấu Trúc Chính Xác

Hiểu rằng Cây hậu tố (Suffix Tree), Mảng hậu tố (Suffix Array) và Automat hậu tố (SAM) thực chất là **cùng một đối tượng toán học nhìn từ các góc độ khác nhau** là nhận thức quan trọng nhất từ các luận văn Đội tuyển Quốc gia Trung Quốc (Chen Lijie 2012; Zhang Tianyang 2015) và [OI Wiki](https://oi-wiki.org/string/suffix-tree/).

#### Định lý 3 (Cây hậu tố của $S$ = Cây Cha của `SAM(S^R)`)

Gọi $`S^R`$ là xâu đảo ngược của $S$. **Cây Cha (Parent Tree / Suffix Link Tree)** của $`\text{SAM}(S^R)`$ đẳng cấu với Cây hậu tố tường minh của $S$ (sai khác duy nhất là việc đánh dấu lá cho các hậu tố vốn là tiền tố của hậu tố khác, và khác biệt này biến mất khi nối thêm ký tự canh).

*Chứng minh:* Trong $`\text{SAM}(S^R)`$, hai xâu con $`x^R, y^R`$ thuộc cùng một trạng thái $u$ khi và chỉ khi chúng có cùng tập vị trí kết thúc $`\text{endpos}_{S^R}(x^R) = \text{endpos}_{S^R}(y^R)`$. Phép đảo ngược xâu ánh xạ song ánh mọi vị trí kết thúc trong $`S^R`$ thành một vị trí bắt đầu trong $S$:

```math
\text{endpos}_{S^R}(x^R) = \text{endpos}_{S^R}(y^R) \iff \text{startpos}_S(x) = \text{startpos}_S(y)
```

Các lớp tương đương của những xâu con có cùng tập `startpos` trong $S$ chính xác là **các cạnh nén** của Cây hậu tố của $S$! Cụ thể, trạng thái $u$ tương ứng với nút trên Cây hậu tố mà đường đi từ gốc tới nó là xâu dài nhất trong $u$ (độ dài $`\text{len}[u]`$), cha của nó trên Cây hậu tố là $`\text{link}[u]`$, và cạnh $`\text{link}[u] \to u`$ mang xâu con của $S$ độ dài $`\text{len}[u] - \text{len}[\text{link}[u]]`$ bắt đầu tại $`S[\text{pos}[u] + \text{len}[\text{link}[u]]]`$, trong đó $`\text{pos}[u]`$ là một vị trí bắt đầu bất kỳ thuộc $`\text{startpos}_S(u)`$. $`\square`$

#### Định lý 4 (Cây hậu tố của $S$ = Cây Descartes cực tiểu co gộp của `height`)

Xây dựng **Cây Descartes cực tiểu (min-Cartesian tree)** trên $`\text{height}[2 \dots n]`$ trong $O(n)$ bằng ngăn xếp đơn điệu, gắn $n$ lá $`\text{sa}[1], \dots, \text{sa}[n]`$ theo đúng thứ tự, rồi co gộp mọi cạnh nối hai nút trong có cùng giá trị LCP height. Cây thu được đẳng cấu với Cây hậu tố của $S$.

*Chứng minh:* Theo Định lý 1 (Định lý LCP), một đoạn liên tiếp cực đại $`[l, r]`$ của `sa` cùng chia sẻ tiền tố chung độ dài $d$ thỏa mãn $`\min_{l < k \le r} \text{height}[k] = d`$ và $`\text{height}[l] < d`$, $`\text{height}[r + 1] < d`$. Đây chính xác là các cây con gốc tại các phần tử cực tiểu của `height` trong Cây Descartes cực tiểu sau khi co gộp các cạnh nối nút trong cùng giá trị. Ngược lại, phép duyệt DFS theo thứ tự từ điển trên Cây hậu tố thăm các lá theo đúng thứ tự `sa`, và độ sâu LCA của hai lá liên tiếp chính xác là `height[i]`. $`\square`$

### 3.7 Hai Tư Duy Kinh Điển từ Đội tuyển Quốc gia Trung Quốc

1. **Tư duy phân nhóm của Luo Suiqian (2009) (Grouping Paradigm / 分组思想):** Để kiểm tra có tồn tại xâu con độ dài $`\ge k`$ thỏa mãn tính chất $P$ hay không (như xuất hiện $`\ge K`$ lần, xuất hiện không chồng lấp, hoặc xuất hiện trong hơn $`m / 2`$ xâu), phân hoạch `sa` thành các khối liên tiếp cực đại mà mọi `height[i]` bên trong đều `>= k`. Theo Định lý 1, hai hậu tố có chung tiền tố độ dài $`\ge k`$ **khi và chỉ khi** chúng nằm trong cùng một khối. Kết hợp tìm kiếm nhị phân theo $k$, kỹ thuật này giải gọn cả 7 dạng bài SA kinh điển trong $`O(n \log n)`$.
2. **Kỹ thuật điểm chốt / Runs của Jin Ce (2017) (NOI 2016 P1117):** Để tìm mọi xâu lặp nối tiếp (`AA`) có nửa chu kỳ $L$, đặt các điểm chốt tại các vị trí $`L, 2L, 3L, \dots`$. Mọi xâu `AA` có nửa độ dài $L$ đều phải phủ đúng hai điểm chốt liên tiếp $`i = tL`$ và $`j = (t + 1)L`$. Đặt $`x = \min(L, \text{lcp}(\text{suf}(i), \text{suf}(j)))`$ (từ SA xuôi + RMQ) và $`y = \min(L, \text{lcs}(\text{pref}(i - 1), \text{pref}(j - 1)))`$ (từ SA ngược + RMQ). Xâu lặp nối tiếp đi qua $`(i, j)`$ tồn tại khi và chỉ khi $`x + y \ge L`$, và các vị trí bắt đầu của chúng tạo thành một đoạn liên tiếp duy nhất có thể cập nhật trong $O(1)$ bằng mảng hiệu (difference array). Tổng chi phí trên mọi $`L = 1 \dots \lfloor n / 2 \rfloor`$ là:

```math
\sum_{L=1}^{\lfloor n/2 \rfloor} \left\lfloor \frac{n}{L} \right\rfloor = O(n \log n)
```

---

## 4. Biến Thể, Mở Rộng & Tối Ưu Hằng Số

### 4.1 Năm kỹ thuật tối ưu hằng số của OI Wiki cho Nhân đôi tiền tố

Một cài đặt nhân đôi tiền tố $`O(n \log n)`$ ngây thơ thường bị TLE ở $`n = 10^6`$ (ví dụ Luogu P3809). Áp dụng đủ năm tối ưu từ [OI Wiki — Suffix Array](https://oi-wiki.org/string/sa/) giảm thời gian chạy từ 3–5 lần:

1. **Bỏ counting sort cho khóa thứ hai:** Các hậu tố có $`i > n - w`$ mang khóa thứ hai bằng `0` nên đưa thẳng lên đầu `id[]`. Các hậu tố còn lại chỉ đơn giản là `sa[j] - w` với mọi `sa[j] > w` duyệt theo đúng thứ tự `sa` hiện có.
2. **Thu hẹp miền bucket $m$ động:** Sau khi nén hạng thành $p$ lớp tương đương phân biệt, đặt `m = p`, thu gọn vòng lặp tổng tiền tố của counting sort từ $n$ xuống $p$.
3. **Lưu đệm `px[i] = rk[id[i]]` liên tiếp:** Đọc trước `rk[id[i]]` vào mảng liên tiếp `px[]` trước lượt counting sort biến các lỗi cache L2/L3 ngẫu nhiên thành đọc tuần tự L1.
4. **Hàm kiểm tra tương đương `cmp(a, b, w)` gọn sạch:** So sánh `oldrk[a] == oldrk[b] && oldrk[a + w] == oldrk[b + w]` với mảng `oldrk` đệm cỡ $`2n + 5`$, tránh các câu lệnh rẽ nhánh kiểm tra biên trong vòng lặp lõi.
5. **Dừng sớm khi `p == n`:** Ngay khi toàn bộ $n$ hậu tố đã có thứ hạng phân biệt, `sa` đã hoàn thiện — thoát vòng lặp ngay lập tức.

### 4.2 Ma trận lựa chọn Thuật toán & Cấu trúc dữ liệu

| Cấu trúc / Thuật toán | Thời gian dựng | Bộ nhớ | Phụ thuộc bảng chữ cái | Trực tuyến? | Khi nào nên chọn trong thi đấu |
| --- | --- | --- | --- | --- | --- |
| **SA (Nhân đôi tối ưu)** | $`O(n \log n)`$ | $O(n)$ (~24 B/$n$) | Độc lập (sau vòng 0) | Ngoại tuyến | Lựa chọn mặc định cho $`n \le 5 \cdot 10^5`$ (kể cả $`10^6`$), bảng chữ cái số nguyên lớn, và các bài LCP/phân nhóm. |
| **SA (SA-IS)** | $O(n)$ | $O(n)$ (~16–20 B/$n$) | $`O(n + \lvert \Sigma \rvert)`$ | Ngoại tuyến | Giới hạn thời gian gắt ở $`n \ge 10^6`$ hoặc tổng nhiều test mà thừa số $`\log n`$ đáng kể. |
| **SA (DC3 / Skew)** | $O(n)$ | $O(n)$ (hằng số cao hơn) | $`O(n + \lvert \Sigma \rvert)`$ | Ngoại tuyến | Hiếm khi ưu tiên hơn SA-IS; hằng số thời gian và bộ nhớ đỉnh cao hơn. |
| **Suffix Tree (SAM đảo ngược)** | $O(n)$ | $`O(n \lvert \Sigma \rvert)`$ hoặc $O(n)$ | $`\lvert \Sigma \rvert`$ hoặc $`\log \lvert \Sigma \rvert`$ | Trực tuyến (nối trái) | Cách tốt nhất để dựng Cây hậu tố tường minh khi thi đấu (~30 dòng); lý tưởng cho HLD, nâng nhị phân và Gộp cây phân đoạn. |
| **Suffix Tree (Ukkonen)** | $O(n)$ | $`O(n \lvert \Sigma \rvert)`$ hoặc $O(n)$ | $`\lvert \Sigma \rvert`$ hoặc $`\log \lvert \Sigma \rvert`$ | Trực tuyến (nối phải) | Chỉ cần dùng khi đề yêu cầu truy vấn trực tuyến trên Cây hậu tố tường minh theo thao tác **nối ký tự vào bên phải**. |
| **SA + Ngăn xếp đơn điệu / DSU** | $`O(n \log n)`$ hoặc $O(n)$ | $O(n)$ | Độc lập | Ngoại tuyến | Mô phỏng DP từ dưới lên của Cây hậu tố ngay trên `height` mà không cần cấp phát cạnh cây hay mảng bảng chữ cái. |

### 4.3 Các mở rộng nâng cao từ Luận văn Đội tuyển Quốc gia Trung Quốc

1. **DSU theo `height` giảm dần vs. Ngăn xếp đơn điệu:**
   - Dùng **ngăn xếp đơn điệu** khi chỉ cần đoạn cực đại $`[L_i, R_i]`$ mà tại đó `height[i]` là cực tiểu (ví dụ tổng LCP mọi cặp trong Luogu P4248, CF 802I).
   - Dùng **DSU theo `height` giảm dần** khi phép gộp hai nhóm hậu tố cần các thống kê phi tuyến như tích lớn nhất của hai trọng số có thể âm (Luogu P2178 `[NOI2015] 品酒大会`, duy trì `(max1, max2, min1, min2)` cho mỗi thành phần) hoặc duy trì tích tần suất trên nhiều xâu (CF 452E).
2. **Truy vấn xâu con có ràng buộc đoạn (`S[a..b]`):**
   - **SA + RMQ + Tìm kiếm nhị phân + Cây phân đoạn bền vững (Chairman Tree):** Với truy vấn `(a, b, c, d)` hỏi tiền tố dài nhất của $`S[c \dots d]`$ xuất hiện bên trong $`S[a \dots b]`$ (Luogu P4094), tìm kiếm nhị phân theo độ dài đáp án `mid`. Các hậu tố chung tiền tố $`S[c \dots c + \text{mid} - 1]`$ tạo thành đoạn liên tiếp $`[L, R]`$ trong `sa` tìm được qua hai lần tìm kiếm nhị phân trên Sparse Table RMQ. Sau đó kiểm tra trong $`O(\log n)`$ bằng Cây phân đoạn bền vững trên `sa` xem có phần tử nào trong `sa[L..R]` rơi vào $`[a, b - \text{mid} + 1]`$ hay không. Tổng độ phức tạp: $`O(q \log^2 n)`$.
   - **Cây hậu tố (SAM đảo ngược) + Nâng nhị phân + Gộp cây phân đoạn:** Khi truy vấn xâu nào trong đoạn chỉ số $`[l, r]`$ chứa nhiều lần xuất hiện của $`S[p_l \dots p_r]`$ nhất (CF 666E), nhảy từ lá ứng với $`\text{suf}(p_l)`$ lên trên Cây hậu tố bằng nâng nhị phân tới tổ tiên cao nhất có $`\text{len}[u] \ge p_r - p_l + 1`$, rồi truy vấn max trên đoạn ở cây phân đoạn đã gộp của $u$ trong $`O(\log m)`$.
3. **Cấu trúc hậu tố tổng quát (Nhiều xâu & Cây Trie):**
   - Với **Generalized SA**, nối $`S_1, S_2, \dots, S_m`$ bằng các ký tự canh nguyên **đôi một phân biệt** nằm ngoài bảng chữ cái (ví dụ `256 + 1, 256 + 2, ...` hoặc các giá trị âm dịch lên dương). Tái sử dụng cùng một ký tự `'#'` sẽ cho phép `lcp` khớp xuyên qua ranh giới giữa hai xâu và làm hỏng mảng `height`.
   - Với **Generalized Suffix Tree / SAM trên cây Trie**, Liu Yanyi (2015) chứng minh **xây dựng theo BFS** (theo dõi `last` theo từng nút Trie) chạy trong $`O(\lvert T \rvert \cdot \lvert \Sigma \rvert)`$ và tránh hoàn toàn độ phức tạp $`\Theta(\lvert T \rvert^2)`$ cũng như lỗi trạng thái rỗng khi chèn theo DFS ngây thơ.
4. **Cây hậu tố ảo cho bài toán truy vấn hai tập hợp (CF 1073G):**
   - Cho hai tập truy vấn $A, B$ với $`\sum (\lvert A \rvert + \lvert B \rvert) \le 2 \cdot 10^5`$, sắp xếp $`A \cup B`$ theo `rk[x]` và tính các LCP kề nhau bằng Sparse Table RMQ $O(1)$. Chạy ngăn xếp đơn điệu trên dãy LCP kề nhau đã nén này tính được $`\sum_{a \in A, b \in B} \text{lcp}(\text{suf}(a), \text{suf}(b))`$ trong $`O((\lvert A \rvert + \lvert B \rvert) \log(\lvert A \rvert + \lvert B \rvert))`$.

---

## 5. Cài Đặt Mẫu Chuẩn Mực (`C++23`) & Hàng Rào Chống Lỗi

### 5.1 Mảng Hậu Tố tối ưu + Kasai `height` + RMQ $O(1)$ sẵn sàng thi đấu (`C++23`)

Cài đặt đủ cả 5 tối ưu hằng số của OI Wiki, đánh chỉ số từ 1 cho `sa` / `rk` / `height`, truy vấn LCP $O(1)$ bằng Sparse Table dùng `<bit>` (`std::bit_width`) của C++20/23, kèm hàm trợ giúp `sum_occ_squared` dùng ngăn xếp đơn điệu $O(n)$ (giải trực tiếp CF 802I).

```cpp
#include <algorithm>
#include <bit>
#include <cstdint>
#include <iostream>
#include <string>
#include <string_view>
#include <vector>

struct SuffixArray {
    int n = 0;
    std::vector<int> sa;      // 1..n: vị trí bắt đầu (1-based) của hậu tố nhỏ thứ i
    std::vector<int> rk;      // 1..n: thứ hạng của hậu tố bắt đầu tại i
    std::vector<int> height;  // 1..n: height[i] = lcp(suf(sa[i]), suf(sa[i-1])), height[1] = 0
    std::vector<std::vector<int>> st;  // Bảng thưa (Sparse Table) trên height[1..n]

    explicit SuffixArray(std::string_view s) { build(s); }

    void build(std::string_view s) {
        n = static_cast<int>(s.size());
        sa.assign(n + 1, 0);
        rk.assign(n + 1, 0);
        height.assign(n + 1, 0);
        if (n == 0) return;
        if (n == 1) {
            sa[1] = rk[1] = 1;
            return;
        }

        int m = 256;
        std::vector<int> oldrk(2 * n + 5, 0);
        std::vector<int> id(n + 1, 0);
        std::vector<int> px(n + 1, 0);
        std::vector<int> cnt(std::max(m, n) + 1, 0);

        for (int i = 1; i <= n; ++i) {
            rk[i] = static_cast<unsigned char>(s[i - 1]) + 1;
            ++cnt[rk[i]];
        }
        for (int i = 1; i <= m; ++i) cnt[i] += cnt[i - 1];
        for (int i = n; i >= 1; --i) sa[cnt[rk[i]]--] = i;

        auto cmp = [&](int a, int b, int w) -> bool {
            return oldrk[a] == oldrk[b] && oldrk[a + w] == oldrk[b + w];
        };

        for (int w = 1, p = 0; w < n; w <<= 1, m = p) {
            // Tối ưu 1: Bỏ counting sort cho khóa thứ hai
            p = 0;
            for (int i = n - w + 1; i <= n; ++i) id[++p] = i;
            for (int i = 1; i <= n; ++i) {
                if (sa[i] > w) id[++p] = sa[i] - w;
            }

            // Tối ưu 3: Lưu đệm px[i] = rk[id[i]] để tối ưu cache L1
            std::fill(cnt.begin(), cnt.begin() + m + 1, 0);
            for (int i = 1; i <= n; ++i) {
                px[i] = rk[id[i]];
                ++cnt[px[i]];
            }
            for (int i = 1; i <= m; ++i) cnt[i] += cnt[i - 1];
            for (int i = n; i >= 1; --i) sa[cnt[px[i]]--] = id[i];

            std::copy(rk.begin() + 1, rk.begin() + n + 1, oldrk.begin() + 1);
            p = 0;
            for (int i = 1; i <= n; ++i) {
                rk[sa[i]] = (i > 1 && cmp(sa[i], sa[i - 1], w)) ? p : ++p;
            }
            // Tối ưu 5: Dừng sớm khi toàn bộ thứ hạng đã phân biệt
            if (p == n) break;
        }

        // Xây dựng mảng height trong O(n) bằng thuật toán Kasai
        for (int i = 1, k = 0; i <= n; ++i) {
            if (rk[i] == 1) {
                k = 0;
                continue;
            }
            if (k > 0) --k;
            int j = sa[rk[i] - 1];
            while (i + k <= n && j + k <= n && s[i + k - 1] == s[j + k - 1]) {
                ++k;
            }
            height[rk[i]] = k;
        }
    }

    void build_rmq() {
        if (n <= 1) return;
        int lg = static_cast<int>(std::bit_width(static_cast<unsigned>(n)));
        st.assign(lg, std::vector<int>(n + 1, 0));
        st[0] = height;
        for (int k = 1; k < lg; ++k) {
            int len = 1 << k;
            int half = len >> 1;
            for (int i = 1; i + len - 1 <= n; ++i) {
                st[k][i] = std::min(st[k - 1][i], st[k - 1][i + half]);
            }
        }
    }

    // Truy vấn LCP O(1) của hai hậu tố 1-based suf(i) và suf(j)
    int lcp(int i, int j) const {
        if (i == j) return n - i + 1;
        int l = rk[i], r = rk[j];
        if (l > r) std::swap(l, r);
        ++l;  // giá trị nhỏ nhất trên height[l..r]
        int k = static_cast<int>(std::bit_width(static_cast<unsigned>(r - l + 1))) - 1;
        return std::min(st[k][l], st[k][r - (1 << k) + 1]);
    }

    int64_t distinct_substrings() const {
        int64_t total = static_cast<int64_t>(n) * (n + 1) / 2;
        for (int i = 2; i <= n; ++i) total -= height[i];
        return total;
    }

    // Tính sum_{p} occ(p)^2 trong O(n) bằng ngăn xếp đơn điệu (CF 802I)
    int64_t sum_occ_squared() const {
        std::vector<int> left_bound(n + 1, 1), right_bound(n + 1, n + 1);
        std::vector<int> stk;
        stk.reserve(n);
        for (int i = 2; i <= n; ++i) {
            while (!stk.empty() && height[stk.back()] >= height[i]) stk.pop_back();
            left_bound[i] = stk.empty() ? 1 : stk.back();
            stk.push_back(i);
        }
        stk.clear();
        for (int i = n; i >= 2; --i) {
            while (!stk.empty() && height[stk.back()] > height[i]) stk.pop_back();
            right_bound[i] = stk.empty() ? (n + 1) : stk.back();
            stk.push_back(i);
        }
        int64_t ans = static_cast<int64_t>(n) * (n + 1) / 2;
        for (int i = 2; i <= n; ++i) {
            int64_t l_cnt = i - left_bound[i];
            int64_t r_cnt = right_bound[i] - i;
            ans += 2LL * height[i] * l_cnt * r_cnt;
        }
        return ans;
    }
};
```

### 5.2 Cây Hậu Tố tường minh tuyến tính qua SAM đảo ngược (`C++23`)

Theo Định lý 3 (Chen Lijie 2012; Zhang Tianyang 2015; [OI Wiki — Suffix Tree](https://oi-wiki.org/string/suffix-tree/)), đoạn mã sau dựng chính xác Cây hậu tố của $S$ trong thời gian $O(n)$ với tối đa $`2n + 1`$ nút, nhãn cạnh chính xác `[edge_l, edge_l + edge_len)` trong $S$ và số lần xuất hiện theo cây con `occ[u]`.

```cpp
#include <array>
#include <cstdint>
#include <string_view>
#include <vector>

struct SuffixTree {
    static constexpr int ALPHA = 26;
    int n = 0;
    std::vector<std::array<int, ALPHA>> sam_next;
    std::vector<int> link;     // Cha trên Cây hậu tố (gốc = 0, link[0] = -1)
    std::vector<int> len;      // Độ sâu xâu của nút u trên Cây hậu tố
    std::vector<int> start_pos;// Một vị trí bắt đầu 0-based hợp lệ trong S của xâu con ứng với nút u
    std::vector<int64_t> occ;  // Số lần xuất hiện của nút u trong S
    std::vector<std::array<int, ALPHA>> tree_ch; // Các con trên Cây hậu tố xếp theo ký tự đầu

    explicit SuffixTree(std::string_view s) { build(s); }

    void build(std::string_view s) {
        n = static_cast<int>(s.size());
        int cap = 2 * n + 2;
        sam_next.reserve(cap);
        link.reserve(cap);
        len.reserve(cap);
        start_pos.reserve(cap);
        occ.reserve(cap);

        auto new_state = [&](int l, int pos) -> int {
            int id = static_cast<int>(len.size());
            sam_next.push_back({});
            sam_next.back().fill(-1);
            link.push_back(-1);
            len.push_back(l);
            start_pos.push_back(pos);
            occ.push_back(0);
            return id;
        };

        int last = new_state(0, 0);
        // Chèn S theo chiều ngược để Cây Cha của SAM = Cây hậu tố của S
        for (int i = n - 1; i >= 0; --i) {
            int c = s[i] - 'a';
            int cur = new_state(len[last] + 1, i);
            occ[cur] = 1;
            int p = last;
            while (p != -1 && sam_next[p][c] == -1) {
                sam_next[p][c] = cur;
                p = link[p];
            }
            if (p == -1) {
                link[cur] = 0;
            } else {
                int q = sam_next[p][c];
                if (len[p] + 1 == len[q]) {
                    link[cur] = q;
                } else {
                    int clone = new_state(len[p] + 1, start_pos[q]);
                    sam_next[clone] = sam_next[q];
                    link[clone] = link[q];
                    while (p != -1 && sam_next[p][c] == q) {
                        sam_next[p][c] = clone;
                        p = link[p];
                    }
                    link[q] = link[cur] = clone;
                }
            }
            last = cur;
        }

        int sz = static_cast<int>(len.size());
        tree_ch.assign(sz, {});
        for (auto& arr : tree_ch) arr.fill(-1);

        // Counting sort trạng thái theo len giảm dần để DP từ dưới lên & dựng cạnh cây
        std::vector<int> cnt(n + 1, 0), order(sz, 0);
        for (int u = 0; u < sz; ++u) ++cnt[len[u]];
        for (int i = 1; i <= n; ++i) cnt[i] += cnt[i - 1];
        for (int u = sz - 1; u >= 0; --u) order[--cnt[len[u]]] = u;

        for (int idx = sz - 1; idx >= 1; --idx) {
            int u = order[idx];
            int p = link[u];
            occ[p] += occ[u];
            // Cạnh p -> u trên Cây hậu tố bắt đầu tại s[start_pos[u] + len[p]]
            int first_char = s[start_pos[u] + len[p]] - 'a';
            tree_ch[p][first_char] = u;
        }
    }

    int64_t distinct_substrings() const {
        int64_t ans = 0;
        for (size_t u = 1; u < len.size(); ++u) {
            ans += len[u] - len[link[u]];
        }
        return ans;
    }

    int64_t sum_occ_squared() const {
        int64_t ans = 0;
        for (size_t u = 1; u < len.size(); ++u) {
            ans += static_cast<int64_t>(len[u] - len[link[u]]) * occ[u] * occ[u];
        }
        return ans;
    }
};
```

### 5.3 SA-IS tuyến tính (`O(n)`) cho giới hạn thời gian gắt (`C++23`)

Sử dụng khi $`n \ge 10^6`$ hoặc khi nhân đôi tiền tố $`O(n \log n)`$ có nguy cơ `TIME_LIMIT_EXCEEDED`. Đầu vào `s` là mảng số nguyên có giá trị trong $`[1, \text{alpha}]`$ (giá trị `0` dành riêng cho ký tự canh nối cuối).

```cpp
#include <algorithm>
#include <vector>

std::vector<int> sais(const std::vector<int>& s, int alpha) {
    int n = static_cast<int>(s.size());
    std::vector<int> sa(n, -1);
    std::vector<bool> is_s(n, false);
    is_s[n - 1] = true;
    for (int i = n - 2; i >= 0; --i) {
        is_s[i] = (s[i] < s[i + 1]) || (s[i] == s[i + 1] && is_s[i + 1]);
    }
    auto is_lms = [&](int i) -> bool { return i > 0 && is_s[i] && !is_s[i - 1]; };

    std::vector<int> bucket_sz(alpha + 1, 0);
    for (int c : s) ++bucket_sz[c];
    std::vector<int> b_head(alpha + 1, 0), b_tail(alpha + 1, 0);
    for (int c = 0, sum = 0; c <= alpha; ++c) {
        b_head[c] = sum;
        sum += bucket_sz[c];
        b_tail[c] = sum - 1;
    }

    auto induced_sort = [&](const std::vector<int>& lms) {
        std::fill(sa.begin(), sa.end(), -1);
        auto head = b_head, tail = b_tail;
        for (int i = static_cast<int>(lms.size()) - 1; i >= 0; --i) {
            sa[tail[s[lms[i]]]--] = lms[i];
        }
        for (int i = 0; i < n; ++i) {
            if (sa[i] > 0 && !is_s[sa[i] - 1]) {
                sa[head[s[sa[i] - 1]]++] = sa[i] - 1;
            }
        }
        tail = b_tail;
        for (int i = n - 1; i >= 0; --i) {
            if (sa[i] > 0 && is_s[sa[i] - 1]) {
                sa[tail[s[sa[i] - 1]]--] = sa[i] - 1;
            }
        }
    };

    std::vector<int> lms;
    std::vector<int> lms_id(n, -1);
    for (int i = 1; i < n; ++i) {
        if (is_lms(i)) {
            lms_id[i] = static_cast<int>(lms.size());
            lms.push_back(i);
        }
    }
    induced_sort(lms);

    int m = static_cast<int>(lms.size());
    std::vector<int> sorted_lms;
    sorted_lms.reserve(m);
    for (int x : sa) {
        if (lms_id[x] != -1) sorted_lms.push_back(x);
    }

    std::vector<int> rec_s(m, 0);
    int rec_alpha = 0;
    rec_s[lms_id[sorted_lms[0]]] = 0;
    for (int i = 1; i < m; ++i) {
        int a = sorted_lms[i - 1], b = sorted_lms[i];
        bool same = true;
        for (int d = 0;; ++d) {
            if (s[a + d] != s[b + d] || is_s[a + d] != is_s[b + d]) {
                same = false;
                break;
            }
            if (d > 0 && (is_lms(a + d) || is_lms(b + d))) {
                same = (is_lms(a + d) && is_lms(b + d));
                break;
            }
        }
        if (!same) ++rec_alpha;
        rec_s[lms_id[b]] = rec_alpha;
    }

    std::vector<int> ordered_lms(m);
    if (rec_alpha + 1 == m) {
        for (int i = 0; i < m; ++i) ordered_lms[rec_s[i]] = lms[i];
    } else {
        auto rec_sa = sais(rec_s, rec_alpha);
        for (int i = 0; i < m; ++i) ordered_lms[i] = lms[rec_sa[i]];
    }
    induced_sort(ordered_lms);
    return sa;
}
```

### 5.4 Hàng rào chống lỗi (Hiệu chuẩn theo hồ sơ verdict của `Raiden_Shougun`)

- **Phòng tránh `WRONG_ANSWER` (52/126 lượt nộp):**
  1. **Tràn số 64-bit:** Mọi tổng đếm xâu con ($`\frac{n(n+1)}{2}`$), tổng LCP mọi cặp (Luogu P4248), hay tổng bình phương tần suất (CF 802I) đều vượt $`2^{31} - 1`$ khi $`n \ge 10^5`$. Luôn dùng `int64_t` và ép kiểu `static_cast<int64_t>(n) * (n + 1) / 2`.
  2. **Đệm biên cho `oldrk`:** Biểu thức `oldrk[a + w]` có thể truy cập tới chỉ số `2 * n`. Luôn cấp phát `oldrk` kích thước `2 * n + 5` khởi tạo bằng `0`.
  3. **Xung đột ký tự canh khi nối nhiều xâu:** Không bao giờ dùng chung một ký tự `'#'` để ngăn cách nhiều xâu; phải dùng các số nguyên phân tách **đôi một khác nhau** nằm ngoài bảng chữ cái để `height` không thể vượt qua ranh giới xâu.
  4. **Trường hợp biên Kasai (`rk[i] == 1`):** Luôn đặt `k = 0` và `continue` khi `rk[i] == 1`; nếu không sẽ đọc nhầm `sa[0]` và làm sai lệch `height[1]`.
  5. **Phá hòa trong ngăn xếp đơn điệu:** Để tránh đếm trùng các giá trị `height` bằng nhau trong `sum_occ_squared` hay P4248, dùng `>=` ở một lượt quét và `>` nghiêm ngặt ở lượt quét ngược lại.
  6. **Trọng số âm trong DSU (NOI 2015 P2178):** Lưu cả `(max1, max2)` lẫn `(min1, min2)` cho từng thành phần để không bao giờ bỏ sót tích của hai số âm.
  7. **Thói quen stress-testing:** Trước khi nộp bất kỳ bài SA/Suffix Tree nào, đối chiếu với thuật toán vét cạn $`O(n^2)`$ trên 1.000 xâu ngẫu nhiên độ dài $`1 \dots 15`$ trên bảng chữ cái nhị phân `{'a', 'b'}` (bảng chữ cái nhỏ tối đa hóa xung đột `height` bằng nhau và các phép tách cạnh trên Cây hậu tố).
- **Phòng tránh `RUNTIME_ERROR` & `MEMORY_LIMIT_EXCEEDED` (5/126 lượt nộp):**
  - Cấp phát $`2n + 2`$ trạng thái cho Suffix Tree / SAM đảo ngược (tuyệt đối không cấp phát $n$).
  - Khi $`\lvert \Sigma \rvert > 26`$, thay `std::array<int, 26>` bằng `std::map` hoặc chuyển sang Mảng hậu tố để tránh bùng nổ bộ nhớ.
- **Phòng tránh `TIME_LIMIT_EXCEEDED` (4/126 lượt nộp):**
  - Luôn thêm `std::ios::sync_with_stdio(false); std::cin.tie(nullptr);`.
  - Giữ đủ cả 5 tối ưu hằng số OI Wiki trong nhân đôi tiền tố, hoặc chuyển sang `sais` khi $`n \ge 10^6`$.

---

## 6. Bộ Bài Tập Chọn Lọc (Lộ Trình Luyện Tập Cá Nhân Hóa)

Toàn bộ 14 bài tập dưới đây trải rộng trên **Codeforces**, **Luogu** và **QOJ**, được hiệu chuẩn theo **Khoảng mục tiêu cốt lõi 1800–2000** của bạn và có **0 bài trùng lặp** với `solved_problem_ids` trong `data/cf_profile.json`.

### Tầng 1: Nền tảng / Khởi động (Dưới khoảng mục tiêu — Khóa chặt cơ chế)

| Nền tảng & Bài toán | Rating / Độ khó | Biến thể / Kỹ thuật con được kiểm tra | Gợi ý khởi đầu 1 dòng (không lộ lời giải) |
| --- | --- | --- | --- |
| [Luogu P3809 【模板】后缀排序](https://www.luogu.com.cn/problem/P3809) | 提高+/省选− (~1600–1700 CF) | Nhân đôi tiền tố tối ưu / SA-IS ở $`n \le 10^6`$ | Kiểm tra xem nhân đôi tiền tố đã dừng sớm khi `p == n` và lưu đệm `px[i] = rk[id[i]]` chưa, hoặc đo trực tiếp `sais`. |
| [Luogu P2408 不同子串个数](https://www.luogu.com.cn/problem/P2408) | 提高+/省选− (~1700 CF) | SA + mảng `height` Kasai / SAM đảo ngược | Mỗi hậu tố `sa[i]` đóng góp đúng `n - sa[i] + 1 - height[i]` xâu con hoàn toàn mới chưa từng xuất hiện ở `sa[i - 1]`. |
| [Codeforces EDU Suffix Array](https://codeforces.com/edu/course/2/lesson/2) | 1400–1800 CF (EDU không tính rating) | Nhân đôi, radix sort, tìm kiếm nhị phân trên `sa`, LCP | Hoàn thành các Bước 3–5 để rèn chắc biên tìm kiếm nhị phân trên `sa` và kỹ năng đếm xâu con theo `height` không lỗi mẫu. |

### Tầng 2: Khoảng mục tiêu cốt lõi (1800–2000 — Tăng trưởng Rating chính)

| Nền tảng & Bài toán | Rating / Độ khó | Biến thể / Kỹ thuật con được kiểm tra | Gợi ý khởi đầu 1 dòng (không lộ lời giải) |
| --- | --- | --- | --- |
| [Codeforces 427D — Match & Catch](https://codeforces.com/problemset/problem/427/D) | 1900 CF | SA hai xâu + kiểm tra duy nhất qua `height` kề nhau | Nối $`s_1 + \# + s_2`$ và tìm cặp hậu tố kề nhau thuộc hai xâu khác nhau có `height[i]` lớn hơn hẳn cả `height[i - 1]` lẫn `height[i + 1]`. |
| [Codeforces 802I — Fake News (hard)](https://codeforces.com/problemset/problem/802/I) | 1900 CF | SA + Ngăn xếp đơn điệu / Cây hậu tố SAM đảo ngược | Viết lại $`\sum_p \text{occ}(p)^2`$ qua tổng LCP mọi cặp (Mục 2.3) hoặc cộng $`(\text{len}[u] - \text{len}[\text{link}[u]]) \cdot \text{occ}[u]^2`$ trên các nút Cây hậu tố. |
| [Codeforces 873F — Forbidden Indices](https://codeforces.com/problemset/problem/873/F) | 2000 CF | Đảo xâu + SA + Ngăn xếp đơn điệu / DSU | Đảo ngược $S$ để vị trí *kết thúc* bị cấm trở thành vị trí *bắt đầu* bị cấm, sau đó gán trọng số 1 cho hậu tố hợp lệ và 0 cho hậu tố bị cấm. |
| [Luogu P4248 \[AHOI2013\] 差异](https://www.luogu.com.cn/problem/P4248) | 提高+/省选− (~2000 CF) | SA + Ngăn xếp đơn điệu / DP trên Cây hậu tố | Tách $`\sum_{i < j} (\text{len}(i) + \text{len}(j) - 2 \cdot \text{lcp}(i, j))`$ thành tổng độ dài dạng đóng trừ đi hai lần tổng mọi cực tiểu đoạn con của `height`. |

### Tầng 3: Vượt ngưỡng / Cấp độ Olympiad (2100–2900+ — Chuẩn NOI, ICPC & Đội tuyển Quốc gia)

| Nền tảng & Bài toán | Rating / Độ khó | Biến thể / Kỹ thuật con được kiểm tra | Gợi ý khởi đầu 1 dòng (không lộ lời giải) |
| --- | --- | --- | --- |
| [Luogu P2178 \[NOI2015\] 品酒大会](https://www.luogu.com.cn/problem/P2178) | 省选/NOI− (~2300 CF) | SA + DSU theo `height` giảm dần có trọng số âm | Gộp các chỉ số `sa` kề nhau theo `height` giảm dần, duy trì kích thước thành phần cùng `(max1, max2, min1, min2)` để xử lý tích số âm. |
| [Codeforces 1073G — Yet Another LCP Problem](https://codeforces.com/problemset/problem/1073/G) | 2400 CF | SA + RMQ $O(1)$ + Ngăn xếp đơn điệu / Cây hậu tố ảo | Sắp xếp $`A \cup B`$ theo `rk`, tính LCP kề nhau bằng Sparse Table, rồi quét trái-sang-phải và phải-sang-trái bằng ngăn xếp đơn điệu. |
| [Luogu P1117 \[NOI2016\] 优秀的拆分](https://www.luogu.com.cn/problem/P1117) | 省选/NOI− (~2400 CF) | SA xuôi & ngược + RMQ + Kỹ thuật điểm chốt của Jin Ce | Duyệt nửa chu kỳ $L$ và xét hai bội liên tiếp của $L$ bằng `lcp` xuôi và `lcs` ngược để dùng mảng hiệu đếm mọi khối `AA` bắt đầu/kết thúc tại từng vị trí. |
| [Codeforces 666E — Forensic Examination](https://codeforces.com/problemset/problem/666/E) | 2600 CF | Cây hậu tố tổng quát (SAM đảo ngược) + Gộp cây phân đoạn | Định vị $`S[p_l \dots p_r]`$ bằng nâng nhị phân trên Cây hậu tố, sau đó truy vấn cây phân đoạn đã gộp của nút đó trên đoạn chỉ số xâu $`[l, r]`$. |
| [Luogu P4094 \[HEOI2016/TJOI2016\] 字符串](https://www.luogu.com.cn/problem/P4094) | NOI/NOI+/CTS (~2600 CF) | SA + RMQ + Tìm kiếm nhị phân + Cây phân đoạn bền vững | Tìm kiếm nhị phân độ dài đáp án `mid`, tìm đoạn `sa` có $`\text{lcp} \ge \text{mid}`$ quanh `rk[c]`, rồi truy vấn Chairman Tree xem có giá trị `sa` nào nằm trong $`[a, b - \text{mid} + 1]`$. |
| [QOJ #6419 — Baby's First Suffix Array Problem](https://qoj.ac/problem/6419) | ICPC Nanjing 2020 (~2500–2700 CF) | SA + LCP + Cấu trúc dữ liệu đoạn ngoại tuyến | Liên hệ thứ hạng hậu tố của một xâu con bên trong một đoạn con với phép so sánh LCP tới hậu tố biên và đếm số hậu tố nhỏ hơn trong cửa sổ cho phép. |
| [QOJ #16469 — Inversion of Suffix Array](https://qoj.ac/problem/16469) | JAG Summer Camp 2025 (~2600+ CF) | Phân tích cấu trúc SA trên lũy thừa tuần hoàn $`S^K`$ | Quan sát cách các hậu tố của $`S^K`$ có cùng số dư modulo $`\lvert S \rvert`$ tự sắp xếp đơn điệu một khi phép so sánh vượt qua chu kỳ tuần hoàn. |

---

## 7. Trích Dẫn Nguồn Gốc

### 7.1 OI Wiki (Tài liệu tham khảo chính)

- OI Wiki — Suffix Array (后缀数组): `https://oi-wiki.org/string/sa/`
- OI Wiki — Suffix Tree (后缀树): `https://oi-wiki.org/string/suffix-tree/`
- OI Wiki — Suffix Automaton (后缀自动机): `https://oi-wiki.org/string/sam/`
- OI Wiki — Suffix Balanced Tree (后缀平衡树): `https://oi-wiki.org/string/suffix-balanced-tree/`
- OI Wiki — Cartesian Tree (笛卡尔树): `https://oi-wiki.org/ds/cartesian-tree/`

### 7.2 Luận văn & Nghiên cứu Đội tuyển Quốc gia Trung Quốc (国家集训队论文 / NOI & IOI China)

1. **Xu Zhilei (许智磊), 2004:** *《后缀数组》*, IOI 2004 国家集训队论文.
2. **Luo Suiqian (罗穗骞), 2009:** *《后缀数组——处理字符串的有力工具》*, IOI 2009 国家集训队论文.
3. **Ge Nong (农革), Sen Zhang, Wai Hong Chan, 2009 / 2011:** *Linear Suffix Array Construction by Almost Pure Induced-Sorting* (DCC 2009) & *Two Efficient Algorithms for Linear Time Suffix Array Construction*, *IEEE Transactions on Computers*, 60(10):1471–1484 (2011).
4. **Chen Lijie (陈立杰), 2012:** *《后缀自动机》*, NOI 2012 冬令营 (WC) 讲稿.
5. **Zhang Tianyang (张天扬), 2015:** *《后缀自动机及其应用》*, 2015 国家集训队论文.
6. **Liu Yanyi (刘研绎), 2015:** *《后缀自动机在字典树上的拓展》*, 2015 国家集训队论文.
7. **Jin Ce (金策), 2017:** *《字符串算法选讲》*, NOI 2017 冬令营 (WC) 讲稿.

### 7.3 Nền tảng bài tập chính thức (Codeforces, Luogu, QOJ)

- Codeforces API & Problemset: `https://codeforces.com/apiHelp`, `https://codeforces.com/edu/course/2/lesson/2`, `https://codeforces.com/problemset/problem/427/D`, `https://codeforces.com/problemset/problem/802/I`, `https://codeforces.com/problemset/problem/873/F`, `https://codeforces.com/problemset/problem/1073/G`, `https://codeforces.com/problemset/problem/666/E`
- Luogu: `https://www.luogu.com.cn/problem/P3809`, `https://www.luogu.com.cn/problem/P2408`, `https://www.luogu.com.cn/problem/P4248`, `https://www.luogu.com.cn/problem/P2178`, `https://www.luogu.com.cn/problem/P1117`, `https://www.luogu.com.cn/problem/P4094`
- QOJ: `https://qoj.ac/problem/6419`, `https://qoj.ac/problem/16469`

### 7.4 Đối chiếu quốc tế & Bài báo nền tảng

- **Manber, U. & Myers, G. (1990 / 1993):** *Suffix Arrays: A New Method for On-Line String Searches*, SODA 1990 / *SIAM J. Comput.* 22(5):935–948.
- **Ukkonen, E. (1995):** *On-line construction of suffix trees*, *Algorithmica* 14(3):249–260.
- **Kasai, T., Lee, G., Arimura, H., Arikawa, S., & Park, K. (2001):** *Linear-Time Longest-Common-Prefix Computation in Suffix Arrays and Its Applications*, CPM 2001, LNCS 2089:181–192.
- **Kärkkäinen, J. & Sanders, P. (2003 / 2006):** *Simple Linear Work Suffix Array Construction*, ICALP 2003 / *JACM* 53(6):918–936.
- **CP-Algorithms:** `https://cp-algorithms.com/string/suffix-array.html`, `https://cp-algorithms.com/string/suffix-tree-ukkonen.html`, `https://cp-algorithms.com/string/suffix-automaton.html`
- **USACO Guide:** `https://usaco.guide/adv/suffix-array`, `https://usaco.guide/adv/string-suffix`
- **Ghi chú nghiên cứu gốc:** [suffix-tree-and-suffix-array.md](../research/suffix-tree-and-suffix-array.md)
