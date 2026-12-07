# Ghi chú nghiên cứu nguồn sơ cấp: Hiệu ứng Einstellung và các phương pháp giảm thiểu

> **Chủ đề:** Hiệu ứng Einstellung (cơ giới hóa tư duy / khuôn mẫu tư duy cố hữu) — nền tảng khoa học nhận thức, cơ chế chú ý, các chiến lược giảm thiểu dựa trên bằng chứng và ứng dụng trực tiếp trong lập trình thi đấu (OI / ICPC / Codeforces).
> **Bối cảnh hồ sơ mục tiêu:** `Raiden_Shougun` (Codeforces Expert, Rating `1764`, Dải luyện tập khuyến nghị `1800–2000`, Ngôn ngữ ưu tiên `C++23`, Các thẻ mạnh nhất: `greedy` (29), `math` (25), `constructive algorithms` (18); Các thẻ cốt lõi yếu: `segment trees` (0), `shortest paths` (1), `bitmasks` (2), `dsu` (2), `graphs` (5); Kết quả không AC chủ đạo: `WRONG_ANSWER` (52/126 lượt nộp)).

---

## 1. Cầu nối khái niệm: Vì sao hiệu ứng Einstellung quan trọng trong giải bài toán thuật toán

**Hiệu ứng Einstellung** (bắt nguồn từ tiếng Đức *Einstellung*, nghĩa là "thái độ", "thiết lập" hoặc "khuôn mẫu tư duy") là một thiên kiến nhận thức trong đó một lược đồ giải pháp quen thuộc đã được kích hoạt sẽ cản trở việc phát hiện ra một lời giải đơn giản hơn, tối ưu hơn hoặc khác biệt về mặt cấu trúc — ngay cả khi người giải tin một cách có ý thức rằng mình đang tìm kiếm các phương án thay thế (Luchins, 1942; Bilalić, McLeod, & Gobet, 2008a, 2010).

Trong lập trình thi đấu, hiệu ứng Einstellung là nguyên nhân hàng đầu dẫn đến chuỗi `WRONG_ANSWER`, tình trạng quá mức kỹ thuật (over-engineering) gây `TIME_LIMIT_EXCEEDED`, và bế tắc trong kỳ thi:

- **Neo đậu tham lam (Greedy Anchoring):** Người giải có bản năng `greedy` mạnh (như `Raiden_Shougun` với 29 bài tham lam đã giải) dễ áp dụng theo phản xạ các khuôn mẫu sắp xếp tối ưu cục bộ cho những bài toán thực chất đòi hỏi **tham lam hối hận (regret greedy)**, **quy hoạch động (DP)** hoặc **kiểm chứng bằng lập luận hoán đổi (exchange-argument verification)**.
- **Cố định theo chiều thời gian xuôi (Forward-Time Fixation):** Các bài toán xóa động trên đồ thị hoặc mảng dễ kích hoạt những cấu trúc dữ liệu trực tuyến nặng nề (như Link-Cut Trees hoặc cấu trúc có hoàn tác), trong khi **DSU ngoại tuyến đảo ngược thời gian (reverse-time offline DSU)** giải quyết bài toán trong thời gian gần tuyến tính.
- **Cố định đồ thị đơn tầng (Single-Layer Graph Fixation):** Các bài toán đường đi ngắn nhất có ràng buộc trạng thái (như miễn phí cạnh, thay đổi trọng số) thường dẫn đến việc chắp vá sai lệch trên Dijkstra chuẩn thay vì mở rộng gọn gàng sang **đồ thị không gian trạng thái / đồ thị phân tầng (state-space / layered-graph expansion)**.
- **Quá mức kỹ thuật ("Có búa thấy gì cũng là đinh"):** Các cấu trúc dữ liệu nặng vừa luyện tập gần đây (như Cây phân đoạn hoặc Heavy-Light Decomposition) chiếm đoạt sự chú ý ở những bài toán có thể giải bằng bất biến đơn giản, mảng cộng dồn hoặc tính đối xứng kiến thiết.

| Hiện tượng nhận thức | Cơ chế tâm lý học gốc | Biểu hiện trong lập trình thi đấu | Biện pháp đối phó OI / CP cốt lõi |
| --- | --- | --- | --- |
| Quy trình cơ giới hóa (Luchins, 1942) | Lặp lại $`B - A - 2C`$ khiến người giải mù mờ trước $`A - C`$ | Tái sử dụng khuôn mẫu greedy/DP quen thuộc bất chấp ràng buộc đã đổi | Đọc lại đề theo ràng buộc trước & chứng minh lập luận hoán đổi ([OI Wiki — Greedy](https://oi-wiki.org/basic/greedy/)) |
| Chiếm đoạt chú ý (Bilalić et al., 2008a) | Lược đồ kích hoạt đầu tiên chiếm giữ ánh nhìn & trí nhớ làm việc | Nhìn chằm chằm vào một DP $`O(n^2)`$ hoặc bất biến greedy sai trong khi bỏ qua manh mối chưa dùng | Danh sách kiểm tra cưỡng bức nhận thức & chuyển bài (ủ ý tưởng) |
| Tính cố định chức năng (Duncker, 1945) | Giới hạn một công cụ vào vai trò kinh điển của nó | Xem DSU chỉ là "liên thông đồ thị tĩnh" thay vì công cụ xóa ngoại tuyến đảo ngược thời gian | Tái cấu trúc biểu diễn ([OI Wiki — DSU](https://oi-wiki.org/ds/dsu/)) |
| Đóng kết sớm (Croskerry, 2003) | Chấp nhận giả thuyết hợp lý đầu tiên mà không phản chứng | Cài đặt một lời giải greedy có vẻ đúng mà không thử phản ví dụ (tỷ lệ `WRONG_ANSWER` cao) | Kiểm thử ngẫu nhiên tự động với vét cạn / 对拍 ([OI Wiki — Common Tricks](https://oi-wiki.org/contest/common-tricks/)) |

---

## 2. Nguồn ưu tiên #1: OI Wiki (`https://oi-wiki.org/`)

Các trang OI Wiki đã kiểm chứng dưới đây cung cấp định nghĩa thuật toán chuẩn mực, khung chứng minh và quy chuẩn phòng ngừa sai sót giúp hiện thực hóa trực tiếp các thực hành chống Einstellung trong OI / ICPC:

### 2.1 Thuật toán Tham lam & Kỷ luật chứng minh (Phá vỡ cố định trực giác)

- **Nguồn:** [OI Wiki — Greedy (贪心)](https://oi-wiki.org/basic/greedy/)
- **Các điểm chuẩn mực cốt lõi:**
  - Thuật toán tham lam mô phỏng một chủ thể ra quyết định cận thị chọn phương án tối ưu cục bộ ở mỗi bước; tham lam là một trường hợp đặc biệt chặt chẽ của Quy hoạch động, đòi hỏi đồng thời **cấu trúc con tối ưu (optimal substructure)** và **tính chất chọn tham lam (greedy-choice property)**.
  - **Yêu cầu chứng minh chống Einstellung:** OI Wiki cảnh báo rõ ràng rằng trực giác tham lam thường thất bại ở các trường hợp biên hoặc khi ràng buộc thay đổi nhẹ, đồng thời yêu cầu kiểm chứng tính đúng đắn bằng hai phương pháp hình thức trước khi lập trình:
    1. **Lập luận hoán đổi (交换论证 / 邻项交换):** Chứng minh mọi lời giải tối ưu $`S^*`$ đều có thể biến đổi thành lời giải tham lam $`S_G`$ thông qua một dãy hữu hạn các phép hoán đổi phần tử kề mà không làm xấu đi hàm mục tiêu.
    2. **Quy nạp toán học (数学归纳法):** Chứng minh tính tối ưu cho trường hợp cơ sở $`n = 1`$ và chứng minh tính bảo toàn từ $`n`$ lên $`n + 1`$.
  - **Hai mô thức kinh điển:**
    - *Sắp xếp ngoại tuyến (Offline Sorting):* Rút ra hàm so sánh thứ tự yếu nghiêm ngặt bằng biến đổi đại số từ phép hoán đổi phần tử kề (tuyệt đối không học thuộc khóa sắp xếp giữa các bài).
    - *Hàng đợi ưu tiên trực tuyến / Tham lam hối hận (反悔贪心):* Khi lựa chọn cục bộ có thể trở nên kém tối ưu về sau, duy trì một đống (heap) cho phép thu hồi và thay thế các quyết định tạm thời.

### 2.2 Thuật toán Kiến thiết (Phá vỡ sự phụ thuộc khuôn mẫu)

- **Nguồn:** [OI Wiki — Constructive Algorithms (构造)](https://oi-wiki.org/basic/constructive/)
- **Các điểm chuẩn mực cốt lõi:**
  - Các bài toán kiến thiết cố tình không có khuôn mẫu thuật toán tái sử dụng được và tưởng thưởng **quan sát cấu trúc** thay vì khớp mẫu.
  - Quy trình chống cố định được OI Wiki khuyến nghị: khảo sát các bộ dữ liệu nhỏ ($`n = 1, 2, 3, 4`$) bằng tay, phân tích cách lời giải mở rộng khi $`n`$ tăng, và kiểm tra các bất biến (tính chẵn lẻ, đối xứng, chặn bậc, phân tích nhị phân hoặc mở rộng quy nạp).

### 2.3 Nền tảng Quy hoạch động (Thoát khỏi khuôn mẫu tham lam thất bại)

- **Nguồn:** [OI Wiki — Basic Dynamic Programming (动态规划基础)](https://oi-wiki.org/dp/basic/)
- **Các điểm chuẩn mực cốt lõi:**
  - Hình thức hóa **cấu trúc con tối ưu (最优子结构)**, **tính không hậu hiệu / tính chất Markov (无后效性)**, và **bài toán con gối nhau (重叠子问题)**.
  - **Bước chuyển chống Einstellung:** Bất cứ khi nào một lập luận hoán đổi tham lam sinh ra phản ví dụ (chứng tỏ có hậu hiệu giữa các quyết định), hãy chuyển hướng có hệ thống sang DP bằng cách mã hóa thông tin tối thiểu cần thiết vào trạng thái để khôi phục tính không hậu hiệu.

### 2.4 Cấu trúc tập rời nhau — DSU (Phá vỡ cố định thời gian xuôi & phép xóa)

- **Nguồn:** [OI Wiki — Disjoint Set Union (并查集)](https://oi-wiki.org/ds/dsu/)
- **Các điểm chuẩn mực cốt lõi:**
  - Với nén đường đi (path compression) và gộp theo hạng/kích thước (union by rank/size), $`m`$ thao tác gộp/tìm trên $`n`$ phần tử chạy trong thời gian khấu hao $`O(m \cdot \alpha(n))`$, trong đó $`\alpha(n)`$ là hàm Ackermann ngược.
  - **Phép chuyển đổi chống Einstellung:** DSU chuẩn hỗ trợ *thêm* cạnh/đỉnh nhưng không hỗ trợ *xóa*. Khi bài toán cho dãy phép xóa tuần tự kèm truy vấn liên thông ngoại tuyến, việc đảo ngược dòng thời gian biến phép xóa thành phép thêm, thu gọn một bài toán có vẻ như đồ thị động về DSU $`O((n + m) \alpha(n))`$.

### 2.5 Đường đi ngắn nhất & Mở rộng không gian trạng thái (Phá vỡ cố định đồ thị đơn tầng)

- **Nguồn:** [OI Wiki — Shortest Path (最短路)](https://oi-wiki.org/graph/shortest-path/)
- **Các điểm chuẩn mực cốt lõi:**
  - Dijkstra với đống nhị phân giải bài toán đường đi ngắn nhất trọng số không âm trong $`O((n + m) \log n)`$; 0-1 BFS giải đồ thị trọng số $`\{0, 1\}`$ trong $`O(n + m)`$.
  - **Phép chuyển đổi chống Einstellung:** Khi chi phí đường đi phụ thuộc vào các ràng buộc bổ sung (như miễn phí tối đa $`k`$ cạnh, trừ cạnh lớn nhất và cộng cạnh nhỏ nhất), tránh sửa đổi chắp vá phép nới lỏng (relaxation) của Dijkstra; thay vào đó hãy nâng đồ thị lên **đồ thị không gian trạng thái (đồ thị phân tầng)** $`G' = (V \times \mathcal{S}, E')`$ để tính đúng đắn của Dijkstra chuẩn được bảo toàn nguyên vẹn.

### 2.6 Cây phân đoạn (Tránh cả lạm dụng lẫn bỏ sót)

- **Nguồn:** [OI Wiki — Segment Tree (线段树)](https://oi-wiki.org/ds/seg/)
- **Các điểm chuẩn mực cốt lõi:**
  - Duy trì các phép gộp vị nhóm (monoid) có tính kết hợp trên đoạn với cập nhật điểm/đoạn trong $`O(\log n)`$ mỗi thao tác và $`O(n)`$ thời gian dựng.
  - **Cân bằng chống Einstellung:** Nắm rõ yêu cầu đại số của vị nhóm giúp tránh cả *quá mức kỹ thuật* (dùng Cây phân đoạn khi mảng cộng dồn tĩnh hoặc mảng hiệu đã đủ trong $`O(1)`$) lẫn *nhận diện thiếu* (bỏ sót các trạng thái có thể gộp trên đoạn).

### 2.7 Kỹ thuật thi đấu phổ biến & Lỗi thường gặp (Vận hành kiểm thử ngẫu nhiên / 对拍)

- **Nguồn:**
  - [OI Wiki — Common Tricks (常见技巧)](https://oi-wiki.org/contest/common-tricks/)
  - [OI Wiki — Common Mistakes (常见错误)](https://oi-wiki.org/contest/common-mistakes/)
- **Các điểm chuẩn mực cốt lõi:**
  - **Kiểm thử ngẫu nhiên tự động (Stress Testing / 对拍):** Ghép cặp một bộ giải vét cạn chậm nhưng chắc chắn đúng (`bf.cpp`) với thuật toán nhanh ứng viên (`sol.cpp`) trên các bộ dữ liệu nhỏ sinh ngẫu nhiên (`gen.cpp`) qua vòng lặp shell (`diff`). Đây là một bộ máy phản chứng khách quan, phi nhận thức giúp phá vỡ thiên kiến xác nhận chỉ trong vài giây.
  - **Các bẫy cứng nhắc/cài đặt phổ biến:** Quên kiểm tra thứ tự yếu nghiêm ngặt trong hàm so sánh tùy biến của `std::sort` (gây `RUNTIME_ERROR`), quên xóa trạng thái toàn cục giữa nhiều bộ test, và tràn số nguyên ở các tích trung gian.

---

## 3. Nguồn ưu tiên #2: Kỷ yếu Đội tuyển Quốc gia Trung Quốc (国家集训队论文)

Các bài báo đã kiểm chứng của Đội tuyển Quốc gia Trung Quốc (IOI/NOI China) dưới đây hệ thống hóa một cách hình thức **thay đổi biểu diễn, chuyển đổi mô thức và các kỹ thuật mô hình hóa chống cố định** trong lập trình thi đấu:

| Tác giả | Năm | Tên bài báo (国家集训队论文) | Nguyên lý chống Einstellung cốt lõi & Đóng góp lý thuyết |
| --- | --- | --- | --- |
| 石润婷 (Shi Runting) | 1999 | *《隐蔽化、多维化、开放化──论当今信息学竞赛中数学建模的灵活性》* | Phân tích lý do khớp mẫu một-một cứng nhắc thất bại trên các bài toán ẩn giấu ("ngụy trang"), đa chiều và mở; đề xuất trừu tượng hóa linh hoạt trước khi chọn thuật toán. |
| 戴德承 (Dai Decheng) | 2002 | *《退一步海阔天空——“目标转化思想”的若干应用》* | Hình thức hóa **Chuyển đổi mục tiêu (目标转化)**: khi mục tiêu trực tiếp gây bế tắc, hãy nới lỏng, đảo ngược hoặc tái phát biểu mục tiêu (như chặt nhị phân bài toán quyết định, mục tiêu phụ trợ) để mở khóa cấu trúc đơn giản hơn. |
| 许智磊 (Xu Zhilei) | 2003 | *《浅谈补集转化思想在统计问题中的应用》* | Hình thức hóa **Chuyển đổi phần bù (补集转化 / 正难则反)** trong bài toán đếm và thống kê: thay việc đếm trực tiếp phức tạp các trạng thái hợp lệ bằng $`\lvert \mathcal{U} \rvert - \lvert \overline{\mathcal{A}} \rvert`$ để né các ràng buộc chằng chịt. |
| 胡伯涛 (Hu Botao) | 2007 | *《最小割模型在信息学竞赛中的应用》* | Minh họa thay đổi biểu diễn liên miền: ánh xạ các bài toán lợi nhuận/phụ thuộc/chọn nhị phân tưởng như không liên quan về mô hình mạng **Bao đóng trọng số lớn nhất (Maximum-Weight Closure)** và **Lát cắt nhỏ nhất (Minimum Cut)**. |
| 周冬 (Zhou Dong) | 2008 | *《两极相通——浅析最大—最小定理在信息学竞赛中的应用》* | Thống nhất các phép chuyển đổi gốc–đối ngẫu (Max-Flow Min-Cut, Định lý König, Định lý Dilworth), chỉ ra cách chuyển sang bài toán đối ngẫu phá vỡ bế tắc ở góc nhìn gốc. |
| 蒋凌宇 (Jiang Lingyu) | 2021 | *《信息学竞赛中构造题的常用解题方法》* | Hệ thống hóa tư duy giải bài kiến thiết chống khuôn mẫu: bất biến/bán bất biến, tính đối xứng, quy giản đệ quy, quy nạp và nhiễu cục bộ. |
| 邓明扬 (Deng Mingyang) | 2021 | *《一类调整算法在信息学竞赛中的应用》* | Hình thức hóa **Thuật toán điều chỉnh (调整法)**: xuất phát từ một cấu hình chưa hợp lệ hoặc chưa tối ưu rồi áp dụng các phép hoán đổi/tăng cường cục bộ đơn điệu cho đến khi đạt tối ưu — nền tảng lý thuyết đằng sau tham lam hối hận và chứng minh matroid/hoán đổi. |
| 丁晓漫 (Ding Xiaoman) | 2021 | *《再探线性规划对偶在信息学竞赛中的应用》* | Mở rộng đối ngẫu quy hoạch tuyến tính (LP duality) để chuyển đổi có hệ thống các bài toán tối ưu có ràng buộc về đường đi ngắn nhất đối ngẫu, luồng trên mạng hoặc kỹ thuật độ dốc / tham lam hối hận. |

---

## 4. Tài liệu sơ cấp về Khoa học nhận thức & Tâm lý học của Hiệu ứng Einstellung

### 4.1 Phát hiện nền tảng: Thí nghiệm Bình nước của Luchins (1942, 1959)

- **Nguồn sơ cấp:**
  - Luchins, A. S. (1942). *Mechanization in problem solving: The effect of Einstellung*. Psychological Monographs, 54(6), i–95. DOI: `https://doi.org/10.1037/h0093502`
  - Luchins, A. S., & Luchins, E. H. (1959). *Rigidity of behavior: A variational approach to the effect of Einstellung*. University of Oregon Books.
- **Thiết kế thí nghiệm:** Người tham gia đong một thể tích mục tiêu $`T`$ bằng ba bình có dung tích $`(A, B, C)`$:
  - **Các bài toán tạo hiệu ứng Einstellung (Bài 1–5):** Đều giải được bằng công thức ba bình $`T = B - A - 2C`$ (ví dụ: $`A = 21, B = 127, C = 3 \implies T = 100`$; $`A = 18, B = 43, C = 10 \implies T = 5`$).
  - **Các bài toán kiểm tra then chốt (Bài 6–7, 10–11):** Giải được bằng *cả* công thức cơ giới cồng kềnh $`B - A - 2C`$ lẫn công thức trực tiếp một bước $`A - C`$ hoặc $`A + C`$ (ví dụ: $`A = 23, B = 49, C = 3 \implies T = 20`$, nơi $`23 - 3 = 20`$ cho kết quả ngay lập tức).
  - **Bài toán dập tắt (Extinction problem — Bài 8):** $`A = 28, B = 76, C = 3 \implies T = 25`$. Ở đây $`B - A - 2C = 76 - 28 - 6 = 42 \ne 25`$ **thất bại hoàn toàn**; chỉ có $`A - C = 25`$ là đúng.
- **Kết quả thực nghiệm:**
  - **81%** sinh viên đã qua 5 bài khởi động tiếp tục dùng công thức cơ giới $`B - A - 2C`$ ở các bài kiểm tra then chốt, trong khi **100%** nhóm đối chứng không khởi động nhận ra ngay lời giải trực tiếp $`A \pm C`$.
  - Khoảng **64%** người trong nhóm khởi động không giải nổi bài toán dập tắt (Bài 8) trong thời gian quy định, hoàn toàn bị chặn không nhìn thấy $`28 - 3 = 25`$ do lược đồ quen thuộc đã ức chế việc quan sát trực tiếp.
  - **Can thiệp *"Don't be blind!"*:** Thêm một lời cảnh báo tường minh (*"Don't be blind!"*) trước các bài kiểm tra then chốt làm giảm tỷ lệ cơ giới hóa **hơn một nửa** — chứng minh rằng các tín hiệu siêu nhận thức tường minh giúp phá vỡ một phần Einstellung, dù một nhóm thiểu số đáng kể vẫn bị cố định ngay cả khi đã được cảnh báo.

### 4.2 Tính cố định chức năng: Duncker (1945)

- **Nguồn sơ cấp:** Duncker, K. (1945). *On problem-solving* (L. S. Lees, Trans.). Psychological Monographs, 58(5), i–113. DOI: `https://doi.org/10.1037/h0093599`
- **Cơ chế cốt lõi:** **Tính cố định chức năng (Functional fixedness)** là một biểu hiện gần gũi của khuôn mẫu tư duy, trong đó trải nghiệm trước đây về chức năng kinh điển của một vật thể (ví dụ: hộp đinh ghim đóng vai trò *vật chứa* trong Bài toán Cây nến) ngăn cản người giải tái biểu diễn nó cho một chức năng mới (*giá đỡ nến*). Trong giải bài toán thuật toán, tính cố định chức năng xuất hiện khi người giải chỉ nhìn cấu trúc dữ liệu qua API sách giáo khoa (như DSU = liên thông tĩnh, heap = trích xuất top-$`k`$) thay vì một công cụ đại số hoặc trạng thái khả nghịch.

### 4.3 Chuyên môn cao không tạo miễn dịch: Bilalić, McLeod, & Gobet (2008a, 2008b, 2010)

- **Nguồn sơ cấp:**
  - Bilalić, M., McLeod, P., & Gobet, F. (2008a). *Why good thoughts block better ones: The mechanism of the pernicious Einstellung (set) effect*. Cognition, 108(3), 652–661. DOI: `https://doi.org/10.1016/j.cognition.2008.05.005`
  - Bilalić, M., McLeod, P., & Gobet, F. (2008b). *Inflexibility of experts—Reality or myth? Quantifying the Einstellung effect in chess masters*. Cognitive Psychology, 56(2), 73–102. DOI: `https://doi.org/10.1016/j.cogpsych.2007.02.001`
  - Bilalić, M., McLeod, P., & Gobet, F. (2010). *The mechanism of the Einstellung (set) effect: A pervasive source of cognitive bias*. Current Directions in Psychological Science, 19(2), 111–115. DOI: `https://doi.org/10.1177/0963721410363571`
- **Thiết kế thí nghiệm & Cơ chế theo dõi chuyển động mắt (Eye-Tracking):**
  - Các kỳ thủ cờ vua đẳng cấp cao (Candidate Masters, Masters và International Masters) được đưa một thế cờ có hai lời giải:
    1. Một đòn **chiếu hết ngạt (smothered mate) quen thuộc trong 5 nước** (lời giải Einstellung, liên quan đến các ô $`f7, g8, g5`$).
    2. Một đòn **chiếu hết ít quen thuộc hơn nhưng ngắn hơn hẳn trong 3 nước** (lời giải tối ưu, liên quan đến các ô $`b2, h6, h7, g7`$).
  - **Phát hiện #1 (Nghịch lý chuyên gia):** Ngay cả các chuyên gia mạnh cũng chịu hiệu ứng Einstellung nặng nề; trong định lượng năm 2008b, hiệu năng thực tế của chuyên gia giảm khoảng **một độ lệch chuẩn trình độ đầy đủ** (tương đương ~200–300 điểm Elo) khi lược đồ quen thuộc xuất hiện so với bàn cờ đối chứng đã loại bỏ mô-típ chiếu hết ngạt.
  - **Phát hiện #2 (Chiếm đoạt chú ý — Cơ chế cốt lõi):** Theo dõi chuyển động mắt cho thấy **ngay cả khi các kỳ thủ khẳng định bằng lời rằng họ đang tích cực tìm đòn chiếu hết ngắn hơn**, ánh nhìn của họ vẫn bị khóa chặt vào các ô hỗ trợ đòn chiếu hết ngạt 5 nước vừa tìm thấy, và dành rất ít thời gian dừng mắt ở các ô của lời giải 3 nước.
  - **Kết luận lý thuyết:** Hiệu ứng Einstellung **không** đơn thuần là sự lười biếng hay thiếu nỗ lực suy nghĩ; nó là một **bộ lọc chú ý từ trên xuống (top-down attentional filter) ngoài ý muốn** được điều khiển bởi các lược đồ trong trí nhớ dài hạn (khối/khuôn mẫu), làm lệch việc lấy mẫu tri giác về phía các đặc trưng xác nhận giả thuyết có sẵn.

### 4.4 Hình thức hóa bế tắc & các cơ chế giảm thiểu

#### 4.4.1 Lý thuyết Thay đổi biểu diễn (Ohlsson, 1992)

- **Nguồn sơ cấp:** Ohlsson, S. (1992). *Information-processing explanations of insight and related phenomena*. In M. T. Keane & K. J. Gilhooly (Eds.), Advances in the Psychology of Thinking (Vol. 1, pp. 1–44). Harvester-Wheatsheaf.
- **Cơ chế:** Bế tắc (impasse) phát sinh khi biểu diễn tinh thần đang kích hoạt $`R_0`$ ánh xạ bài toán vào một không gian toán tử $`\mathcal{O}(R_0)`$ không chứa đường đi hợp lệ tới đích (hoặc chỉ chứa các đường đi kém tối ưu). Phá vỡ Einstellung đòi hỏi **tái cấu trúc** $`R_0 \to R_1`$ thông qua ba toán tử:
  1. **Khai thác sâu (Elaboration):** Đưa vào các thông tin đề bài bị bỏ sót (trong CP: đọc lại mọi ràng buộc, như $`n \le 20`$, "cây", hay "trọng số $`\ge 0`$").
  2. **Nới lỏng ràng buộc (Constraint Relaxation):** Loại bỏ các giả định ngầm tự đặt ra không có trong đề bài (trong CP: bỏ giả định "phải xử lý truy vấn trực tuyến" hoặc "phải xử lý theo thứ tự thời gian xuôi").
  3. **Phân rã khối (Chunk Decomposition):** Tách rời các khuôn mẫu tri giác/thuật toán gắn chặt thành các thành phần sơ cấp (trong CP: phân rã Dijkstra thành phép nới lỏng trên không gian trạng thái thay vì mặc định "đồ thị = các đỉnh đầu vào").

#### 4.4.2 Ủ ý tưởng & Quên có chọn lọc (Sio & Ormerod, 2009)

- **Nguồn sơ cấp:** Sio, U. N., & Ormerod, T. C. (2009). *Does incubation enhance problem solving? A meta-analytic review*. Psychological Bulletin, 135(1), 94–120. DOI: `https://doi.org/10.1037/a0014212`
- **Phát hiện:** Phân tích tổng hợp trên 117 nghiên cứu xác nhận hiệu ứng ủ ý tưởng (incubation) có ý nghĩa thống kê tích cực, mạnh nhất khi:
  - Có một **giai đoạn chuẩn bị đủ dài** trước khi tạm nghỉ (người giải đã chạm tới bế tắc thực sự).
  - Khoảng thời gian ủ ý tưởng được lấp đầy bằng một **nhiệm vụ đòi hỏi nhận thức thấp** (cho phép mức kích hoạt của khuôn mẫu tư duy đang chiếm chỗ suy giảm thông qua **quên có chọn lọc / suy giảm cố định**, mà không làm cạn kiệt trí nhớ làm việc).
- **Ứng dụng trong CP:** Trong kỳ thi Codeforces kéo dài 2 giờ, áp dụng **đồng hồ giới hạn bế tắc cứng 15–20 phút** — chuyển sang bài khác hoặc nghỉ tái lập 2 phút khi bị kẹt trên một hướng tiếp cận — cho phép lược đồ đang chiếm đoạt chú ý suy giảm để các manh mối mới đi vào trí nhớ làm việc khi quay lại.

#### 4.4.3 Chiến lược Cưỡng bức nhận thức (Croskerry, 2003)

- **Nguồn sơ cấp:** Croskerry, P. (2003). *Cognitive forcing strategies in clinical decision-making*. Annals of Emergency Medicine, 41(1), 110–120. DOI: `https://doi.org/10.1067/mem.2003.22`
- **Cơ chế:** Các điểm ngắt siêu nhận thức có chủ đích được cam kết trước (quy tắc "nếu–thì") buộc Hệ thống 2 (System 2) kiểm toán phân tích trước khi chốt một khớp mẫu của Hệ thống 1 (System 1):
  - *Câu hỏi cưỡng bức phổ quát:* "Có mô hình thay thế nào khác giải thích cùng các ràng buộc này không?"
  - *Yêu cầu phản chứng:* Chủ động cố gắng đánh gãy giả thuyết đầu tiên của chính mình (như dựng phản ví dụ nhỏ hoặc chạy stress test) trước khi cài đặt.

#### 4.4.4 Luyện tập xen kẽ so với Luyện tập theo khối (Rohrer & Taylor, 2007)

- **Nguồn sơ cấp:** Rohrer, D., & Taylor, K. (2007). *The shuffling of mathematics practice problems boosts learning*. Instructional Science, 35(6), 481–498. DOI: `https://doi.org/10.1007/s11251-007-9015-8`
- **Cơ chế:** **Luyện tập theo khối (Blocked practice)** (giải liên tiếp 15 bài Segment Tree, hoặc giải các danh sách bài hiển thị sẵn thẻ) tạo ra một dạng *Einstellung trong lúc luyện tập* vì người giải không bao giờ thực hành **lựa chọn chiến lược** — mà chỉ thực hành thực thi chiến lược. **Luyện tập xen kẽ (Interleaved practice — xáo trộn, ẩn thẻ)** tạo cảm giác khó hơn lúc luyện ("độ khó có ích" / *desirable difficulty*) nhưng cải thiện vượt trội khả năng chuyển giao kiến thức và phân biệt chiến lược trong điều kiện thi cử.

#### 4.4.5 Mô hình kích hoạt định lượng của Einstellung & các biện pháp giảm thiểu

Ta có thể hình thức hóa cuộc cạnh tranh chú ý được mô tả bởi Bilalić et al. (2008a, 2010) và Ohlsson (1992) dưới dạng hàm softmax chọn lược đồ trên tập các biểu diễn bài toán ứng viên $`R_i \in \mathcal{R}`$:

```math
P(\text{attend to } R_i \mid x, t) = \frac{\exp\!\left(\beta \cdot \left(A_i(t) + \lambda \cdot S(R_i, x)\right)\right)}{\sum_{j} \exp\!\left(\beta \cdot \left(A_j(t) + \lambda \cdot S(R_j, x)\right)\right)}
```

trong đó:

- $`A_i(t)`$ là mức kích hoạt tồn dư của lược đồ quen thuộc $`R_i`$ tại thời điểm $`t`$ (bị đẩy cao bởi việc lặp lại/mồi gần đó như trong thí nghiệm Luchins 1942),
- $`S(R_i, x)`$ là độ tương đồng đặc trưng bề mặt giữa bài toán $`x`$ và lược đồ $`R_i`$,
- $`\beta > 0`$ là nhiệt độ nghịch đảo (cao hơn dưới áp lực thời gian kỳ thi, làm sắc nét thêm trạng thái khóa cứng).

Mỗi chiến lược giảm thiểu dựa trên bằng chứng tác động trực tiếp vào một thành phần riêng biệt của phương trình này:

1. **Ủ ý tưởng / Chuyển bài (Sio & Ormerod, 2009):** Làm suy giảm $`A_{\text{old}}(t) \leftarrow A_{\text{old}}(t_0) e^{-\gamma \Delta t}`$, giảm khóa cứng.
2. **Nới lỏng ràng buộc / Thay đổi biểu diễn (Ohlsson, 1992):** Mở rộng tập ứng viên $`\mathcal{R}`$ bằng cách sinh ra các biểu diễn khác biệt về cấu trúc $`R_{\text{dual}}, R_{\text{rev}}, R_{\text{layered}}`$.
3. **Cưỡng bức nhận thức & Kiểm thử phản ví dụ (Croskerry, 2003; OI Wiki):** Phạt trực tiếp một $`R_{\text{old}}`$ sai bằng cách chứng minh $`R_{\text{old}}`$ bất khả thi ($`A_{\text{old}} \to -\infty`$).
4. **Luyện tập xen kẽ, ẩn thẻ (Rohrer & Taylor, 2007):** Ngăn các đỉnh kích hoạt nhân tạo ở $`A_i(0)`$ và huấn luyện trọng số phân biệt $`\lambda`$ dựa trên bất biến cấu trúc thay vì từ khóa bề mặt.

---

## 5. Nguồn ưu tiên #3: Tập bài tập ứng viên chưa giải được tuyển chọn (Codeforces, Luogu, QOJ)

Tất cả mã bài Codeforces dưới đây đã được **kiểm tra nghiêm ngặt đối chiếu với `data/cf_profile.json` (`solved_problem_ids`) với 0% trùng lặp**. Mỗi bài toán được chọn riêng vì nó giăng một bẫy Einstellung kinh điển và đòi hỏi một bước thay đổi biểu diễn cụ thể, đồng thời nhắm đúng dải luyện tập `1800–2000` và các thẻ cốt lõi yếu (`dsu`, `shortest paths`, `graphs`, `segment trees`) của `Raiden_Shougun`.

### 5.1 Nền tảng / Khởi động (Cố định cơ chế chống rập khuôn)

| Nền tảng & Bài toán | Rating / Độ khó | Bẫy Einstellung được kích hoạt | Bước thay đổi biểu diễn cần thiết |
| --- | --- | --- | --- |
| [Codeforces 722C — Destroying Array](https://codeforces.com/problemset/problem/722/C) | CF `1600` | Cố định xóa theo thời gian xuôi (cố tách đoạn trực tuyến bằng cây nặng) | Xử lý ngoại tuyến đảo ngược thời gian + DSU (gộp thay vì tách) |
| [Codeforces 1336A — Linova and Kingdom](https://codeforces.com/problemset/problem/1336/A) | CF `1600` | Cố định DP trên cây từ trên xuống / tham lam ngây thơ chỉ theo độ sâu | Tái phát biểu theo đóng góp: xếp hạng đỉnh theo $`\text{depth}[u] - \text{sz}[u]`$ |
| [Luogu P1197 — [JSOI2008] 星球大战](https://www.luogu.com.cn/problem/P1197) | Luogu 提高+/省选− (~CF `1700`) | Cố định bài toán liên thông đồ thị xóa đỉnh động | Đảo ngược dòng thời gian (时光倒流) biến phá hủy đỉnh thành kích hoạt DSU |

### 5.2 Dải mục tiêu cốt lõi (`1800–2000` & Các bài chuẩn chuyển đổi mô thức)

| Nền tảng & Bài toán | Rating / Độ khó | Bẫy Einstellung được kích hoạt | Bước thay đổi biểu diễn cần thiết |
| --- | --- | --- | --- |
| [Luogu P4568 — [JLOI2011] 飞行路线](https://www.luogu.com.cn/problem/P4568) | Luogu 提高+/省选− (~CF `1800`) | Sửa đổi phép nới lỏng cạnh trên Dijkstra đơn tầng theo kiểu tham lam | Mở rộng không gian trạng thái thành đồ thị $`(k+1)`$-tầng + Dijkstra chuẩn |
| [Codeforces 1601B — Frog Traveler](https://codeforces.com/problemset/problem/1601/B) | CF `1900` | DP/BFS ngây thơ $`O(n^2)`$ qua mọi đoạn độ cao nhảy tới được | Đường đi ngắn nhất đoạn–đến–điểm bằng BFS kèm con trỏ chưa thăm / DSU hoặc tối ưu đồ thị Cây phân đoạn |
| [Luogu P2949 — [USACO09OPEN] Work Scheduling G](https://www.luogu.com.cn/problem/P2949) | Luogu 提高+/省选− (~CF `1900`) | Tham lam bất khả nghịch chỉ theo lợi nhuận hoặc hạn chót | Tham lam hối hận (反悔贪心) với min-heap loại bỏ công việc đã nhận có lợi nhuận thấp nhất |
| [Codeforces 1343E — Weights Distributing](https://codeforces.com/problemset/problem/1343/E) | CF `2100` | Xem $`a \to b \to c`$ như hai đường đi ngắn nhất độc lập | Phân rã cấu trúc tại đỉnh giao $`x`$ + 3 lần BFS + gán trọng số qua mảng cộng dồn đã sắp xếp |
| [Codeforces 1271D — Portals](https://codeforces.com/problemset/problem/1271/D) | CF `2100` | Tham lam theo thời gian xuôi phòng thủ lâu đài ngay lập tức | Quy giản về cổng dịch chuyển cuối cùng khả dụng + tham lam hối hận (hoặc DP ngược) |

### 5.3 Nâng cao / Cấp độ Olympiad (Chống Einstellung sâu & Đối ngẫu / Điều chỉnh)

| Nền tảng & Bài toán | Rating / Độ khó | Bẫy Einstellung được kích hoạt | Bước thay đổi biểu diễn cần thiết |
| --- | --- | --- | --- |
| [Codeforces 1100E — Andrew and Taxi](https://codeforces.com/problemset/problem/1100/E) | CF `2200` | Tư duy trực tiếp về tập cung phản hồi nhỏ nhất (NP-hard trong trường hợp tổng quát) | Chuyển đổi mục tiêu: chặt nhị phân trọng số cạnh đảo lớn nhất + kiểm tra DAG bằng sắp xếp topo |
| [Codeforces 865D — Buy Low Sell High](https://codeforces.com/problemset/problem/865/D) | CF `2400` | DP $`O(n^2)`$ hoặc tham lam đỉnh–đáy ngây thơ | Tham lam hối hận / Slope Trick bằng min-heap đẩy hai bản sao giá bán để cho phép hoán đổi dây chuyền |
| [Codeforces 1473E — Minimum Path](https://codeforces.com/problemset/problem/1473/E) | CF `2400` | Cố gắng theo dõi chính xác cạnh `max` và `min` dọc theo đường đi | Nới lỏng ràng buộc: cho phép chọn *bất kỳ* cạnh nào để trừ và *bất kỳ* cạnh nào để nhân đôi trong Dijkstra phân tầng 4 trạng thái (tối ưu hóa tự động chọn đúng max và min thực) |
| [Luogu P3620 — [APIO/CTSC2007] 数据备份](https://www.luogu.com.cn/problem/P3620) | Luogu 省选/NOI− (~CF `2300`) | DP $`O(nk)`$ bị TLE hoặc tham lam cặp kề ngây thơ bị WA | Tham lam hối hận + danh sách liên kết đôi gộp $`d_i \leftarrow d_{l(i)} + d_{r(i)} - d_i`$ |
| [QOJ #6546 — Greedy Bipartite Matching](https://qoj.ac/problem/6546) | Universal Cup / Petrozavodsk Winter 2023 (~CF `2400+`) | Mặc định cặp ghép tham lam ngây thơ hoặc luồng cực đại chuẩn là đủ | Khai thác bất biến cấu trúc của các thứ tự ghép cặp tham lam |
| [QOJ #8232 — Yet Another Shortest Path Query](https://qoj.ac/problem/8232) | ICPC Hangzhou Regional / Universal Cup (~CF `2300+`) | Chạy đường đi ngắn nhất cho từng truy vấn hoặc dùng cấu trúc dữ liệu tĩnh nặng | Đánh chỉ số lại cấu trúc / phân rã đường đi ngắn nhất ngoại tuyến |

---

## 6. Nguồn ưu tiên #4: Đối chiếu quốc tế

- **USACO Guide — Greedy Algorithms with Sorting & Stress Testing:** Đối chiếu kỷ luật lập luận hoán đổi và quy trình kiểm thử ngẫu nhiên tự động (`https://usaco.guide/general/debugging-general` và `https://usaco.guide/silver/greedy-sorting`).
- **CP-Algorithms — Disjoint Set Union & Dijkstra on Sparse Graphs:** Đối chiếu cận độ phức tạp Ackermann ngược và mô hình hóa đường đi ngắn nhất trên không gian trạng thái (`https://cp-algorithms.com/data_structures/disjoint_set_union.html` và `https://cp-algorithms.com/graph/dijkstra_sparse.html`).

---

## 7. Tổng hợp trích dẫn nguồn sơ cấp đã kiểm chứng

1. **OI Wiki:**
   - `https://oi-wiki.org/basic/greedy/`
   - `https://oi-wiki.org/basic/constructive/`
   - `https://oi-wiki.org/dp/basic/`
   - `https://oi-wiki.org/ds/dsu/`
   - `https://oi-wiki.org/ds/seg/`
   - `https://oi-wiki.org/graph/shortest-path/`
   - `https://oi-wiki.org/contest/common-tricks/`
   - `https://oi-wiki.org/contest/common-mistakes/`
2. **Kỷ yếu Đội tuyển Quốc gia Trung Quốc (国家集训队论文):**
   - 石润婷 (1999), *《隐蔽化、多维化、开放化──论当今信息学竞赛中数学建模的灵活性》*
   - 戴德承 (2002), *《退一步海阔天空——“目标转化思想”的若干应用》*
   - 许智磊 (2003), *《浅谈补集转化思想在统计问题中的应用》*
   - 胡伯涛 (2007), *《最小割模型在信息学竞赛中的应用》*
   - 周冬 (2008), *《两极相通——浅析最大—最小定理在信息学竞赛中的应用》*
   - 蒋凌宇 (2021), *《信息学竞赛中构造题的常用解题方法》*
   - 邓明扬 (2021), *《一类调整算法在信息学竞赛中的应用》*
   - 丁晓漫 (2021), *《再探线性规划对偶在信息学竞赛中的应用》*
3. **Tài liệu sơ cấp Khoa học nhận thức & Tâm lý học:**
   - Luchins, A. S. (1942), *Mechanization in problem solving: The effect of Einstellung*, Psychological Monographs, 54(6), i–95 (`https://doi.org/10.1037/h0093502`).
   - Duncker, K. (1945), *On problem-solving*, Psychological Monographs, 58(5), i–113 (`https://doi.org/10.1037/h0093599`).
   - Luchins, A. S., & Luchins, E. H. (1959), *Rigidity of behavior: A variational approach to the effect of Einstellung*, University of Oregon Books.
   - Ohlsson, S. (1992), *Information-processing explanations of insight and related phenomena*, Advances in the Psychology of Thinking, Vol. 1, pp. 1–44.
   - Croskerry, P. (2003), *Cognitive forcing strategies in clinical decision-making*, Annals of Emergency Medicine, 41(1), 110–120 (`https://doi.org/10.1067/mem.2003.22`).
   - Rohrer, D., & Taylor, K. (2007), *The shuffling of mathematics practice problems boosts learning*, Instructional Science, 35(6), 481–498 (`https://doi.org/10.1007/s11251-007-9015-8`).
   - Bilalić, M., McLeod, P., & Gobet, F. (2008a), *Why good thoughts block better ones: The mechanism of the pernicious Einstellung (set) effect*, Cognition, 108(3), 652–661 (`https://doi.org/10.1016/j.cognition.2008.05.005`).
   - Bilalić, M., McLeod, P., & Gobet, F. (2008b), *Inflexibility of experts—Reality or myth? Quantifying the Einstellung effect in chess masters*, Cognitive Psychology, 56(2), 73–102 (`https://doi.org/10.1016/j.cogpsych.2007.02.001`).
   - Sio, U. N., & Ormerod, T. C. (2009), *Does incubation enhance problem solving? A meta-analytic review*, Psychological Bulletin, 135(1), 94–120 (`https://doi.org/10.1037/a0014212`).
   - Bilalić, M., McLeod, P., & Gobet, F. (2010), *The mechanism of the Einstellung (set) effect: A pervasive source of cognitive bias*, Current Directions in Psychological Science, 19(2), 111–115 (`https://doi.org/10.1177/0963721410363571`).
