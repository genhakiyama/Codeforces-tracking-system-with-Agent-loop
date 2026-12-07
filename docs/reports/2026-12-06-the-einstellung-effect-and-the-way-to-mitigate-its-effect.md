# Hiệu ứng Einstellung và các chiến lược giảm thiểu dựa trên bằng chứng trong Lập trình thi đấu

> **Hồ sơ mục tiêu:** `Raiden_Shougun` — Codeforces Expert (`1764`, Max `1764`), Dải luyện tập khuyến nghị `1800–2000`, Ngôn ngữ ưu tiên `C++23 (GCC 14-64, msys2)`
> **Ghi chú nghiên cứu nguồn sơ cấp:** [the-einstellung-effect-and-the-way-to-mitigate-its-effect.md](../research/the-einstellung-effect-and-the-way-to-mitigate-its-effect.md)
> **Phạm vi:** Nền tảng khoa học nhận thức của hiệu ứng Einstellung (khuôn mẫu tư duy / cơ giới hóa tư duy), mô hình hóa hình thức cạnh tranh chú ý, các khung chứng minh chống cố định từ OI Wiki và Đội tuyển Quốc gia Trung Quốc (国家集训队), cài đặt tham chiếu `C++23` kèm hệ thống kiểm thử ngẫu nhiên phản chứng tự động (stress test / 对拍), và lộ trình luyện tập 14 bài chưa giải được tuyển chọn trên Codeforces, Luogu và QOJ.

---

## 1. Bối cảnh tổng quan & Cá nhân hóa

**Hiệu ứng Einstellung** (tiếng Đức nghĩa là "thái độ" hoặc "khuôn mẫu tư duy") là một thiên kiến nhận thức phổ biến, trong đó một lược đồ giải pháp quen thuộc đã được kích hoạt sẽ chặn đứng việc phát hiện ra một lời giải đơn giản hơn, tối ưu hơn hoặc khác biệt về mặt cấu trúc — ngay cả khi người giải tin một cách có ý thức rằng mình đang tìm kiếm phương án thay thế (Luchins, 1942; Bilalić, McLeod, & Gobet, 2008a, 2010). Quan trọng hơn, các nghiên cứu thực nghiệm theo dõi chuyển động mắt (eye-tracking) trên các kiện tướng cờ vua chứng minh rằng **chuyên môn cao không tạo miễn dịch trước Einstellung**: khả năng nhận diện mẫu mạnh thậm chí còn khuếch đại lực hút của lược đồ hợp lý đầu tiên, khiến hiệu năng của chuyên gia sụt giảm khoảng một độ lệch chuẩn đầy đủ (~200–300 điểm Elo) khi một mô-típ quen thuộc xuất hiện bên cạnh một lời giải phi chuẩn vượt trội hơn (Bilalić, McLeod, & Gobet, 2008b).

Đối với hồ sơ hiện tại của `Raiden_Shougun` (`1764`, tăng nhanh từ `1240` lên `1764` qua năm vòng liên tiếp và hiện đang tiến vào ngưỡng Candidate Master `1800–2000`), hiệu ứng Einstellung không phải là một chủ đề tâm lý học trừu tượng — nó giải thích trực tiếp ba điểm nghẽn lớn nhất thể hiện trong dữ liệu nộp bài:

1. **Neo đậu vào các thẻ mạnh (`greedy` = 29, `math` = 25, `constructive algorithms` = 18):**
   Các lược đồ nhanh nhất và được củng cố mạnh nhất của bạn là lập luận `greedy` tối ưu cục bộ và các quan sát đại số trực tiếp. Ở dải `1400–1700`, bản năng này giúp bạn giải rất nhanh (bao gồm Hạng 154 tại Codeforces Round 1137 Div. 2). Tuy nhiên, ở dải `1800–2200`, người ra đề cố tình tạo ra các **mồi nhử Einstellung (Einstellung decoys)** có bề ngoài giống hệt bài tham lam hoặc mô phỏng chuẩn, nhưng lại vi phạm tính chất chọn tham lam hoặc che giấu một phép biến đổi đảo ngược thời gian / không gian trạng thái.
2. **Đóng kết sớm & Tỷ lệ `WRONG_ANSWER` cao (`52` WA so với `61` OK trên `126` lượt nộp):**
   Hơn `41%` lượt nộp của bạn nhận `WRONG_ANSWER`, so với chỉ `4` `TIME_LIMIT_EXCEEDED` và `4` `RUNTIME_ERROR`. Trong lý thuyết quyết định nhận thức, phân phối kết quả này là dấu hiệu kinh điển của **Đóng kết sớm (Premature Closure)** (Croskerry, 2003): chấp nhận heuristic hợp lý đầu tiên và lao thẳng vào cài đặt `C++23` mà không thực hiện phản chứng hình thức (chứng minh lập luận hoán đổi hoặc kiểm thử ngẫu nhiên tự động với vét cạn / 对拍).
3. **Tính cố định chức năng ở các thẻ cốt lõi yếu (`segment trees` = 0, `shortest paths` = 1, `bitmasks` = 2, `dsu` = 2, `graphs` = 5):**
   Vì các cấu trúc cốt lõi này có mức kích hoạt nền thấp trong quá trình luyện tập gần đây, **Tính cố định chức năng (Functional Fixedness)** (Duncker, 1945) thu hẹp cách bạn nhìn nhận chúng khi chúng *thực sự* xuất hiện: DSU chỉ được xem hẹp như "liên thông đồ thị tĩnh" thay vì công cụ xử lý xóa ngoại tuyến đảo ngược thời gian; Dijkstra chỉ được nhìn như "đường đi ngắn nhất trên mạng đường bộ một tầng" thay vì bộ tối ưu **không gian trạng thái / đồ thị phân tầng** tổng quát.

| Chỉ số hồ sơ (`Raiden_Shougun`) | Dữ liệu quan sát | Chế độ lỗi Einstellung tương ứng | Biện pháp giảm thiểu trọng tâm trong báo cáo |
| --- | --- | --- | --- |
| Thẻ chủ đạo | `greedy` (29), `math` (25), `constructive` (18) | Neo đậu tham lam & lựa chọn cục bộ bất khả nghịch | Kỷ luật chứng minh lập luận hoán đổi & Tham lam hối hận (反悔贪心) |
| Kết quả không AC chủ đạo | `WRONG_ANSWER` (52/126 = `41.3%`) | Đóng kết sớm & thiên kiến xác nhận | Danh sách kiểm tra cưỡng bức nhận thức & bộ công cụ `C++23` 对拍 tự động |
| Thẻ cốt lõi ít luyện | `segment trees` (0), `shortest paths` (1), `dsu` (2) | Tính cố định chức năng & cố định đồ thị đơn tầng | DSU đảo ngược thời gian, Dijkstra phân tầng & luyện tập xen kẽ ẩn thẻ |
| Dải Rating mục tiêu | `1800–2000` (Expert lên Candidate Master) | Khóa cứng khi bế tắc dưới áp lực kỳ thi 2 giờ | Đồng hồ giới hạn bế tắc 15–20 phút (ủ ý tưởng) & lộ trình chuyển đổi mô thức |

---

## 2. Trực giác tiến triển (Phân tích theo hướng gợi ý trước)

### 2.1 Vì sao "cố gắng suy nghĩ mạnh hơn" lại thất bại: Từ bình nước, bàn cờ vua đến phòng thi

Trong **Thí nghiệm Bình nước của Luchins (1942)**, người tham gia giải năm bài khởi động đong thể tích mục tiêu $`T`$ từ ba bình $`(A, B, C)`$, tất cả đều giải được bằng quy trình cơ giới $`T = B - A - 2C`$. Sang các bài kiểm tra then chốt — nơi tồn tại lối tắt hai bình tầm thường $`A - C`$ hoặc $`A + C`$ — có tới **81%** người tham gia đã qua khởi động vẫn máy móc thực hiện quy trình cồng kềnh $`B - A - 2C`$ (so với **0%** ở nhóm đối chứng không khởi động). Tệ hơn nữa, ở *bài toán dập tắt* ($`A = 28, B = 76, C = 3, T = 25`$), nơi $`B - A - 2C = 42 \ne 25`$ thất bại hoàn toàn, **64%** người trong nhóm khởi động không nhìn ra $`28 - 3 = 25`$ trong thời gian quy định.

Nhiều thập kỷ sau, **Bilalić, McLeod, & Gobet (2008a, 2008b)** đã giải mã *nguyên nhân* bằng công nghệ theo dõi chuyển động mắt trên các kiện tướng cờ vua. Trước một thế cờ có cả đòn **chiếu hết ngạt (smothered mate) quen thuộc trong 5 nước** lẫn một đòn **chiếu hết 3 nước** ít quen thuộc hơn, các kiện tướng phát hiện đòn 5 nước trước hầu như luôn bỏ lỡ đòn 3 nước. Điều cốt yếu là ngay cả khi khẳng định bằng lời rằng mình đang tích cực tìm đòn chiếu hết ngắn hơn, điểm dừng mắt của họ vẫn dính chặt một cách vô thức vào các ô của đòn chiếu hết ngạt.

**Nhận thức cốt lõi cho Lập trình thi đấu:** Một khi não bộ kích hoạt một lược đồ đầu tiên có vẻ hợp lý $`R_0`$ (như "sắp xếp theo hạn chót", "duy trì thành phần liên thông động trực tuyến", "theo dõi cạnh max bên trong Dijkstra"), $`R_0`$ đóng vai trò như một **bộ lọc chú ý từ trên xuống**. Đọc lại đề bài *qua lăng kính của* $`R_0`$ không giúp thoát khỏi cái bẫy — bạn buộc phải chủ động cưỡng bức một bước **Thay đổi biểu diễn (Representational Change)** $`R_0 \to R_1`$ (Ohlsson, 1992).

### 2.2 Ba nghiên cứu tình huống thuật toán theo hướng gợi ý trước

Để vận hành hóa tư duy chống Einstellung, hãy đi qua ba cái bẫy kinh điển ở mức `1600–2400` theo trình tự nghiêm ngặt **Quan sát -> Thay đổi biểu diễn -> Cơ chế đầy đủ**.

#### Tình huống A: Phá vỡ neo đậu tham lam (Buy Low Sell High / Work Scheduling)

- **Phát biểu bài toán:** Cho $`n`$ mức giá cổ phiếu theo ngày $`p_1, p_2, \dots, p_n`$, mỗi ngày bạn có thể mua 1 cổ phiếu, bán 1 cổ phiếu (nếu đang giữ ít nhất 1), hoặc không làm gì. Hãy tối đa hóa tổng lợi nhuận.
- **Cái bẫy Einstellung ($`R_0`$):** "Ghép tham lam mỗi ngày với mức giá cao hơn kế tiếp", hoặc "mua ở cực tiểu địa phương và bán ở cực đại địa phương".
  - *Phản ví dụ bác bỏ:* Xét $`p = [1, 2, 100]`$. Mua ở $`1`$ và bán ở $`2`$ cho lợi nhuận $`1`$, khiến bạn không thể bán lại chính cổ phiếu đó ở mức $`100`$ (lợi nhuận tối ưu là $`99`$, hoặc nếu $`p = [1, 2, 3, 100]`$, mua ở $`1, 2`$ và bán ở $`3, 100`$ cho $`(3 - 1) + (100 - 2) = 100`$).
- **Gợi ý 1 (Quan sát):** Nếu bạn tạm bán một cổ phiếu mua ở giá $`p_i`$ vào ngày $`j`$ để thu lợi nhuận $`p_j - p_i`$, rồi sau đó gặp mức giá còn cao hơn $`p_k > p_j`$, thì *lợi nhuận biên tăng thêm* khi hủy giao dịch bán tại $`p_j`$ để bán tại $`p_k`$ là bao nhiêu?
- **Gợi ý 2 (Thay đổi biểu diễn — Tham lam hối hận / 反悔贪心):** Chú ý hằng đẳng thức khử liên tiếp $`(p_k - p_j) + (p_j - p_i) = p_k - p_i`$. Hủy giao dịch bán tại $`p_j`$ hoàn toàn tương đương về mặt đại số với việc **mua một cổ phiếu giả (dummy share)** ở giá $`p_j`$ rồi bán nó ở giá $`p_k`$!
- **Cơ chế đầy đủ:** Duy trì một min-heap chứa các mức giá mua khả dụng (thật hoặc giả). Ở ngày $`i`$ với giá $`p_i`$, nếu phần tử nhỏ nhất trong heap $`m < p_i`$, cộng $`p_i - m`$ vào đáp án, loại bỏ $`m`$, và đẩy $`p_i`$ vào heap **hai lần** (một bản sao giả làm quyền hủy giao dịch bán vừa thực hiện, và một bản sao thật biểu diễn cổ phiếu mới có thể mua vào ngày $`i`$); ngược lại chỉ đẩy $`p_i`$ một lần. Tổng độ phức tạp thời gian: $`O(n \log n)`$.

#### Tình huống B: Phá vỡ cố định xóa theo thời gian xuôi (Phá hủy mảng / đồ thị động)

- **Phát biểu bài toán:** Cho một mảng gồm $`n`$ số nguyên không âm (hoặc đồ thị có $`n`$ đỉnh). Các phần tử bị phá hủy lần lượt theo một hoán vị cho trước. Sau mỗi lần phá hủy, hãy in ra tổng lớn nhất của một đoạn liên tiếp còn lại (hoặc số thành phần liên thông còn lại).
- **Cái bẫy Einstellung ($`R_0`$):** Xử lý truy vấn tuần tự theo chiều thời gian xuôi. Việc tách một đoạn liên tiếp hoặc cắt liên thông đồ thị trực tuyến dễ kích hoạt các lược đồ cấu trúc dữ liệu nặng (`std::set` quản lý đoạn, Cây phân đoạn hoặc Link-Cut Trees).
- **Gợi ý 1 (Quan sát — Nới lỏng ràng buộc):** Đề bài có yêu cầu trả lời truy vấn $`t`$ trước khi đọc truy vấn $`t + 1`$ (trực tuyến) hay toàn bộ dãy phá hủy được cho trước từ đầu (ngoại tuyến)?
- **Gợi ý 2 (Thay đổi biểu diễn — Đảo ngược thời gian / 时光倒流):** Duyệt dãy phá hủy theo **thứ tự ngược** (từ $`t = n`$ về $`1`$). Mọi phép *xóa* trở thành phép *thêm* vào một cấu trúc ban đầu rỗng.
- **Cơ chế đầy đủ:** Duy trì một **DSU (Disjoint Set Union)** chuẩn lưu tổng của từng thành phần (hoặc số thành phần liên thông). Kích hoạt chỉ số $`x`$ sẽ gộp nó với các phần tử kề đã kích hoạt $`x - 1`$ và $`x + 1`$ trong thời gian khấu hao $`O(\alpha(n))`$, rút gọn toàn bộ bài toán về $`O(n \alpha(n))`$.

#### Tình huống C: Phá vỡ cố định đồ thị đơn tầng (Đường đi ngắn nhất có ràng buộc)

- **Phát biểu bài toán:** Cho đồ thị vô hướng có trọng số cạnh không âm $`w(e)`$, định nghĩa chi phí của một đường đi $`P`$ là:

```math
\text{cost}(P) = \sum_{e \in P} w(e) - \max_{e \in P} w(e) + \min_{e \in P} w(e)
```

Tìm chi phí nhỏ nhất từ đỉnh $`1`$ đến mọi đỉnh $`v`$.

- **Cái bẫy Einstellung ($`R_0`$):** Cố gắng lưu bộ `(dist, current_max, current_min)` bên trong Dijkstra chuẩn. Cách này phá vỡ cấu trúc con tối ưu vì một tiền tố dài hơn nhưng chứa cạnh `max` lớn hơn có thể vượt mặt một tiền tố ngắn hơn ở các bước sau.
- **Gợi ý 1 (Quan sát — Phân rã khối):** Vì sao hàm mục tiêu không có tính cộng? Chỉ vì `max` và `min` phụ thuộc toàn cục vào cả đường đi. Điều gì xảy ra nếu ta **nới lỏng** ràng buộc và cho phép bạn *tự do chọn* bất kỳ một cạnh nào trên đường đi để trừ bỏ (trọng số $`0`$) và bất kỳ một cạnh nào để nhân đôi (trọng số $`2w(e)`$)?
- **Gợi ý 2 (Thay đổi biểu diễn — Nới lỏng ràng buộc + Mở rộng không gian trạng thái):** Khi tối tiểu hóa, bạn sẽ *không bao giờ* thu được chi phí tốt hơn việc trừ đúng cạnh lớn nhất thực sự và nhân đôi đúng cạnh nhỏ nhất thực sự — do đó giá trị nhỏ nhất của bài toán nới lỏng bằng chính xác giá trị nhỏ nhất của bài toán gốc!
- **Cơ chế đầy đủ:** Xây dựng đồ thị phân tầng 4 trạng thái trên $`(u, \text{used\_sub}, \text{used\_add}) \in V \times \{0, 1\} \times \{0, 1\}`$. Với mỗi cạnh gốc $`(u, v, w)`$, cho phép các phép chuyển giữ nguyên mặt nạ bit (chi phí $`w`$), bật `used_sub` (chi phí $`0`$), bật `used_add` (chi phí $`2w`$), hoặc bật đồng thời cả hai (chi phí $`w`$, xử lý đường đi gồm đúng 1 cạnh). Dijkstra chuẩn chạy trong $`O((n + m) \log n)`$.

### 2.3 Quy trình thi đấu chống Einstellung gồm 5 bước

1. **Kiểm toán ràng buộc trước khi lên ý tưởng:** Ghi nhận $`n, m, k`$, tính trực tuyến/ngoại tuyến và tính đơn điệu *trước khi* đọc phần cốt truyện.
2. **Phản chứng tường minh (Điểm kích hoạt cưỡng bức của Croskerry):** Trước khi viết bất kỳ dòng code greedy hay DP nào, dành 2 phút chủ động tìm phản ví dụ cỡ $`n \le 5`$.
3. **Danh sách kiểm tra xoay trục biểu diễn:** Nếu bế tắc sau `10` phút, kiểm tra có hệ thống năm phép biến đổi trực giao: *Đảo ngược thời gian*, *Phần bù (正难则反)*, *Chặt nhị phân đáp án*, *Không gian trạng thái phân tầng*, và *Đối ngẫu / Đếm theo đóng góp*.
4. **Đồng hồ giới hạn bế tắc cứng 15–20 phút (Ủ ý tưởng):** Nếu không có tiến triển cấu trúc nào sau `15–20` phút trên một lược đồ, chuyển sang bài khác (hoặc tạm rời màn hình 2 phút) để mức kích hoạt tồn dư của lược đồ cũ suy giảm (Sio & Ormerod, 2009).
5. **Kiểm thử ngẫu nhiên tự động (对拍):** Sau khi cài đặt một lời giải greedy hoặc cấu trúc dữ liệu không tầm thường, chạy một bộ kiểm chứng vét cạn dài 15 dòng trên $`10^3`$ bộ test nhỏ ngẫu nhiên trước khi nộp bài.

---

## 3. Lý thuyết hình thức & Chứng minh

### 3.1 Mô hình nhận thức–tính toán của Einstellung và các biện pháp giảm thiểu

Dựa trên các phát hiện về cạnh tranh chú ý của **Bilalić, McLeod, & Gobet (2008a, 2010)** và Lý thuyết Thay đổi biểu diễn của **Ohlsson (1992)**, gọi $`\mathcal{R} = \{R_1, R_2, \dots, R_K\}`$ là tập các biểu diễn bài toán ứng viên trong trí nhớ dài hạn của người giải (như tham lam trực tiếp, DSU đảo ngược thời gian, Dijkstra phân tầng, đối ngẫu LP). Với đề bài $`x`$ tại thời điểm thi $`t`$, xác suất trí nhớ làm việc tập trung chú ý vào biểu diễn $`R_i`$ tuân theo cạnh tranh Boltzmann / softmax:

```math
P(\text{attend to } R_i \mid x, t) = \frac{\exp\!\left(\beta \cdot \left(A_i(t) + \lambda \cdot S(R_i, x)\right)\right)}{\sum_{j=1}^{K} \exp\!\left(\beta \cdot \left(A_j(t) + \lambda \cdot S(R_j, x)\right)\right)}
```

trong đó:

- $`A_i(t) \ge 0`$ là **mức kích hoạt tồn dư** của lược đồ $`R_i`$ tại thời điểm $`t`$, bị đẩy lên cao bởi sự lặp lại gần đó hoặc số lần giải lịch sử cao (như 5 bài bình nước khởi động của Luchins, hay 29 bài `greedy` đã giải của `Raiden_Shougun`);
- $`S(R_i, x) \in [0, 1]`$ là **độ tương đồng đặc trưng bề mặt** giữa bài toán $`x`$ và lược đồ $`R_i`$;
- $`\lambda > 0`$ là trọng số phân biệt đặt lên các manh mối cấu trúc của bài toán;
- $`\beta > 0`$ là **nhiệt độ nghịch đảo** (độ sắc nét của chú ý), tăng mạnh dưới áp lực thời gian kỳ thi và tải nhận thức.

**Mệnh đề 1 (Khóa cứng chú ý theo hàm mũ):**
Giả sử một lược đồ quen thuộc nhưng kém tối ưu $`R_{\text{old}}`$ có lợi thế kích hoạt $`\Delta A = A_{\text{old}}(t) - A_{\text{opt}}(t) > 0`$ so với biểu diễn tối ưu $`R_{\text{opt}}`$. Ngay cả khi biểu diễn tối ưu khớp với cấu trúc thực sự của bài toán tốt hơn một lượng $`\Delta S = S(R_{\text{opt}}, x) - S(R_{\text{old}}, x) > 0`$, hễ $`\Delta A > \lambda \cdot \Delta S`$, tỷ lệ chênh lệch xác suất chú ý thỏa mãn:

```math
\frac{P(\text{attend to } R_{\text{old}} \mid x, t)}{P(\text{attend to } R_{\text{opt}} \mid x, t)} = \exp\!\left(\beta \cdot \left(\Delta A - \lambda \cdot \Delta S\right)\right) \gg 1
```

*Hệ quả:* Tăng nỗ lực dưới áp lực thời gian làm tăng $`\beta`$, điều này **làm trầm trọng thêm** trạng thái khóa cứng thay vì giải tỏa nó — giải thích một cách toán học vì sao Bilalić et al. (2008a) quan sát thấy các kiện tướng cờ vua càng nhìn chằm chằm hơn vào các ô sai khi được thúc giục tìm nước đi tốt hơn.

**Hệ quả 1 (Các toán tử giảm thiểu trực giao):**
Phá vỡ trạng thái khóa cứng đòi hỏi tác động trực tiếp vào số mũ thay vì chỉ tăng $`\beta`$:

1. **Ủ ý tưởng / Chuyển bài (Sio & Ormerod, 2009):** Qua một khoảng nghỉ $`\Delta t`$ có đòi hỏi nhận thức thấp, mức kích hoạt tồn dư suy giảm theo hàm mũ $`A_{\text{old}}(t + \Delta t) = A_{\text{old}}(t) \cdot e^{-\gamma \Delta t}`$, thu hẹp $`\Delta A`$.
2. **Cưỡng bức nhận thức & Phản chứng (Croskerry, 2003; OI Wiki — Common Tricks):** Dựng một phản ví dụ duy nhất chứng minh $`R_{\text{old}}`$ bất khả thi, ép giá trị hữu dụng của nó về $`-\infty`$ và loại bỏ hoàn toàn khỏi mẫu số.
3. **Tái cấu trúc biểu diễn (Ohlsson, 1992):** Áp dụng *Khai thác sâu (Elaboration)*, *Nới lỏng ràng buộc (Constraint Relaxation)* hoặc *Phân rã khối (Chunk Decomposition)* đưa các biểu diễn chưa từng kích hoạt $`R_{\text{rev}}, R_{\text{dual}}, R_{\text{layered}}`$ vào $`\mathcal{R}`$.
4. **Luyện tập xen kẽ, ẩn thẻ (Rohrer & Taylor, 2007):** Loại bỏ các đỉnh kích hoạt nhân tạo ở $`A_i(0)`$ (do cày liên tiếp một thẻ theo khối gây ra) và tăng độ nhạy phân biệt $`\lambda`$ đối với các bất biến cấu trúc sâu thay vì từ khóa bề mặt.

### 3.2 Khung chứng minh 1: Lập luận hoán đổi, Thứ tự yếu nghiêm ngặt & Thuật toán điều chỉnh

Từ [OI Wiki — Greedy (贪心)](https://oi-wiki.org/basic/greedy/) và **邓明扬 (Deng Mingyang, 2021)**, *《一类调整算法在信息学竞赛中的应用》* (国家集训队论文), mọi giả thuyết tham lam đều phải vượt qua một phép **Lập luận hoán đổi (邻项交换 / 调整法)** hình thức trước khi cài đặt.

**Định lý 1 (Hoán đổi phần tử kề & Thứ tự yếu nghiêm ngặt):**
Gọi $`\Pi`$ là tập tất cả các hoán vị của $`n`$ phần tử nhằm cực tiểu hóa hàm mục tiêu $`f(\pi)`$. Giả sử tồn tại một quan hệ hai ngôi $`\prec`$ trên tập phần tử thỏa mãn:

1. **Ưu thế hoán đổi cục bộ:** Bất cứ khi nào hai phần tử kề nhau $`x, y`$ trong một hoán vị $`\pi`$ thỏa mãn $`y \prec x`$, việc hoán đổi chúng để tạo thành $`\pi'`$ thỏa mãn $`f(\pi') \le f(\pi)`$.
2. **Thứ tự yếu nghiêm ngặt (Strict Weak Ordering):** $`\prec`$ có tính phản xạ ngược ($`\neg(x \prec x)`$), bất đối xứng ($`x \prec y \implies \neg(y \prec x)`$), bắc cầu ($`x \prec y \land y \prec z \implies x \prec z`$), và quan hệ không so sánh được ($`x \sim y \iff \neg(x \prec y) \land \neg(y \prec x)`$) có tính bắc cầu.

Khi đó mọi hoán vị $`\pi_G`$ được sắp xếp không giảm theo $`\prec`$ đều tối ưu toàn cục.

*Chứng minh:* Gọi $`\pi^*`$ là một hoán vị tối ưu toàn cục có số cặp nghịch thế $`\operatorname{inv}_{\prec}(\pi^*) = \lvert \{(i, j) : i < j \land \pi^*_j \prec \pi^*_i\} \rvert`$ nhỏ nhất. Nếu $`\operatorname{inv}_{\prec}(\pi^*) > 0`$, chắc chắn tồn tại một cặp nghịch thế kề nhau $`(i, i+1)`$ với $`\pi^*_{i+1} \prec \pi^*_i`$. Hoán đổi chúng tạo ra $`\pi'`$ thỏa mãn $`f(\pi') \le f(\pi^*)`$ và $`\operatorname{inv}_{\prec}(\pi') = \operatorname{inv}_{\prec}(\pi^*) - 1`$, mâu thuẫn với tính nhỏ nhất của $`\operatorname{inv}_{\prec}(\pi^*)`$. Do đó $`\operatorname{inv}_{\prec}(\pi^*) = 0`$. Vì $`\prec`$ là thứ tự yếu nghiêm ngặt, mọi hoán vị có số cặp nghịch thế bằng 0 chỉ khác nhau ở các phép hoán đổi những phần tử kề không so sánh được, điều này bảo toàn $`f`$ theo tính đối xứng. Suy ra $`f(\pi_G) = f(\pi^*)`$. $`\blacksquare`$

**Định lý 2 (Tính chính xác của Tham lam hối hận cho bài toán Giao dịch cổ phiếu — CF 865D / 丁晓漫 2021):**
Trong bài toán giao dịch tối đa một cổ phiếu mỗi ngày trên dãy giá $`p_1, \dots, p_n`$, gọi $`H`$ là một min-heap khởi tạo rỗng. Với mỗi $`i = 1, \dots, n`$: nếu $`H`$ khác rỗng và $`\min(H) < p_i`$, cộng $`p_i - \min(H)`$ vào tổng lợi nhuận, loại bỏ $`\min(H)`$, và đẩy hai bản sao của $`p_i`$ vào $`H`$; ngược lại chỉ đẩy một bản sao của $`p_i`$. Khi đó tổng tích lũy bằng chính xác lợi nhuận cực đại có thể đạt được trong thời gian $`O(n \log n)`$.

*Chứng minh (Luồng trên mạng / Bất biến điều chỉnh):* Mô hình hóa bài toán như một mạng **Tuần hoàn chi phí cực đại / Luồng chi phí cực tiểu** (hoặc tương đương, bài toán đối ngẫu của quy hoạch tuyến tính cân bằng tồn kho, xem 丁晓漫 2021): ngày $`i`$ có một phép chuyển mua với chi phí $`-p_i`$ (tăng lượng cổ phiếu nắm giữ $`c_i \to c_i + 1`$) và một phép chuyển bán với chi phí $`+p_i`$ (giảm $`c_i \to c_i - 1`$), dưới ràng buộc $`c_i \ge 0`$. Bằng quy nạp theo $`i`$, đa tập $`H`$ duy trì chính xác đa tập các độ dốc biên (điểm gãy) của hàm giá trị lõm $`V_i(c)`$ biểu thị lợi nhuận tối đa sau ngày $`i`$ khi đang giữ $`c`$ cổ phiếu:

```math
V_i(c) = \max\left\{ V_{i-1}(c),\; V_{i-1}(c - 1) - p_i,\; V_{i-1}(c + 1) + p_i \right\}
```

Phép tích chập hàm lõm $`V_{i-1}`$ với hàm lợi ích bước đơn vị $`g_i(\Delta) = -p_i \Delta`$ với $`\Delta \in \{-1, 0, +1\}`$ chèn hai điểm gãy tại $`p_i`$ vào danh sách đã sắp xếp của các độ dốc biên âm (tăng $`c`$ thêm 1 làm dịch miền sang phải 1 đơn vị), và việc áp đặt biên $`c \ge 0`$ loại bỏ độ dốc dương sinh lời lớn nhất ngoài cùng bên trái $`\min(H)`$ bất cứ khi nào $`\min(H) < p_i`$, đồng thời cộng $`p_i - \min(H)`$ vào tung độ gốc $`V_i(0)`$. Nói cách khác, loại bỏ $`m = \min(H)`$ và đẩy hai bản sao của $`p_i`$ mã hóa hai lựa chọn tương lai loại trừ lẫn nhau:

1. Một bản sao của $`p_i`$ biểu diễn việc **hủy bỏ** giao dịch bán tại $`p_i`$ để bán lại ở mức giá sau $`p_k`$, cho tổng lãi ròng $`(p_i - m) + (p_k - p_i) = p_k - m`$;
2. Bản sao thứ hai của $`p_i`$ biểu diễn việc **thực sự mua** một cổ phiếu mới vào ngày $`i`$ để bán sau này.

Vì mỗi ngày thực hiện tối đa 1 phép pop và 2 phép push trên đống nhị phân có kích thước $`\le n + 1`$, tổng thời gian là $`O(n \log n)`$ và bộ nhớ là $`O(n)`$. $`\blacksquare`$

### 3.3 Khung chứng minh 2: Nới lỏng ràng buộc trong Đường đi ngắn nhất phân tầng

Từ **戴德承 (Dai Decheng, 2002)**, *《退一步海阔天空——“目标转化思想”的若干应用》* và [OI Wiki — Shortest Path (最短路)](https://oi-wiki.org/graph/shortest-path/), ta chứng minh tính chính xác của Tình huống C (CF 1473E).

**Định lý 3 (Tính chính xác của phép nới lỏng Trừ-Max / Cộng-Min):**
Cho $`G = (V, E, w)`$ là một đồ thị liên thông với $`w(e) \ge 0`$. Với mọi đường đi $`P`$ từ $`1`$ đến $`v`$ có $`|P| \ge 1`$, định nghĩa hàm mục tiêu chính xác $`F(P)`$ và hàm mục tiêu nới lỏng $`\tilde{F}(P, e_1, e_2)`$ với hai cạnh tùy chọn $`e_1, e_2 \in P`$ (cho phép $`e_1 = e_2`$):

```math
F(P) = \sum_{e \in P} w(e) - \max_{e \in P} w(e) + \min_{e \in P} w(e), \qquad \tilde{F}(P, e_1, e_2) = \sum_{e \in P} w(e) - w(e_1) + w(e_2)
```

Khi đó với mọi đỉnh $`v \ne 1`$:

```math
\min_{P : 1 \leadsto v} F(P) = \min_{P : 1 \leadsto v} \; \min_{e_1, e_2 \in P} \tilde{F}(P, e_1, e_2)
```

*Chứng minh:*
- **Chiều $`\ge`$:** Với mọi đường đi $`P`$ từ $`1`$ đến $`v`$, đặt $`e_{\max} = \arg\max_{e \in P} w(e)`$ và $`e_{\min} = \arg\min_{e \in P} w(e)`$. Vì $`e_{\max}, e_{\min} \in P`$ là một lựa chọn hợp lệ cho cặp $`(e_1, e_2)`$, ta có ngay $`\min_{e_1, e_2 \in P} \tilde{F}(P, e_1, e_2) \le \tilde{F}(P, e_{\max}, e_{\min}) = F(P)`$.
- **Chiều $`\le`$:** Ngược lại, với *mọi* đường đi $`P`$ và *mọi* cặp $`e_1, e_2 \in P`$, ta có $`w(e_1) \le \max_{e \in P} w(e)`$ (nên $`-w(e_1) \ge -\max_{e \in P} w(e)`$) và $`w(e_2) \ge \min_{e \in P} w(e)`$. Cộng thêm $`\sum_{e \in P} w(e)`$ vào cả hai bất đẳng thức cho ta $`\tilde{F}(P, e_1, e_2) \ge F(P)`$.

Lấy giá trị nhỏ nhất trên mọi $`P : 1 \leadsto v`$ thiết lập đẳng thức chính xác. Vì tất cả trọng số cạnh trong đồ thị phân tầng 4 trạng thái $`G' = (V \times \{0, 1\}^2, E')`$ đều thuộc $`\{0, w(e), 2w(e)\} \subseteq \mathbb{R}_{\ge 0}`$, thuật toán Dijkstra tính được mọi đường đi ngắn nhất từ $`(1, 0, 0)`$ đến $`(v, 1, 1)`$ trong thời gian $`O((n + m) \log n)`$ và bộ nhớ $`O(n + m)`$. $`\blacksquare`$

### 3.4 Hệ thống phân loại chuyển đổi mô thức từ Đội tuyển Quốc gia Trung Quốc (国家集训队)

Kỷ yếu Đội tuyển Quốc gia Trung Quốc hệ thống hóa rất bài bản các phép thay đổi biểu diễn giúp phá vỡ bế tắc Einstellung. Bảng dưới đây ánh xạ từng bài báo kinh điển với phép biến đổi hình thức và tín hiệu kích hoạt xoay trục trong lập trình thi đấu:

| Tác giả & Năm | Tên bài báo (国家集训队论文) | Phép thay đổi biểu diễn hình thức | Tín hiệu bế tắc (Khi nào cần xoay trục) |
| --- | --- | --- | --- |
| 石润婷 (1999) | *《隐蔽化、多维化、开放化──论当今信息学竞赛中数学建模的灵活性》* | Trừu tượng hóa đa chiều trước khi chọn thuật toán | Đề bài ngụy trang một mô hình quen thuộc dưới các ràng buộc cốt truyện lạ |
| 戴德承 (2002) | *《退一步海阔天空——“目标转化思想”的若干应用》* | **Chuyển đổi mục tiêu (Target Transformation):** đảo ngược/nới lỏng mục tiêu (chặt nhị phân quyết định, chi phí nới lỏng) | Tối ưu hóa trực tiếp thiếu cấu trúc con tối ưu (như CF 1100E, CF 1473E) |
| 许智磊 (2003) | *《浅谈补集转化思想在统计问题中的应用》* | **Chuyển đổi phần bù (正难则反):** $`\lvert \mathcal{U} \rvert - \lvert \overline{\mathcal{A}} \rvert`$ | Đếm cấu hình hợp lệ có ràng buộc toàn cục chằng chịt, trong khi cấu hình sai lại đơn giản |
| 胡伯涛 (2007) | *《最小割模型在信息学竞赛中的应用》* | Quy giản về **Lát cắt nhỏ nhất / Bao đóng trọng số lớn nhất** | Lựa chọn nhị phân có phụ thuộc lợi nhuận/phạt làm kẹt DP hoặc greedy |
| 周冬 (2008) | *《两极相通——浅析最大—最小定理在信息学竞赛中的应用》* | **Tương đương Gốc–Đối ngẫu** (Max-Flow Min-Cut, König, Dilworth) | Góc nhìn gốc đòi hỏi tìm kiếm hàm mũ; góc nhìn đối ngẫu là cặp ghép / phủ xích đa thức |
| 蒋凌宇 (2021) | *《信息学竞赛中构造题的常用解题方法》* | **Bộ công cụ kiến thiết:** bất biến, đối xứng, quy nạp, nhiễu cục bộ | Không DS/DP chuẩn nào khớp; phân tích tay cỡ nhỏ lộ ra bất biến chẵn lẻ hoặc bậc |
| 邓明扬 (2021) | *《一类调整算法在信息学竞赛中的应用》* | **Thuật toán điều chỉnh (调整法):** tăng cường cục bộ đơn điệu về tối ưu | Tham lam tĩnh thất bại, nhưng các phép hủy/hoán đổi cục bộ hội tụ đơn điệu |
| 丁晓漫 (2021) | *《再探线性规划对偶在信息学竞赛中的应用》* | **Đối ngẫu LP -> Đường đi ngắn nhất / Luồng / Slope Trick** | Ràng buộc tuyến tính trên tổng/hiệu kháng cự lập luận tham lam rời rạc |

---

## 4. Biến thể, Mở rộng & Tối ưu hằng số

### 4.1 Kiến trúc chống Einstellung: Lúc thi đấu so với Lúc luyện tập

- **Khử mồi lúc luyện tập (Luyện tập xen kẽ, ẩn thẻ — Rohrer & Taylor, 2007):**
  Luyện tập theo khối (ví dụ giải liên tiếp 15 bài `dsu` hoặc `segment trees` khi thẻ hiện sẵn) đẩy cao giả tạo $`A_{\text{tag}}(0)`$ và chỉ luyện *thực thi*, hoàn toàn không luyện *lựa chọn chiến lược*. Thay vào đó, hãy tạo các **bộ mashup 4 bài xáo trộn, ẩn thẻ** kết hợp thẻ mạnh nhất của bạn (`greedy`) với các thẻ yếu nhất (`segment trees`, `shortest paths`, `dsu`, `graphs`) trong dải `1800–2000`. Cách này tạo ra *độ khó có ích (desirable difficulty)* rèn luyện trực tiếp trọng số phân biệt $`\lambda`$.
- **Bảng mô thức ưu tiên ràng buộc (Bỏ qua mồi đặc trưng bề mặt):**
  Trước khi đọc sâu cốt truyện, hãy neo vào giới hạn dữ liệu để thu hẹp $`\mathcal{R}`$ một cách khách quan:
  - $`n \le 20`$ -> Bitmask DP / Chia đôi tập (Meet-in-the-Middle) ($`O(n 2^n)`$ hoặc $`O(2^{n/2})`$).
  - $`n \le 500`$ -> DP khoảng $`O(n^3)`$, Floyd-Warshall hoặc Luồng trên mạng.
  - $`n \le 2 \times 10^5`$ với phép xóa ngoại tuyến -> DSU đảo ngược thời gian hoặc Chia để trị theo thời gian trên Cây phân đoạn ($`O(q \log q \cdot \alpha(n))`$).
  - $`n \le 2 \times 10^5`$ với yêu cầu "cực tiểu hóa giá trị lớn nhất" -> Chặt nhị phân đáp án + kiểm tra tính khả thi (戴德承 2002).
  - Đồ thị trọng số không âm + bộ biến đổi rời rạc nhỏ $`k \le 20`$ -> Dijkstra trên đồ thị phân tầng ($`O(k(n+m)\log(kn))`$).

### 4.2 Mở rộng thuật toán cho các mẫu chống Einstellung cốt lõi

1. **Khi Đảo ngược thời gian thất bại -> Chia để trị theo thời gian trên Cây phân đoạn (线段树分治):**
   Nếu bài toán đồ thị có các phép thêm và xóa cạnh *xen kẽ*, đảo ngược thời gian không loại bỏ được phép xóa. Thay vào đó, tính khoảng thời gian tồn tại $`[l_e, r_e]`$ của mỗi cạnh, chèn mỗi cạnh vào $`O(\log q)`$ nút của một Cây phân đoạn theo trục thời gian, rồi DFS cây này bằng **DSU hỗ trợ hoàn tác (Rollback DSU)** (gộp theo kích thước *không* nén đường đi, lưu các phép gộp vào ngăn xếp). Tổng thời gian: $`O(q \log q \log n)`$.
2. **Khi Tham lam hối hận có ràng buộc kề nhau -> Danh sách liên kết đôi + Min-Heap:**
   Trong các bài như **Luogu P3620 ([APIO/CTSC2007] 数据备份)** — chọn $`k`$ cạnh không kề nhau có tổng trọng số nhỏ nhất trên một đường thẳng — chọn cạnh $`i`$ sẽ cấm hai cạnh kề $`l(i)`$ và $`r(i)`$. Hối hận lựa chọn $`i`$ đồng nghĩa với việc bỏ $`i`$ và chọn *cả hai* $`l(i)`$ và $`r(i)`$, làm thay đổi tổng chi phí một lượng $`d_{l(i)} + d_{r(i)} - d_i`$. Gộp bộ ba $`(l(i), i, r(i))`$ thành một nút tổng hợp duy nhất có trọng số $`d_{l(i)} + d_{r(i)} - d_i`$ trong danh sách liên kết đôi rồi đẩy vào min-heap. Tổng thời gian: $`O((n + k) \log n)`$.
3. **Khi trọng số đồ thị phân tầng là nhị phân -> 0-1 BFS:**
   Nếu mọi cạnh trong đồ thị phân tầng có trọng số thuộc $`\{0, 1\}`$, thay đống nhị phân bằng `std::deque` (đẩy cạnh trọng số 0 vào `front`, cạnh trọng số 1 vào `back`), giảm độ phức tạp từ $`O(k(n+m)\log(kn))`$ xuống $`O(k(n+m))`$ ([OI Wiki — Shortest Path](https://oi-wiki.org/graph/shortest-path/)).

### 4.3 Tối ưu hằng số & Phản chứng tự động (对拍)

- **Đánh chỉ số trạng thái phẳng cho đồ thị phân tầng:** Tuyệt đối không biểu diễn trạng thái Dijkstra phân tầng bằng `std::vector<std::vector<std::array<int64_t, 2>>>` hay đẩy `std::tuple<int64_t, int, int, int>` vào heap. Hãy làm phẳng trạng thái $`(u, m) \in [0, n) \times [0, M)`$ thành một số nguyên duy nhất `id = u * M + m` lưu trong mảng liên tiếp `std::vector<int64_t> dist(n * M, INF)` và `std::priority_queue<std::pair<int64_t, int>, ...>`. Cách này giảm $`M\times`$ số lần cấp phát bộ nhớ và cải thiện mạnh tính cục bộ bộ nhớ đệm L1/L2.
- **Kiểm thử ngẫu nhiên ngay trong kỳ thi (对拍):** Với tỷ lệ `WRONG_ANSWER` `41.3%` của `Raiden_Shougun`, thói quen có hiệu suất đầu tư cao nhất là viết một bộ giải vét cạn dài `15` dòng cho $`n \le 7`$ bất cứ khi nào chứng minh tham lam hoặc kiến thiết còn dù chỉ `5%` không chắc chắn. Kiểm tra `2000` bộ test nhỏ ngẫu nhiên bằng `C++23` chỉ tốn `< 50 ms` và phơi bày ngay các trường hợp biên tinh vi (phần tử bằng nhau, trọng số 0, thành phần không liên thông, đường đi 1 cạnh).

---

## 5. Cài đặt tham chiếu chuẩn mực (`C++23`) & Rào chắn phòng lỗi

Chương trình `C++23` độc lập dưới đây cài đặt cả ba mẫu chống Einstellung cốt lõi (**Tham lam hối hận**, **DSU ngoại tuyến đảo ngược thời gian**, và **Dijkstra phân tầng 4 trạng thái nới lỏng ràng buộc**) cùng một **hệ thống kiểm thử ngẫu nhiên phản chứng tự động (对拍)** tích hợp sẵn để kiểm chứng mọi thuật toán nhanh với bộ giải vét cạn chính xác.

```cpp
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <functional>
#include <iostream>
#include <limits>
#include <numeric>
#include <queue>
#include <random>
#include <utility>
#include <vector>

namespace anti_einstellung {

constexpr std::int64_t kInf = std::numeric_limits<std::int64_t>::max() / 4;

// -----------------------------------------------------------------------------
// Mau 1: Tham lam hoi han (Regret Greedy - dang CF 865D Buy Low Sell High)
// Pha vo neo dau tham lam bat kha nghich trong O(n log n).
// -----------------------------------------------------------------------------
[[nodiscard]] std::int64_t solve_regret_trading(const std::vector<std::int64_t>& prices) {
    std::priority_queue<std::int64_t, std::vector<std::int64_t>, std::greater<>> min_heap;
    std::int64_t total_profit = 0;

    for (std::int64_t p : prices) {
        if (!min_heap.empty() && min_heap.top() < p) {
            total_profit += p - min_heap.top();
            min_heap.pop();
            // Day 2 lan: 1 ban sao gia cho phep huy lenh ban nay ve sau;
            // 1 ban sao that cho phep mua mot co phieu moi o gia p.
            min_heap.push(p);
            min_heap.push(p);
        } else {
            min_heap.push(p);
        }
    }
    return total_profit;
}

// Bo giai DP chinh xac O(n^2) dung de kiem chung phan chung (doi pai) cho Mau 1.
[[nodiscard]] std::int64_t brute_trading_dp(const std::vector<std::int64_t>& prices) {
    const int n = static_cast<int>(prices.size());
    std::vector<std::int64_t> dp(n + 1, -kInf);
    dp[0] = 0;
    for (std::int64_t p : prices) {
        std::vector<std::int64_t> nxt = dp;
        for (int c = 0; c <= n; ++c) {
            if (dp[c] == -kInf) continue;
            if (c + 1 <= n) nxt[c + 1] = std::max(nxt[c + 1], dp[c] - p);
            if (c - 1 >= 0) nxt[c - 1] = std::max(nxt[c - 1], dp[c] + p);
        }
        dp = std::move(nxt);
    }
    return dp[0];
}

// -----------------------------------------------------------------------------
// Mau 2: DSU ngoai tuyen dao nguoc thoi gian (dang CF 722C Destroying Array)
// Pha vo co dinh xoa theo thoi gian xuoi trong O(n * alpha(n)).
// -----------------------------------------------------------------------------
struct SumDSU {
    std::vector<int> parent;
    std::vector<int> sz;
    std::vector<std::int64_t> comp_sum;

    explicit SumDSU(int n) : parent(n), sz(n, 1), comp_sum(n, 0) {
        std::iota(parent.begin(), parent.end(), 0);
    }

    int find(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    std::int64_t unite(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return comp_sum[a];
        if (sz[a] < sz[b]) std::swap(a, b);
        parent[b] = a;
        sz[a] += sz[b];
        comp_sum[a] += comp_sum[b];
        return comp_sum[a];
    }
};

// Cho mang gia tri a[0..n-1] va thu tu xoa danh chi so tu 0 perm[0..n-1],
// tra ve tong doan lien tiep con lai lon nhat sau moi buoc xoa.
[[nodiscard]] std::vector<std::int64_t> solve_reverse_dsu(
    const std::vector<std::int64_t>& a,
    const std::vector<int>& perm
) {
    const int n = static_cast<int>(a.size());
    std::vector<std::int64_t> ans(n, 0);
    std::vector<std::uint8_t> active(n, 0);
    SumDSU dsu(n);

    std::int64_t cur_best = 0;
    for (int step = n - 1; step >= 0; --step) {
        ans[step] = cur_best;  // Dap an ngay sau khi xoa perm[step]
        int idx = perm[step];
        active[idx] = 1;
        dsu.comp_sum[idx] = a[idx];
        cur_best = std::max(cur_best, a[idx]);
        if (idx > 0 && active[idx - 1]) {
            cur_best = std::max(cur_best, dsu.unite(idx, idx - 1));
        }
        if (idx + 1 < n && active[idx + 1]) {
            cur_best = std::max(cur_best, dsu.unite(idx, idx + 1));
        }
    }
    return ans;
}

// Bo giai vet can chinh xac O(n^2) dung de kiem chung phan chung cho Mau 2.
[[nodiscard]] std::vector<std::int64_t> brute_destroy_array(
    const std::vector<std::int64_t>& a,
    const std::vector<int>& perm
) {
    const int n = static_cast<int>(a.size());
    std::vector<std::uint8_t> alive(n, 1);
    std::vector<std::int64_t> ans(n, 0);
    for (int step = 0; step < n; ++step) {
        alive[perm[step]] = 0;
        std::int64_t best = 0;
        std::int64_t run = 0;
        for (int i = 0; i < n; ++i) {
            if (alive[i]) {
                run += a[i];
                best = std::max(best, run);
            } else {
                run = 0;
            }
        }
        ans[step] = best;
    }
    return ans;
}

// -----------------------------------------------------------------------------
// Mau 3: Dijkstra phan tang 4 trang thai noi long rang buoc (dang CF 1473E)
// Muc tieu: min_P (sum w(e) - max w(e) + min w(e)) trong O((n + m) log n).
// Ma hoa trang thai phang: id = (u << 2) | mask, trong do:
//   bit 0 = da tru mot canh (chi phi 0)
//   bit 1 = da nhan doi mot canh (chi phi 2 * w)
// -----------------------------------------------------------------------------
struct Edge {
    int to;
    std::int64_t w;
};

[[nodiscard]] std::vector<std::int64_t> solve_layered_min_path(
    int n,
    const std::vector<std::vector<Edge>>& adj
) {
    using State = std::pair<std::int64_t, int>;
    std::vector<std::int64_t> dist(n * 4, kInf);
    std::priority_queue<State, std::vector<State>, std::greater<>> pq;

    dist[0] = 0;  // dinh 0, mask 0b00
    pq.emplace(0, 0);

    while (!pq.empty()) {
        auto [d, id] = pq.top();
        pq.pop();
        if (d != dist[id]) continue;  // Rao chan bat buoc bo trang thai cu

        const int u = id >> 2;
        const int mask = id & 3;
        const int used_sub = mask & 1;
        const int used_add = (mask >> 1) & 1;

        for (const auto& [v, w] : adj[u]) {
            auto relax = [&](int nxt_mask, std::int64_t cost) {
                const int nxt_id = (v << 2) | nxt_mask;
                if (d + cost < dist[nxt_id]) {
                    dist[nxt_id] = d + cost;
                    pq.emplace(dist[nxt_id], nxt_id);
                }
            };

            // 1. Giu nguyen trong so canh w
            relax(mask, w);
            // 2. Tru canh nay (chi phi 0)
            if (!used_sub) relax(mask | 1, 0);
            // 3. Nhan doi canh nay (chi phi 2 * w)
            if (!used_add) relax(mask | 2, 2 * w);
            // 4. Vua tru vua nhan doi cung mot canh (xu ly duong di 1 canh)
            if (!used_sub && !used_add) relax(mask | 3, w);
        }
    }

    std::vector<std::int64_t> result(n, kInf);
    result[0] = 0;
    for (int v = 1; v < n; ++v) {
        result[v] = dist[(v << 2) | 3];
    }
    return result;
}

// Bo giai chinh xac khong noi long cho do thi nho (n <= 6, m <= 15).
// Theo doi chinh xac (u, max_weight_idx, min_weight_idx) tren moi duong di bang Dijkstra
// theo tong goc, sau do tinh truc tiep sum - exact_max + exact_min.
[[nodiscard]] std::vector<std::int64_t> brute_min_path(
    int n,
    const std::vector<std::vector<Edge>>& adj
) {
    std::vector<std::int64_t> weights;
    for (int u = 0; u < n; ++u) {
        for (const auto& [v, w] : adj[u]) weights.push_back(w);
    }
    std::ranges::sort(weights);
    weights.erase(std::unique(weights.begin(), weights.end()), weights.end());
    const int k = static_cast<int>(weights.size());
    std::vector<std::int64_t> best(n, kInf);
    best[0] = 0;
    if (k == 0) return best;

    auto w_idx = [&](std::int64_t w) {
        return static_cast<int>(std::ranges::lower_bound(weights, w) - weights.begin());
    };

    // Ma hoa trang thai: id = (u * k + mx_i) * k + mn_i
    const int total_states = n * k * k;
    std::vector<std::int64_t> dist(total_states, kInf);
    using State = std::pair<std::int64_t, int>;
    std::priority_queue<State, std::vector<State>, std::greater<>> pq;

    for (const auto& [v, w] : adj[0]) {
        int wi = w_idx(w);
        int id = (v * k + wi) * k + wi;
        if (w < dist[id]) {
            dist[id] = w;
            pq.emplace(w, id);
        }
    }

    while (!pq.empty()) {
        auto [d, id] = pq.top();
        pq.pop();
        if (d != dist[id]) continue;
        int mn_i = id % k;
        int mx_i = (id / k) % k;
        int u = id / (k * k);
        best[u] = std::min(best[u], d - weights[mx_i] + weights[mn_i]);

        for (const auto& [v, w] : adj[u]) {
            int wi = w_idx(w);
            int nmx = std::max(mx_i, wi);
            int nmn = std::min(mn_i, wi);
            int nid = (v * k + nmx) * k + nmn;
            if (d + w < dist[nid]) {
                dist[nid] = d + w;
                pq.emplace(dist[nid], nid);
            }
        }
    }
    return best;
}

}  // namespace anti_einstellung

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    std::mt19937_64 rng(20261206ULL);

    // 1. Kiem thu ngau nhien Mau 1 (Tham lam hoi han vs. DP chinh xac)
    for (int tc = 0; tc < 2000; ++tc) {
        int n = static_cast<int>(rng() % 12) + 1;
        std::vector<std::int64_t> prices(n);
        for (auto& x : prices) x = static_cast<std::int64_t>(rng() % 30) + 1;
        assert(anti_einstellung::solve_regret_trading(prices) ==
               anti_einstellung::brute_trading_dp(prices));
    }

    // 2. Kiem thu ngau nhien Mau 2 (DSU dao nguoc thoi gian vs. Vet can O(n^2))
    for (int tc = 0; tc < 2000; ++tc) {
        int n = static_cast<int>(rng() % 15) + 1;
        std::vector<std::int64_t> a(n);
        for (auto& x : a) x = static_cast<std::int64_t>(rng() % 1000);
        std::vector<int> perm(n);
        std::iota(perm.begin(), perm.end(), 0);
        std::ranges::shuffle(perm, rng);
        assert(anti_einstellung::solve_reverse_dsu(a, perm) ==
               anti_einstellung::brute_destroy_array(a, perm));
    }

    // 3. Kiem thu ngau nhien Mau 3 (Dijkstra 4 trang thai vs. Bo giai khong noi long)
    for (int tc = 0; tc < 1000; ++tc) {
        int n = static_cast<int>(rng() % 6) + 2;
        int m = static_cast<int>(rng() % (n * (n - 1) / 2)) + 1;
        std::vector<std::vector<anti_einstellung::Edge>> adj(n);
        for (int e = 0; e < m; ++e) {
            int u = static_cast<int>(rng() % n);
            int v = static_cast<int>(rng() % n);
            if (u == v) continue;
            std::int64_t w = static_cast<std::int64_t>(rng() % 50) + 1;
            adj[u].push_back({v, w});
            adj[v].push_back({u, w});
        }
        assert(anti_einstellung::solve_layered_min_path(n, adj) ==
               anti_einstellung::brute_min_path(n, adj));
    }

    std::cout << "All 5000 anti-Einstellung stress tests passed.\n";
    return 0;
}
```

### Danh sách kiểm tra phòng lỗi (Cá nhân hóa theo lịch sử kết quả nộp bài của `Raiden_Shougun`)

- **Rào chắn cho `WRONG_ANSWER` (52/126 lượt nộp — Rủi ro chính):**
  - *Phép chuyển biên & Đường đi 1 cạnh:* Trong Dijkstra phân tầng (Mẫu 3), quên phép chuyển số 4 (`!used_sub && !used_add -> mask | 3`, chi phí `w`) sẽ làm sai các đường đi tối ưu chỉ gồm một cạnh, nơi chính cạnh đó vừa là `max` vừa là `min`.
  - *Tràn số nguyên (Integer Overflow):* Luôn dùng `std::int64_t` cho tổng đoạn, mảng cộng dồn và khoảng cách đường đi (chẳng hạn `2 * w` có thể tràn `int` 32-bit khi $`w \le 10^9`$). Đặt `kInf = std::numeric_limits<std::int64_t>::max() / 4` để `d + 2 * w` không bao giờ bị tràn vòng.
  - *Đặt lại trạng thái nhiều bộ test:* Ưu tiên các `std::vector` cục bộ nằm trong hàm `solve()` thay vì mảng toàn cục để triệt tiêu lỗi dữ liệu cũ còn sót lại giữa các bộ test.
  - *Kỷ luật phản ví dụ trước:* Không bao giờ nộp bài tham lam nếu chưa có bất đẳng thức lập luận hoán đổi viết ra giấy hoặc ít nhất 1000 bộ test ngẫu nhiên `n <= 8` khớp với lời giải vét cạn.
- **Rào chắn cho `RUNTIME_ERROR` (4/126 lượt nộp):**
  - *Thứ tự yếu nghiêm ngặt trong `std::sort`:* Không bao giờ viết `<=` trong hàm so sánh tùy biến; `comp(a, a)` bắt buộc phải trả về `false` ([OI Wiki — Common Mistakes](https://oi-wiki.org/contest/common-mistakes/)).
  - *Biên chỉ số trạng thái phẳng:* Đảm bảo cấp phát `dist` đủ kích thước `n * M` (như `4 * n` cho mặt nạ 2 bit) và các đỉnh nhất quán đánh chỉ số từ 0 trước khi dịch bit `(v << 2) | nxt_mask`.
- **Rào chắn cho `TIME_LIMIT_EXCEEDED` (4/126 lượt nộp):**
  - *Kiểm tra phần tử cũ trong hàng đợi ưu tiên:* Luôn đặt `if (d != dist[id]) continue;` ngay sau `pq.pop()` trong Dijkstra; bỏ sót dòng này sẽ làm đồ thị dày suy biến từ $`O((n+m)\log n)`$ xuống $`O(m^2)`$.
  - *Nhập/xuất nhanh:* Sử dụng `std::ios::sync_with_stdio(false); std::cin.tie(nullptr);` và `'\n'` thay cho `std::endl`.

---

## 6. Bộ bài tập tuyển chọn theo chủ đề (Lộ trình luyện tập cá nhân hóa)

Mọi mã bài Codeforces dưới đây đều đã được **kiểm tra đối chiếu với `data/cf_profile.json` (`solved_problem_ids`) với 0% trùng lặp**. Các bài toán được tuyển chọn trên **Codeforces**, **Luogu** và **QOJ** nhằm nhắm thẳng vào dải luyện tập `1800–2000` cùng các thẻ cốt lõi yếu (`dsu`, `shortest paths`, `graphs`, `segment trees`) của `Raiden_Shougun`, đồng thời rèn trực tiếp các phép thay đổi biểu diễn chống Einstellung.

> **Quy trình luyện tập (Rohrer & Taylor, 2007):** **Không** giải từng bậc theo nhóm cùng thẻ. Hãy ẩn thẻ và luyện xen kẽ mỗi tuần 1 bài Nền tảng, 2 bài Dải mục tiêu cốt lõi và 1 bài Nâng cao dưới đồng hồ giới hạn bế tắc cứng 20 phút.

### 6.1 Nền tảng / Khởi động (Cố định cơ chế chống rập khuôn)

| Nền tảng & Bài toán | Rating / Độ khó | Biến thể / Kỹ thuật con được kiểm tra | Gợi ý khởi đầu 1 dòng không lộ lời giải |
| --- | --- | --- | --- |
| [Codeforces 722C — Destroying Array](https://codeforces.com/problemset/problem/722/C) | CF `1600` | Phá vỡ cố định xóa theo thời gian xuôi bằng DSU ngoại tuyến đảo ngược thời gian | Duyệt hoán vị phá hủy từ cuối lên đầu để phép tách trở thành phép gộp. |
| [Codeforces 1336A — Linova and Kingdom](https://codeforces.com/problemset/problem/1336/A) | CF `1600` | Phá vỡ cố định DP cây từ trên xuống bằng tham lam theo đóng góp | Tính chính xác độ biến thiên tổng hạnh phúc khi đổi cha của một lá từ du lịch sang công nghiệp. |
| [Luogu P1197 — [JSOI2008] 星球大战](https://www.luogu.com.cn/problem/P1197) | Luogu 提高+/省选− (~CF `1700`) | Phá vỡ cố định đồ thị xóa đỉnh động bằng đảo ngược dòng thời gian (时光倒流) + DSU | Bắt đầu từ đồ thị cuối cùng sau mọi cuộc tấn công rồi thêm lại các hành tinh bị phá hủy theo thứ tự ngược. |

### 6.2 Dải mục tiêu cốt lõi (`1800–2000` & Các bài chuẩn chuyển đổi mô thức)

| Nền tảng & Bài toán | Rating / Độ khó | Biến thể / Kỹ thuật con được kiểm tra | Gợi ý khởi đầu 1 dòng không lộ lời giải |
| --- | --- | --- | --- |
| [Luogu P4568 — [JLOI2011] 飞行路线](https://www.luogu.com.cn/problem/P4568) | Luogu 提高+/省选− (~CF `1800`) | Phá vỡ cố định Dijkstra đơn tầng bằng đồ thị không gian trạng thái $`(k+1)`$-tầng | Nhân bản đồ thị thành $`k + 1`$ tầng, trong đó đi xuống một tầng tương ứng với việc dùng một chuyến bay miễn phí. |
| [Codeforces 1601B — Frog Traveler](https://codeforces.com/problemset/problem/1601/B) | CF `1900` | Phá vỡ cố định BFS $`O(n^2)`$ ngây thơ bằng con trỏ đã thăm theo đoạn / DSU / Cây phân đoạn | Theo dõi độ cao thấp nhất chưa thăm toàn cục (hoặc qua con trỏ kế tiếp chưa thăm của DSU) để mỗi độ cao chỉ vào hàng đợi tối đa một lần. |
| [Luogu P2949 — [USACO09OPEN] Work Scheduling G](https://www.luogu.com.cn/problem/P2949) | Luogu 提高+/省选− (~CF `1900`) | Phá vỡ cố định tham lam hạn chót/lợi nhuận bất khả nghịch bằng Tham lam hối hận (反悔贪心) | Sắp xếp công việc theo hạn chót và dùng min-heap để loại bỏ công việc đã nhận có lợi nhuận thấp nhất khi lịch bị tràn. |
| [Codeforces 1343E — Weights Distributing](https://codeforces.com/problemset/problem/1343/E) | CF `2100` | Phá vỡ cố định hai đường đi độc lập bằng phân rã đỉnh giao + 3 lần BFS | Mọi hành trình tối ưu $`a \to b \to c`$ tách tại một đỉnh $`x`$ nơi các cạnh trên $`b \to x`$ đi qua hai lần và cần nhận các trọng số nhỏ nhất. |
| [Codeforces 1271D — Portals](https://codeforces.com/problemset/problem/1271/D) | CF `2100` | Phá vỡ cố định tham lam phòng thủ tức thì bằng quy giản cổng cuối cùng + heap hối hận | Bạn không bao giờ có lợi khi phòng thủ một lâu đài sớm hơn lâu đài cuối cùng có cổng dịch chuyển dẫn tới nó. |

### 6.3 Nâng cao / Cấp độ Olympiad (Chống Einstellung sâu, Đối ngẫu & Điều chỉnh)

| Nền tảng & Bài toán | Rating / Độ khó | Biến thể / Kỹ thuật con được kiểm tra | Gợi ý khởi đầu 1 dòng không lộ lời giải |
| --- | --- | --- | --- |
| [Codeforces 1100E — Andrew and Taxi](https://codeforces.com/problemset/problem/1100/E) | CF `2200` | Phá vỡ cố định bài toán tập cung phản hồi NP-hard bằng Chuyển đổi mục tiêu (chặt nhị phân + kiểm tra DAG) | Cố định chi phí đảo cạnh tối đa cho phép $`X`$; các cạnh có trọng số $`> X`$ bắt buộc phải tạo thành DAG, và thứ tự topo sẽ định hướng các cạnh còn lại. |
| [Luogu P3620 — [APIO/CTSC2007] 数据备份](https://www.luogu.com.cn/problem/P3620) | Luogu 省选/NOI− (~CF `2300`) | Phá vỡ DP $`O(nk)`$ TLE bằng Tham lam hối hận + gộp danh sách liên kết đôi | Chọn khoảng trống $`i`$ sẽ chặn hai hàng xóm $`l, r`$; thay bộ ba này bằng một lựa chọn hối hận duy nhất có chi phí $`d_l + d_r - d_i`$. |
| [QOJ #8232 — Yet Another Shortest Path Query](https://qoj.ac/problem/8232) | ICPC Hangzhou / Universal Cup (~CF `2300+`) | Phá vỡ cố định chạy Dijkstra theo từng truy vấn bằng phân rã đường đi ngắn nhất ngoại tuyến | Phân tách truy vấn theo các nút cổ chai cấu trúc và tiền xử lý khoảng cách tới các đỉnh neo dùng chung thay vì chạy lại Dijkstra cho mỗi truy vấn. |
| [Codeforces 865D — Buy Low Sell High](https://codeforces.com/problemset/problem/865/D) | CF `2400` | Phá vỡ cố định DP $`O(n^2)`$ / tham lam đỉnh–đáy bằng Tham lam hối hận / Slope Trick | Việc bán ở giá $`p_i`$ có thể được hoàn tác sau đó ở giá $`p_k`$ bằng cách giả định bạn mua một cổ phiếu giả ở giá $`p_i`$. |
| [Codeforces 1473E — Minimum Path](https://codeforces.com/problemset/problem/1473/E) | CF `2400` | Phá vỡ cố định theo dõi chính xác `max`/`min` bằng Nới lỏng ràng buộc + Dijkstra 4 trạng thái | Nới lỏng quy tắc để cho phép trừ *bất kỳ* một cạnh nào và nhân đôi *bất kỳ* một cạnh nào; phép cực tiểu hóa tự động chọn đúng max và min thực. |
| [QOJ #6546 — Greedy Bipartite Matching](https://qoj.ac/problem/6546) | Universal Cup / Petrozavodsk Winter 2023 (~CF `2400+`) | Phá vỡ giả định luồng cực đại chuẩn / tham lam ngây thơ bằng bất biến cấu trúc thứ tự tham lam | Phân tích cách thay đổi thứ tự duyệt đỉnh/cạnh làm biến đổi cấu trúc đường tăng của phép ghép cặp tham lam. |

---

## 7. Trích dẫn nguồn sơ cấp

### 7.1 OI Wiki (`https://oi-wiki.org/`)

- [OI Wiki — Greedy (贪心)](https://oi-wiki.org/basic/greedy/) — Chứng minh lập luận hoán đổi, quy nạp toán học, sắp xếp ngoại tuyến và tham lam hối hận.
- [OI Wiki — Constructive Algorithms (构造)](https://oi-wiki.org/basic/constructive/) — Quan sát cỡ nhỏ, bất biến và mô hình hóa chống khuôn mẫu.
- [OI Wiki — Basic Dynamic Programming (动态规划基础)](https://oi-wiki.org/dp/basic/) — Cấu trúc con tối ưu, tính không hậu hiệu và chuyển hướng từ các lần thử tham lam thất bại.
- [OI Wiki — Disjoint Set Union (并查集)](https://oi-wiki.org/ds/dsu/) — Độ phức tạp $`O(m \cdot \alpha(n))`$ và phép chuyển đổi xóa ngoại tuyến đảo ngược thời gian.
- [OI Wiki — Shortest Path (最短路)](https://oi-wiki.org/graph/shortest-path/) — Dijkstra, 0-1 BFS và mô hình hóa không gian trạng thái / đồ thị phân tầng.
- [OI Wiki — Segment Tree (线段树)](https://oi-wiki.org/ds/seg/) — Yêu cầu vị nhóm kết hợp và phòng ngừa cả nhận diện thiếu lẫn quá mức kỹ thuật.
- [OI Wiki — Common Tricks (常见技巧)](https://oi-wiki.org/contest/common-tricks/) — Kiểm thử ngẫu nhiên tự động với vét cạn (对拍).
- [OI Wiki — Common Mistakes (常见错误)](https://oi-wiki.org/contest/common-mistakes/) — Bẫy thứ tự yếu nghiêm ngặt, tràn số và vệ sinh trạng thái giữa nhiều bộ test.

### 7.2 Kỷ yếu Đội tuyển Quốc gia Trung Quốc (国家集训队论文)

- 石润婷 (1999), *《隐蔽化、多维化、开放化──论当今信息学竞赛中数学建模的灵活性》* — Mô hình hóa toán học linh hoạt chống khớp mẫu cứng nhắc.
- 戴德承 (2002), *《退一步海阔天空——“目标转化思想”的若干应用》* — Chuyển đổi mục tiêu (目标转化) và nới lỏng hàm mục tiêu.
- 许智磊 (2003), *《浅谈补集转化思想在统计问题中的应用》* — Chuyển đổi phần bù (补集转化 / 正难则反).
- 胡伯涛 (2007), *《最小割模型在信息学竞赛中的应用》* — Thay đổi biểu diễn sang Lát cắt nhỏ nhất và Bao đóng trọng số lớn nhất.
- 周冬 (2008), *《两极相通——浅析最大—最小定理在信息学竞赛中的应用》* — Tái phát biểu gốc–đối ngẫu qua các định lý Max–Min.
- 蒋凌宇 (2021), *《信息学竞赛中构造题的常用解题方法》* — Khung tư duy kiến thiết bằng bất biến, đối xứng và quy nạp.
- 邓明扬 (2021), *《一类调整算法在信息学竞赛中的应用》* — Thuật toán điều chỉnh (调整法) và chứng minh hoán đổi cục bộ đơn điệu.
- 丁晓漫 (2021), *《再探线性规划对偶在信息学竞赛中的应用》* — Quy giản đối ngẫu LP về đường đi ngắn nhất, luồng trên mạng và slope-trick / tham lam hối hận.

### 7.3 Tài liệu sơ cấp Khoa học nhận thức & Tâm lý học

- Luchins, A. S. (1942). *Mechanization in problem solving: The effect of Einstellung*. Psychological Monographs, 54(6), i–95. [https://doi.org/10.1037/h0093502](https://doi.org/10.1037/h0093502)
- Duncker, K. (1945). *On problem-solving* (L. S. Lees, Trans.). Psychological Monographs, 58(5), i–113. [https://doi.org/10.1037/h0093599](https://doi.org/10.1037/h0093599)
- Luchins, A. S., & Luchins, E. H. (1959). *Rigidity of behavior: A variational approach to the effect of Einstellung*. University of Oregon Books.
- Ohlsson, S. (1992). *Information-processing explanations of insight and related phenomena*. In Advances in the Psychology of Thinking (Vol. 1, pp. 1–44). Harvester-Wheatsheaf.
- Croskerry, P. (2003). *Cognitive forcing strategies in clinical decision-making*. Annals of Emergency Medicine, 41(1), 110–120. [https://doi.org/10.1067/mem.2003.22](https://doi.org/10.1067/mem.2003.22)
- Rohrer, D., & Taylor, K. (2007). *The shuffling of mathematics practice problems boosts learning*. Instructional Science, 35(6), 481–498. [https://doi.org/10.1007/s11251-007-9015-8](https://doi.org/10.1007/s11251-007-9015-8)
- Bilalić, M., McLeod, P., & Gobet, F. (2008a). *Why good thoughts block better ones: The mechanism of the pernicious Einstellung (set) effect*. Cognition, 108(3), 652–661. [https://doi.org/10.1016/j.cognition.2008.05.005](https://doi.org/10.1016/j.cognition.2008.05.005)
- Bilalić, M., McLeod, P., & Gobet, F. (2008b). *Inflexibility of experts—Reality or myth? Quantifying the Einstellung effect in chess masters*. Cognitive Psychology, 56(2), 73–102. [https://doi.org/10.1016/j.cogpsych.2007.02.001](https://doi.org/10.1016/j.cogpsych.2007.02.001)
- Sio, U. N., & Ormerod, T. C. (2009). *Does incubation enhance problem solving? A meta-analytic review*. Psychological Bulletin, 135(1), 94–120. [https://doi.org/10.1037/a0014212](https://doi.org/10.1037/a0014212)
- Bilalić, M., McLeod, P., & Gobet, F. (2010). *The mechanism of the Einstellung (set) effect: A pervasive source of cognitive bias*. Current Directions in Psychological Science, 19(2), 111–115. [https://doi.org/10.1177/0963721410363571](https://doi.org/10.1177/0963721410363571)

### 7.4 Nền tảng Lập trình thi đấu & Đối chiếu quốc tế

- **Bài tập Codeforces:** [722C](https://codeforces.com/problemset/problem/722/C), [865D](https://codeforces.com/problemset/problem/865/D), [1100E](https://codeforces.com/problemset/problem/1100/E), [1271D](https://codeforces.com/problemset/problem/1271/D), [1336A](https://codeforces.com/problemset/problem/1336/A), [1343E](https://codeforces.com/problemset/problem/1343/E), [1473E](https://codeforces.com/problemset/problem/1473/E), [1601B](https://codeforces.com/problemset/problem/1601/B).
- **Bài tập Luogu:** [P1197](https://www.luogu.com.cn/problem/P1197), [P2949](https://www.luogu.com.cn/problem/P2949), [P3620](https://www.luogu.com.cn/problem/P3620), [P4568](https://www.luogu.com.cn/problem/P4568).
- **Bài tập QOJ:** [QOJ #6546](https://qoj.ac/problem/6546), [QOJ #8232](https://qoj.ac/problem/8232).
- **Đối chiếu quốc tế:** [USACO Guide — Debugging & Stress Testing](https://usaco.guide/general/debugging-general), [USACO Guide — Greedy Sorting](https://usaco.guide/silver/greedy-sorting), [CP-Algorithms — Disjoint Set Union](https://cp-algorithms.com/data_structures/disjoint_set_union.html), [CP-Algorithms — Dijkstra on Sparse Graphs](https://cp-algorithms.com/graph/dijkstra_sparse.html).
- **Ghi chú nghiên cứu nội bộ:** [the-einstellung-effect-and-the-way-to-mitigate-its-effect.md](../research/the-einstellung-effect-and-the-way-to-mitigate-its-effect.md).
