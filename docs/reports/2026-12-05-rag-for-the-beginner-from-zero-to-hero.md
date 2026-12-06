# Tạo sinh Tăng cường Truy xuất (RAG) cho Người mới Bắt đầu: Từ Con số 0 đến Thành thạo

> **Ngữ cảnh Hồ sơ:** Cá nhân hóa cho `Raiden_Shougun` (Codeforces Expert, Rating `1764`, Vùng luyện tập khuyến nghị `1800–2000`, Ngôn ngữ ưu tiên `C++23`).
> **Ghi chú Nghiên cứu:** [rag-for-the-beginner-from-zero-to-hero.md](../research/rag-for-the-beginner-from-zero-to-hero.md)

---

## 1. Bối cảnh Tổng quan & Cá nhân hóa

**Tạo sinh Tăng cường Truy xuất (Retrieval-Augmented Generation — RAG)** là mô hình kỹ thuật tiêu chuẩn giúp neo giữ các Mô hình Ngôn ngữ Lớn (LLM) vào nguồn tri thức bên ngoài, cập nhật mới nhất hoặc dữ liệu riêng tư mà không cần huấn luyện lại trọng số mô hình (Lewis et al., 2020). Với người mới bắt đầu, RAG thường trông như một mớ hỗn độn các framework AI và thuật ngữ thời thượng (vector nhúng, cơ sở dữ liệu vector, tìm kiếm kết hợp, bộ xếp hạng lại, GraphRAG). Tuy nhiên, ở tầng lõi, **RAG là một quy trình truy xuất dựa trên Cấu trúc Dữ liệu & Thuật toán** gắn nối vào một bộ sinh văn bản.

Đối với `Raiden_Shougun` (Rating `1764`, Expert, hướng tới vùng `1800–2000` bằng `C++23`), học RAG từ **con số 0 đến thành thạo** mang lại hiệu ứng cộng hưởng trực tiếp cho cả kỹ thuật hệ thống AI thực tế lẫn lập trình thi đấu:

1. **Lấp đầy Các Thẻ Cốt lõi Còn yếu:** Hồ sơ của bạn (`data/cf_profile.md`) chỉ ra những thẻ cốt lõi chưa luyện tập nhiều lại *chính xác* là xương sống thuật toán của các bộ máy RAG thực tế:
   - `strings` (3 bài đã giải, tối đa `1800`) — vận hành từ điển thuật ngữ của chỉ mục đảo (inverted index), khớp từ vựng bằng Trie/Otomat AC (AC Automaton) và khử trùng lặp phân đoạn bằng băm trượt (rolling hash).
   - `shortest paths` (1 bài đã giải, tối đa `1800`) và `graphs` (5 bài đã giải, tối đa `2300`) — vận hành điều hướng đồ thị lân cận đa tầng HNSW và định tuyến bằng chứng đa bước $`A^*`$/Dijkstra trong GraphRAG.
   - `divide and conquer` (2 bài đã giải) và `bitmasks` (2 bài đã giải, tối đa `1500`) — vận hành phân hoạch không gian Cây k-D (k-D Tree) chính xác, tìm cặp điểm gần nhất và lượng tử hóa láng giềng gần nhất trên vector nhị phân bằng 0-1 Trie.
   - `implementation` (3 bài đã giải, 1 bài chưa giải, tối đa `1000`) — đảm bảo năng lực thiết kế quy trình mô-đun sạch sẽ, không lỗi.
2. **Gia cố Chống lại Các Mẫu Lỗi Chủ đạo:** Lịch sử nộp bài của bạn ghi nhận `52 WRONG_ANSWER`, `4 RUNTIME_ERROR` và `4 TIME_LIMIT_EXCEEDED` so với `61 OK`. Cả lập trình thi đấu lẫn truy xuất RAG đều hỏng ngầm bởi chính xác những lỗi cài đặt giống nhau: nhầm lẫn công thức thứ hạng đánh chỉ số từ 0 với từ 1 (RRF), chia cho 0 trên tài liệu rỗng hoặc vector chuẩn bằng 0, sắp xếp toàn bộ $`O(N \log N)`$ thay vì dùng đống $`O(N \log k)`$, và cấp phát `std::unordered_set` bên trong vòng lặp tìm kiếm đồ thị nóng.

### Kiến trúc Từ Con số 0 đến Thành thạo & Ánh xạ Thuật toán

Một hệ thống RAG hoàn chỉnh tách công việc thành **Quy trình Đánh chỉ mục Ngoại tuyến (Offline Indexing Pipeline)** (nạp tài liệu → phân đoạn → tính biểu diễn thưa/dày đặc → xây dựng chỉ mục) và **Quy trình Truy vấn Trực tuyến (Online Query Pipeline)** (viết lại truy vấn → truy xuất kết hợp → hợp nhất xếp hạng → xếp hạng lại → tăng cường lời nhắc → tạo sinh & đánh giá). Mọi giai đoạn trọng yếu về hiệu năng đều ánh xạ 1-1 sang một nguyên lý thuật toán chuẩn từ OI Wiki / Tuyển tập luận văn Đội tuyển Quốc gia Trung Quốc:

| Cấp độ Trưởng thành | Giai đoạn Quy trình RAG | Thành phần Hệ thống Thực tế | Nguyên lý Thuật toán Cốt lõi | Điểm neo OI Wiki / CP Chính |
| --- | --- | --- | --- | --- |
| Cấp độ 1 (Con số 0) | Nạp dữ liệu & Tra cứu Từ vựng | Chỉ mục đảo (Inverted Index), Bộ tách Token, Lớp kiểm soát từ khóa | Bảng băm, Trie, Otomat AC, Băm trượt | [OI Wiki — Trie](https://oi-wiki.org/string/trie/), [OI Wiki — AC Automaton](https://oi-wiki.org/string/ac-automaton/), [OI Wiki — Hash Table](https://oi-wiki.org/ds/hash/) |
| Cấp độ 1 (Con số 0) | Tìm kiếm Không gian Chính xác | Tìm kiếm Vector số chiều thấp & Cắt tỉa | Cây k-D (k-D Tree), Cặp điểm gần nhất Chia để trị | [OI Wiki — k-D Tree](https://oi-wiki.org/ds/kdt/) |
| Cấp độ 2 (Trung cấp) | Vector ANN Số chiều cao Khả mở rộng | Đồ thị Lân cận Đa tầng HNSW | Cấu trúc phân tầng Danh sách nhảy + Tìm kiếm Đồ thị Tham lam | [OI Wiki — Skip List](https://oi-wiki.org/ds/skiplist/) |
| Cấp độ 2 (Trung cấp) | Chọn lọc Ứng viên Top-$k$ | Chấm điểm BM25, Tìm kiếm chùm HNSW (`efSearch`), RRF | Đống nhị phân / Hàng đợi ưu tiên kép | [OI Wiki — Binary Heap](https://oi-wiki.org/ds/binary-heap/) |
| Cấp độ 3 (Thành thạo) | Đa bước & Tổng hợp Toàn cục | GraphRAG, $k$ Đường đi Bằng chứng Ngắn nhất | Dijkstra, Tìm kiếm Heuristic $`A^*`$ | [OI Wiki — Shortest Path](https://oi-wiki.org/graph/shortest-path/), [OI Wiki — A* Search](https://oi-wiki.org/search/astar/) |

---

## 2. Trực giác Tiến hóa (Lộ trình Gợi ý Trước: Từ Con số 0 đến Thành thạo)

Thay vì đổ ra một sơ đồ kiến trúc phức tạp ngay lập tức, hãy cùng xây dựng RAG từ những nguyên lý đầu tiên qua năm bước tiến hóa **Bài toán → Gợi ý → Cơ chế**.

### Bước 0: Tại sao LLM Cần Bộ nhớ Ngoài?

- **Bài toán:** Giả sử bạn hỏi một LLM về đặc tả API nội bộ năm 2026 của công ty hoặc một bài báo nghiên cứu vừa công bố hôm qua. Tri thức của mô hình bị đóng băng bên trong các trọng số mạng nơ-ron (*bộ nhớ tham số*). Nếu sự kiện đó không có mặt, mô hình vẫn dự đoán các token nghe có vẻ hợp lý — tạo ra **ảo giác (hallucination)**.
- **Cách tiếp cận Ngây thơ:** Dán toàn bộ kho tri thức 50.000 trang vào lời nhắc (prompt).
- **Tại sao Thất bại:**
  1. Cửa sổ ngữ cảnh là hữu hạn, và cơ chế tự chú ý (self-attention) chuẩn của Transformer tăng theo bình phương ($`O(L^2)`$) độ dài lời nhắc $L$, khiến độ trễ và chi phí tính toán bùng nổ.
  2. Ngay cả khi nằm trong giới hạn ngữ cảnh, các nghiên cứu thực nghiệm chỉ ra hiệu ứng **"Thất lạc ở giữa" (Lost in the Middle)**: LLM chú ý mạnh vào phần đầu và phần cuối lời nhắc nhưng lại bỏ sót các sự kiện quan trọng nằm chìm ở giữa.
- **Nhận xét Cốt lõi (Gợi ý 1):** Hãy xem LLM như một *CPU suy luận* và kho tài liệu của bạn như *ổ đĩa lưu trữ ngoài*. Thay vì đưa toàn bộ $N$ tài liệu, hãy thiết kế một **bộ truy xuất (retriever)** nhanh dưới tuyến tính chỉ lấy ra $k$ đoạn văn liên quan nhất (thường $`k \in [3, 10]`$) rồi đặt chúng vào lời nhắc. Đó chính là **Tạo sinh Tăng cường Truy xuất (RAG)**.

### Bước 1: Cấp độ 1 ("Con số 0") — Naive RAG và Bốn Chế độ Lỗi

Một hệ thống **Naive RAG** tối thiểu hoạt động theo hai quy trình:

```text
[ĐÁNH CHỈ MỤC NGOẠI TUYẾN]
Tài liệu thô ──> Phân đoạn cố định ──> Mô hình Nhúng E(·) ──> Kho Vector (mảng phẳng)

[TRUY VẤN TRỰC TUYẾN]
Truy vấn q ──> E(q) ──> Quét Cosine Top-k ──> Lời nhắc [chunk_1..chunk_k + q] ──> LLM ──> Câu trả lời
```

Khi đã xây dựng Naive RAG, hãy thử nghiệm trên các truy vấn thực tế và quan sát bốn chế độ lỗi dễ đoán:

1. **Phá vỡ Ranh giới Đoạn văn (Chunk Boundary Destruction):** Cắt văn bản cứ mỗi 500 ký tự sẽ chém ngang giữa câu hoặc tách tiêu đề bảng khỏi các dòng dữ liệu của nó, phá hủy ngữ nghĩa ngay trước khi kịp đánh chỉ mục.
2. **Lệch Từ vựng so với Mù Mã định danh Chính xác:** Vector nhúng dày đặc xuất sắc với diễn đạt đồng nghĩa ("cách đặt lại thông tin đăng nhập" khớp với "khôi phục mật khẩu"), nhưng thường thất bại với mã lỗi chính xác (`ERR_409_CONFLICT`), mã SKU hoặc mã định danh hiếm — những nơi bắt buộc phải khớp từ vựng chính xác.
3. **Bức tường Độ trễ Vét cạn:** So sánh một vector truy vấn $`d = 1536`$ chiều với $`N = 10^6`$ đoạn văn đòi hỏi $`1.5 \times 10^9`$ phép nhân-cộng cho mỗi truy vấn ($`O(N \cdot d)`$) — quá chậm cho tìm kiếm tương tác.
4. **Rác vào, Ảo giác ra:** Nếu top-$k$ đoạn văn truy xuất được bị nhiễu hoặc lạc đề, LLM sẽ vẫn ngoan ngoãn tổng hợp ra một câu trả lời sai đầy tự tin.

### Bước 2: Cấp độ 2 ("Trung cấp") — Tại sao Truy xuất Kết hợp + RRF Đánh bại Tìm kiếm Đơn tín hiệu

- **Gợi ý 2 (Tư duy như người mô hình hóa CP):** Bạn đang có hai oracle trực giao:
  - **Oracle A (Từ vựng Thưa — Okapi BM25):** Dùng chỉ mục đảo (`term -> list of (doc_id, freq)`) để thưởng cho các khớp từ khóa chính xác hiếm gặp đồng thời làm bão hòa các từ lặp lại nhiều lần. Bị mù với từ đồng nghĩa.
  - **Oracle B (Ngữ nghĩa Dày đặc — Vector nhúng Bi-Encoder):** Ánh xạ độc lập truy vấn và đoạn văn vào $`\mathbb{R}^d`$ sao cho văn bản tương đồng ngữ nghĩa nằm gần nhau. Bị mù với mã định danh chính xác chưa từng gặp.
- **Cạm bẫy:** Có thể đơn giản tính `score = bm25(d) + cosine(d)` không? **Không!** Điểm BM25 không bị chặn trên (ví dụ: `[0, 45]`) và biến thiên mạnh theo độ dài truy vấn, trong khi độ tương đồng cosine nằm trong `[-1, 1]`. Mọi trọng số tuyến tính cố định đều gãy giữa các truy vấn.
- **Nhận xét Cốt lõi:** Hãy bỏ qua độ lớn điểm thô và hợp nhất theo **thứ hạng (ordinal ranks)**. **Hợp nhất Hạng Nghịch đảo (Reciprocal Rank Fusion — RRF)** gán cho mỗi tài liệu điểm $`1 / (60 + \text{rank}_r(d))`$ theo từng bộ truy xuất rồi cộng dồn giữa các bộ truy xuất (Cormack et al., 2009). Một đoạn văn được xếp hạng cao bởi *cả* BM25 lẫn tìm kiếm dày đặc sẽ tự động vọt lên đầu mà không cần siêu tham số hiệu chuẩn nào.

### Bước 3: Mở rộng Tìm kiếm Vector từ $`10^3`$ lên $`10^7`$ — Từ Cây k-D đến HNSW

- **Gợi ý 3:** Trong lập trình thi đấu 2D hoặc 3D, làm thế nào tránh quét vét cạn $`O(N)`$ để tìm láng giềng gần nhất? Ta phân hoạch không gian bằng **Cây k-D (k-D Tree)** ([OI Wiki — k-D Tree](https://oi-wiki.org/ds/kdt/)) và cắt tỉa các cây con có hộp bao xa hơn khoảng cách tốt nhất hiện tại.
- **Tại sao Cây k-D Gãy trong RAG:** Một vector nhúng LLM sống trong không gian $`d = 768`$ đến $`3072`$ chiều. Ở số chiều cao, siêu cầu truy vấn giao với hầu như mọi siêu hình chữ nhật song song trục, khiến việc cắt tỉa của Cây k-D suy biến về quét toàn bộ $`O(N)`$ (**Lời nguyền số chiều — Curse of Dimensionality**).
- **Bước đột phá (Danh sách nhảy → HNSW):** Hãy nhớ cách một **Danh sách nhảy (Skip List)** ([OI Wiki — Skip List](https://oi-wiki.org/ds/skiplist/)) đạt tốc độ tìm kiếm $`O(\log N)`$ trong 1D: xếp chồng các làn cao tốc thưa dần theo cấp số nhân lên trên tầng đáy dày đặc. Đồ thị **Hierarchical Navigable Small World (HNSW)** tổng quát hóa chính xác ý tưởng đó sang không gian mêtric bất kỳ:
  - Các tầng trên chứa số vector giảm theo cấp số nhân, nối với nhau bằng các cạnh "cao tốc" tầm xa — hạ độ cao tham lam nhảy xuyên không gian nhúng chỉ trong $`O(\log N)`$ bước.
  - Tầng 0 chứa mọi vector được nối với các láng giềng cục bộ — một phép **tìm kiếm chùm (beam search)** có giới hạn (dùng hai đống nhị phân độ rộng `efSearch`) tinh chỉnh vùng lân cận cục bộ chính xác trong vài mili-giây.

### Bước 4: Cấp độ 3 ("Thành thạo") — Xếp hạng lại Độ chính xác cao, Định tuyến Mô-đun & GraphRAG

- **Gợi ý 4 (Đánh đổi Độ phủ vs. Độ chính xác):** Một Bi-Encoder nhúng truy vấn $q$ và đoạn văn $p$ *riêng rẽ* để các đoạn văn có thể được đánh chỉ mục trước ngoại tuyến. Vì $q$ và $p$ không bao giờ chú ý chéo tới nhau theo từng token, các sắc thái tinh tế bị mất đi.
- **Truy xuất rồi Xếp hạng lại Hai Giai đoạn (Two-Stage Retrieve-then-Rerank):** Dùng kết hợp BM25 + HNSW + RRF để lấy rẻ top $`K = 50`$ ứng viên trong thời gian $`O(\log N)`$ (**độ phủ cao — high recall**). Sau đó chỉ đưa 50 cặp `(query, chunk)` đó qua một **Cross-Encoder Reranker** chạy chú ý đầy đủ trên `[query; chunk]` để chọn ra top $`k = 5`$ cuối cùng (**độ chính xác cao — high precision**).
- **Vượt ra ngoài Đoạn văn Phẳng (Agentic & GraphRAG):** Điều gì xảy ra nếu người dùng hỏi một câu toàn cục hoặc đa bước ("Các chế độ lỗi của pin Nhà cung cấp A ảnh hưởng thế nào đến tiến độ thu hồi Sản phẩm B?") có đáp án trải dài trên 4 tài liệu rời rạc? Truy xuất đoạn văn phẳng top-$k$ sẽ bỏ lỡ các sự kiện bắc cầu. **GraphRAG** trích xuất đồ thị tri thức thực thể-quan hệ và dùng duyệt đa bước đường đi ngắn nhất / $`A^*`$ kết hợp tóm tắt cộng đồng để tổng hợp câu trả lời toàn cục, trong khi **Self-RAG / CRAG** bổ sung vòng tự kiểm tra tường minh để chấm điểm bằng chứng truy xuất và kích hoạt viết lại truy vấn hoặc tìm kiếm web dự phòng khi độ tin cậy thấp (Gao et al., 2023/2024).

---

## 3. Lý thuyết Hình thức & Chứng minh

Phần này đặt nền móng toán học chặt chẽ cho từng giai đoạn của RAG thông qua công thức định nghĩa, chứng minh tính đúng đắn và suy diễn độ phức tạp, tích hợp tường minh **OI Wiki**, **Tuyển tập luận văn Đội tuyển Quốc gia Trung Quốc (国家集训队论文)** và các công trình IR/RAG kinh điển.

### 3.1 Công thức Xác suất của RAG (Lewis et al., 2020)

Cho truy vấn đầu vào $x$ và chuỗi token đầu ra đích $`y = (y_1, \dots, y_T)`$, RAG đưa vào biến tài liệu ẩn $`z \in \mathcal{D}`$ được điều phối bởi một **bộ truy xuất (retriever)** phi tham số $`p_\eta(z \mid x)`$ và một **bộ tạo sinh (generator)** tham số $`p_\theta(y_i \mid x, z, y_{1:i-1})`$. Việc tính tổng biên chính xác trên toàn bộ $`N = \lvert \mathcal{D} \rvert`$ tài liệu là bất khả thi, nên RAG cắt tổng về top-$k$ tài liệu truy xuất được $`\mathcal{Z}_k = \text{top-}k(p_\eta(\cdot \mid x))`$.

1. **RAG-Sequence** lấy biên ở cấp toàn bộ chuỗi (cùng một tài liệu $z$ sinh ra mọi token của $y$):

```math
p_{\text{RAG-Sequence}}(y \mid x) \approx \sum_{z \in \mathcal{Z}_k} p_\eta(z \mid x) \prod_{i=1}^{T} p_\theta(y_i \mid x, z, y_{1:i-1})
```

2. **RAG-Token** lấy biên tại từng bước giải mã (các token khác nhau có thể lấy bằng chứng từ các tài liệu truy xuất khác nhau):

```math
p_{\text{RAG-Token}}(y \mid x) \approx \prod_{i=1}^{T} \sum_{z \in \mathcal{Z}_k} p_\eta(z \mid x)\, p_\theta(y_i \mid x, z, y_{1:i-1})
```

3. **In-Context RAG Hiện đại** (tiêu chuẩn cho các LLM cửa sổ ngữ cảnh dài) thay phép lấy biên tường minh bằng điều kiện đồng thời trên chuỗi nối top-$k$ đoạn văn $`C_k = [z_1; z_2; \dots; z_k]`$:

```math
p_{\text{InContext-RAG}}(y \mid x) = \prod_{i=1}^{T} p_\theta(y_i \mid x, C_k, y_{1:i-1})
```

Cách này chỉ cần một lượt lan truyền xuôi/giải mã LLM duy nhất thay vì $k$ lượt song song, đồng thời cho phép tự chú ý đối chiếu chéo các sự kiện trên cả $k$ đoạn văn cùng lúc.

### 3.2 Truy xuất Từ vựng Thưa: Okapi BM25 & Chứng minh Bão hòa

Theo Robertson & Zaragoza (2009), với truy vấn $`Q = \{q_1, \dots, q_m\}`$ và tài liệu $D$ có độ dài $`\lvert D \rvert`$ trong kho $N$ tài liệu với độ dài trung bình $`\text{avgdl} = \frac{1}{N}\sum_{D'} \lvert D' \rvert`$, điểm liên quan Okapi BM25 là:

```math
\operatorname{BM25}(D, Q) = \sum_{i=1}^{m} \operatorname{IDF}(q_i) \cdot \frac{f(q_i, D) \cdot (k_1 + 1)}{f(q_i, D) + k_1 \cdot \left(1 - b + b \cdot \frac{\lvert D \rvert}{\text{avgdl}}\right)}
```

với hàm IDF không âm dạng Lucene/Robertson–Sparck Jones:

```math
\operatorname{IDF}(q_i) = \ln\!\left(\frac{N - n(q_i) + 0.5}{n(q_i) + 0.5} + 1\right)
```

trong đó $`f(q_i, D)`$ là tần suất thuật ngữ $`q_i`$ trong $D$, $`n(q_i)`$ là tần suất tài liệu của $`q_i`$, $`k_1 \in [1.2, 2.0]`$ (mặc định $`1.5`$) và $`b \in [0, 1]`$ (mặc định $`0.75`$).

**Định lý 1 (Tính Bão hòa Lõm của Tần suất Từ trong BM25).** *Đặt $`K_D = 1 - b + b \cdot \frac{\lvert D \rvert}{\text{avgdl}} > 0`$ và $`k_1 > 0`$. Xét thừa số TF $`g(f) = \frac{f(k_1 + 1)}{f + k_1 K_D}`$ với $`f \ge 0`$. Khi đó $`g(f)`$ tăng ngặt, lõm ngặt và bị chặn tiệm cận bởi $`k_1 + 1`$ khi $`f \to \infty`$.*

*Chứng minh.* Lấy đạo hàm của $`g(f)`$ theo $f$:

```math
g'(f) = \frac{(k_1 + 1) k_1 K_D}{(f + k_1 K_D)^2} > 0, \qquad g''(f) = -\frac{2(k_1 + 1) k_1 K_D}{(f + k_1 K_D)^3} < 0
```

Hơn nữa, $`\lim_{f \to \infty} g(f) = \lim_{f \to \infty} \frac{k_1 + 1}{1 + k_1 K_D / f} = k_1 + 1`$. $`\square`$

**Hệ quả Thực tế:** Khác với TF-IDF thô (nơi lặp lại một từ khóa 100 lần làm phồng điểm lên $`100\times`$), BM25 đảm bảo một tài liệu khớp **ba thuật ngữ truy vấn phân biệt mỗi từ một lần** luôn đạt điểm cao hơn một tài liệu rác lặp lại **một thuật ngữ truy vấn 100 lần**.

**Độ phức tạp Đánh chỉ mục Từ vựng (OI Wiki + Luận văn Đội tuyển Quốc gia Trung Quốc):**
- Lưu chỉ mục đảo bằng Bảng băm ([OI Wiki — Hash Table](https://oi-wiki.org/ds/hash/)) hoặc Trie ([OI Wiki — Trie](https://oi-wiki.org/string/trie/)) ánh xạ mỗi thuật ngữ truy vấn $`q_i`$ sang danh sách xuất hiện $`P(q_i)`$ trong thời gian $`O(\lvert q_i \rvert)`$.
- Đánh giá BM25 trên truy vấn $Q$ chỉ duyệt những tài liệu chứa ít nhất một thuật ngữ truy vấn, tốn thời gian $`O\!\left(\sum_{i=1}^m \lvert P(q_i) \rvert\right)`$, tiếp theo là trích xuất Top-$k$ qua min-heap kích thước $k$ ([OI Wiki — Binary Heap](https://oi-wiki.org/ds/binary-heap/)) trong $`O(C \log k)`$ (với $C$ là số tài liệu ứng viên chạm tới).
- Khi thực hiện lọc đa từ khóa thông lượng cao, che giấu PII hoặc tách token theo từ điển trên luồng tài liệu, **王赟 (2006)** (*《Trie图的构建、活用与改进》*) chứng minh rằng việc hoàn thiện bảng chuyển trạng thái của Otomat AC thành **Đồ thị Trie (Trie Graph)** loại bỏ hoàn toàn vòng lặp nhảy liên kết `fail` lúc chạy, đảm bảo chi phí chuyển trạng thái nghiêm ngặt $`O(1)`$ mỗi ký tự và thời gian quét $`O(T + \text{matches})`$ trên tài liệu độ dài $T$. **董华星 (2009)** (*《浅析字母树在信息学竞赛中的应用》*) tổng quát hóa thêm cây tiền tố thành **0-1 Trie**, thực hiện tìm kiếm láng giềng gần nhất/xa nhất mức bit chính xác trong $`O(\log V)`$ mỗi truy vấn — phiên bản rời rạc tương đương chính xác của tìm kiếm vector dày đặc (và áp dụng trực tiếp cho vector nhúng lượng tử hóa nhị phân / Hamming-LSH).

### 3.3 Truy xuất Dày đặc: Bi-Encoder, Tương đương trên Siêu cầu Đơn vị & InfoNCE

Trong Dense Passage Retrieval (Karpukhin et al., 2020), bộ mã hóa truy vấn $`E_Q`$ và bộ mã hóa đoạn văn $`E_P`$ ánh xạ văn bản vào $`\mathbb{R}^d`$. Độ tương đồng được đo bằng độ tương đồng cosine:

```math
\operatorname{sim}(q, p) = \frac{E_Q(q)^\top E_P(p)}{\lVert E_Q(q) \rVert_2 \, \lVert E_P(p) \rVert_2}
```

**Mệnh đề 1 (Sự Tương đương giữa Cosine, Tích vô hướng và Khoảng cách $`L_2`$ trên $`\mathbb{S}^{d-1}`$).** *Nếu mọi vector nhúng truy vấn và đoạn văn được chuẩn hóa $`L_2`$ sao cho $`\lVert \hat{q} \rVert_2 = \lVert \hat{p} \rVert_2 = 1`$, thì:*

```math
\lVert \hat{q} - \hat{p} \rVert_2^2 = \lVert \hat{q} \rVert_2^2 + \lVert \hat{p} \rVert_2^2 - 2\hat{q}^\top \hat{p} = 2\bigl(1 - \operatorname{sim}(q, p)\bigr)
```

*Chứng minh.* Suy ra trực tiếp bằng cách khai triển bình phương chuẩn Euclid và thay $`\lVert \hat{q} \rVert_2 = \lVert \hat{p} \rVert_2 = 1`$. Do đó cực tiểu hóa khoảng cách Euclid, cực tiểu hóa khoảng cách cosine $`1 - \hat{q}^\top \hat{p}`$ và giải bài toán Tìm kiếm Tích vô hướng Cực đại (MIPS) đều cho ra **cùng một thứ tự xếp hạng duy nhất**. $`\square`$

Các Bi-Encoder được huấn luyện bằng **hàm mất mát tương phản InfoNCE** trên đoạn văn dương tính $`p_i^+`$ và các đoạn văn âm tính $`\{p_{i,j}^-\}_{j=1}^m`$ (kết hợp mẫu âm trong lô và mẫu âm khó từ BM25) với hệ số nhiệt độ $`\tau > 0`$:

```math
\mathcal{L}\!\left(q_i, p_i^+, \{p_{i,j}^-\}\right) = -\log \frac{\exp\!\left(\operatorname{sim}(q_i, p_i^+)/\tau\right)}{\exp\!\left(\operatorname{sim}(q_i, p_i^+)/\tau\right) + \sum_{j=1}^{m} \exp\!\left(\operatorname{sim}(q_i, p_{i,j}^-)/\tau\right)}
```

### 3.4 Tìm kiếm Không gian Chính xác (Cây k-D), Cắt tỉa Hợp lệ & Lời nguyền Số chiều

Trong không gian số chiều thấp ($`d \in \{2, 3\}`$), một **Cây k-D (k-D Tree)** ([OI Wiki — k-D Tree](https://oi-wiki.org/ds/kdt/)) phân hoạch đệ quy tập điểm tại trung vị dọc theo trục có phương sai lớn nhất (hoặc trục luân phiên $`\text{depth} \bmod d`$) trong thời gian xây dựng $`O(n \log n)`$. Mỗi cây con $u$ duy trì siêu hình chữ nhật bao song song trục $`\prod_{j=0}^{d-1} [L_{u,j}, R_{u,j}]`$.

Với truy vấn $q$, bình phương khoảng cách Euclid nhỏ nhất có thể từ $q$ tới *bất kỳ* điểm nào bên trong cây con $u$ là:

```math
\operatorname{dist}_{\min}^2(q, u) = \sum_{j=0}^{d-1} \max\!\left(0,\; L_{u,j} - q_j,\; q_j - R_{u,j}\right)^2
```

**Định lý 2 (Bất biến Cắt tỉa Hợp lệ — 齐鑫 2005 & OI Wiki).** *Duy trì một max-heap kích thước $k$ lưu $k$ bình phương khoảng cách nhỏ nhất tìm thấy cho đến hiện tại, với ngưỡng hiện hành $`r_k^2`$ ($`+\infty`$ nếu mới duyệt ít hơn $k$ điểm). Bỏ qua cây con $u$ bất cứ khi nào $`\operatorname{dist}_{\min}^2(q, u) \ge r_k^2`$ không bao giờ loại bỏ bất kỳ láng giềng gần nhất top-$k$ thực sự nào.*

*Chứng minh.* Mọi điểm $`x \in \text{subtree}(u)`$ đều thỏa $`L_{u,j} \le x_j \le R_{u,j}`$ với mọi $`j \in \{0, \dots, d-1\}`$. Do đó với mỗi tọa độ $j$, $`\lvert x_j - q_j \rvert \ge \max(0, L_{u,j} - q_j, q_j - R_{u,j})`$. Cộng bình phương theo mọi chiều cho ta $`\lVert x - q \rVert_2^2 \ge \operatorname{dist}_{\min}^2(q, u) \ge r_k^2`$. Vì đã có $k$ điểm đạt khoảng cách $`\le r_k^2`$, $x$ không thể cải thiện ngặt đống top-$k$. Đây chính là một thể hiện chuẩn mực của khung cắt tỉa cận dưới hợp lệ được **齐鑫 (2005)** (*《搜索方法中的剪枝优化》*) hình thức hóa. $`\square`$

**Tại sao Cây Không gian Chính xác Sụp đổ ở Số chiều cao:**
- Như đã phân tích trong [OI Wiki — k-D Tree](https://oi-wiki.org/ds/kdt/) và **林立 (2021)** (*《浅析一些维护二维点的算法》*), truy vấn miền trực giao trên Cây k-D $d$ chiều tốn thời gian $`O(n^{1 - 1/d})`$. Với $`d = 2`$, $`n^{1/2}`$ rất nhanh; nhưng với $`d = 1536`$, $`n^{1 - 1/1536} \approx n^{0.99935} \approx n`$.
- Hơn nữa, với $n$ điểm độc lập cùng phân phối trong không gian số chiều cao, tỷ số giữa khoảng cách tới láng giềng gần nhất và khoảng cách tới láng giềng xa nhất hội tụ về $1$, nghĩa là hầu như mọi hộp bao đều thỏa $`\operatorname{dist}_{\min}^2(q, u) < r_k^2`$, làm vô hiệu hóa hoàn toàn việc cắt tỉa. Do đó RAG thực tế thay thế cây không gian chính xác bằng **Tìm kiếm Láng giềng Gần nhất Xấp xỉ (ANNS)**.

### 3.5 Từ Danh sách nhảy đến HNSW: Chứng minh Phân tầng Xác suất & Độ phức tạp

Đồ thị **Hierarchical Navigable Small World (HNSW)** (Malkov & Yashunin, 2018/2020) nâng trực tiếp cấu trúc phân tầng xác suất của **Danh sách nhảy (Skip List)** ([OI Wiki — Skip List](https://oi-wiki.org/ds/skiplist/)) lên các đồ thị mêtric số chiều cao.

Khi chèn một vector $x$ vào chỉ mục HNSW với tham số bậc tối đa $`M \ge 2`$, tầng cực đại $l$ của nó được lấy mẫu độc lập theo:

```math
l = \left\lfloor -\ln\!\left(U\right) \cdot m_L \right\rfloor, \qquad U \sim \operatorname{Uniform}(0, 1), \qquad m_L = \frac{1}{\ln M}
```

**Định lý 3 (Bộ nhớ Phân tầng & Chiều cao Logarit của HNSW — 魏冉 2005 & Malkov & Yashunin 2018).** *Theo quy tắc lấy mẫu trên với $`p = e^{-1/m_L} = 1/M \in (0, 1/2]`$:*
1. *Mỗi nút đạt tới tầng $`\ge k`$ với xác suất chính xác $`P(l \ge k) = p^k = M^{-k}`$.*
2. *Tổng số bản sao nút kỳ vọng trên tất cả các tầng là $`\frac{N}{1 - p} = \frac{M}{M - 1} N = O(N)`$.*
3. *Tầng cao nhất $`L_{\max} = \max_{1 \le i \le N} l_i`$ thỏa $`P(L_{\max} \ge c \log_M N) \le N^{1 - c}`$ với mọi $`c > 1`$, nên $`L_{\max} = O(\log_M N)`$ với xác suất cao.*

*Chứng minh.*
1. Theo định nghĩa hàm phần nguyên dưới, $`l \ge k \iff -\ln(U) \cdot m_L \ge k \iff U \le e^{-k/m_L} = M^{-k}`$. Vì $`U \sim \operatorname{Uniform}(0, 1)`$, ta có $`P(l \ge k) = M^{-k} = p^k`$.
2. Theo tính tuyến tính của kỳ vọng, cộng kỳ vọng số nút trên mọi tầng $`k = 0, 1, 2, \dots`$ cho chuỗi hình học:

```math
\mathbb{E}\!\left[\sum_{k=0}^{\infty} \lvert V_k \rvert\right] = \sum_{k=0}^{\infty} N p^k = \frac{N}{1 - p} = \frac{M}{M - 1} N
```

Với giá trị điển hình $`M = 16`$, toàn bộ các tầng phía trên cộng lại chỉ tốn thêm $`1/15 \approx 6.7\%`$ bản ghi nút!
3. Áp dụng bất đẳng thức hợp (union bound) trên tất cả $N$ nút được lấy mẫu độc lập:

```math
P(L_{\max} \ge c \log_M N) \le \sum_{i=1}^{N} P(l_i \ge c \log_M N) \le N \cdot M^{-c \log_M N} = N \cdot N^{-c} = N^{1 - c}
```

Đặt $`c = 2`$ cho $`P(L_{\max} \ge 2 \log_M N) \le 1/N`$. Kết quả này phản ánh chính xác phép phân tích chiều cao xác suất và độ dài đường tìm kiếm kỳ vọng $`O(\log n)`$ của Danh sách nhảy đã được chứng minh trong **魏冉 (2005)** (*《让算法的效率“跳起来”！——浅谈“跳跃表”的相关操作及其应用》*) và mở rộng sang lối tắt đoạn hình học trong **李骥扬 (2009)** (*《线段跳表——跳表的一个拓展》*). $`\square`$

**Độ phức tạp Truy vấn:** Đi xuống tham lam qua $`L_{\max} = O(\log_M N)`$ tầng trên kiểm tra $`O(M)`$ láng giềng mỗi bước, tiếp theo là tìm kiếm chùm độ rộng `efSearch` ở tầng 0. Trên thực nghiệm, tổng số phép đánh giá khoảng cách tăng theo $`O(d \cdot \log N)`$ mỗi truy vấn — biến một lượt quét $`10^6`$ vector từ hàng giây xuống độ trễ dưới mili-giây.

### 3.6 Hợp nhất Hạng Nghịch đảo (RRF) & Các Chỉ số Đánh giá

Cho tập bộ truy xuất $`\mathcal{R}`$ (ví dụ: BM25 và Dense HNSW) cùng thứ hạng đánh chỉ số từ 1 là $`\operatorname{rank}_r(d) \in \{1, 2, \dots\}`$ của tài liệu $d$ trong bộ truy xuất $r$ (Cormack et al., 2009):

```math
\operatorname{RRF}(d) = \sum_{r \in \mathcal{R}} \frac{1}{k_{\text{rrf}} + \operatorname{rank}_r(d)}, \qquad k_{\text{rrf}} = 60
```

**Mệnh đề 2 (Ưu thế Đồng thuận dưới RRF).** *Với $`k_{\text{rrf}} = 60`$ và hai bộ truy xuất, một tài liệu đứng hạng 5 ở cả hai bộ truy xuất luôn đạt điểm cao ngặt hơn một tài liệu đứng hạng 1 ở đúng một bộ truy xuất và vắng mặt ở bộ còn lại.*

*Chứng minh.* $`\frac{1}{60 + 5} + \frac{1}{60 + 5} = \frac{2}{65} \approx 0.03077 > \frac{1}{60 + 1} = \frac{1}{61} \approx 0.01639`$. Hằng số làm mượt $`k_{\text{rrf}} = 60`$ triệt tiêu nhiễu từ bộ truy xuất đơn lẻ đồng thời thưởng mạnh cho sự đồng thuận chéo giữa các bộ truy xuất, hoàn toàn bất biến với đơn vị điểm số. $`\square`$

**Đánh giá Định lượng (Chỉ số IR & RAGAS — Es et al., 2023):**
Để chuyển từ đoán mò sang kỹ thuật chuẩn mực, hãy đánh giá riêng tầng truy xuất và tầng tạo sinh:
1. **Các Chỉ số Truy xuất Tất định:**
   - **Recall@k:** Tỷ lệ các đoạn văn liên quan chuẩn (ground-truth) xuất hiện trong danh sách top-$k$ truy xuất được.
   - **MRR:** Trung bình của $`1 / \text{rank}_1`$ cho đoạn văn liên quan đầu tiên trên tập truy vấn.
   - **NDCG@k (Normalized Discounted Cumulative Gain):**

```math
\operatorname{DCG}@k = \sum_{i=1}^{k} \frac{2^{\text{rel}_i} - 1}{\log_2(i + 1)}, \qquad \operatorname{NDCG}@k = \frac{\operatorname{DCG}@k}{\operatorname{IDCG}@k}
```

2. **Bộ ba RAGAS Không cần Đáp án Tham chiếu (LLM-as-Judge):**
   - **Độ trung thực (Faithfulness):** Tỷ lệ các mệnh đề nguyên tử trong câu trả lời sinh ra được hỗ trợ logic bởi ngữ cảnh truy xuất (đo trực tiếp hiện tượng ảo giác).
   - **Độ liên quan của Câu trả lời (Answer Relevance):** Mức độ khớp ngữ nghĩa giữa câu trả lời sinh ra và câu hỏi của người dùng.
   - **Độ chính xác & Độ phủ Ngữ cảnh (Context Precision & Recall):** Liệu các đoạn liên quan có được xếp lên đầu hay không và mọi sự kiện chuẩn cần thiết đã được truy xuất đầy đủ chưa.

---

## 4. Các Biến thể, Mở rộng & Tối ưu Hằng số

### 4.1 Kỹ thuật Phân đoạn & Truy xuất Tài liệu Cha (Nhỏ-sang-Lớn)

Phân đoạn (chunking) là đòn bẩy số 1 cho người mới bắt đầu vì không bộ truy xuất nào có thể khôi phục thông tin đã bị phá hủy ngay từ lúc nạp dữ liệu:

- **Phân đoạn Đệ quy Nhận biết Cấu trúc (Recursive Structure-Aware Chunking):** Tách phân cấp theo tiêu đề Markdown → đoạn văn → câu → token (thường `256–512` token với `10%–20%` chồng lấp để các sự kiện vắt ngang ranh giới vẫn nguyên vẹn).
- **Truy xuất Tài liệu Cha / Nhỏ-sang-Lớn (Parent-Document / Small-to-Big Retrieval):** Đánh chỉ mục các đoạn con nhỏ (`128–200` token) để vector nhúng dày đặc giữ được tiêu điểm sắc nét, nhưng lưu kèm con trỏ `parent_id` tới phần cha bao ngoài kích thước `800–1200` token. Khi truy vấn, tìm kiếm trên vector con rồi nạp các phần cha đã khử trùng lặp vào lời nhắc LLM.
- **Khử trùng lặp Phân đoạn:** Dùng băm trượt đa thức kép ([OI Wiki — String Hash](https://oi-wiki.org/string/hash/)) hoặc MinHash shingling để loại bỏ tiêu đề/chân trang lặp lại trước khi đánh chỉ mục.

### 4.2 Tiền truy xuất, Xếp hạng lại bằng Cross-Encoder & Độ đa dạng (MMR)

- **Tối ưu Truy vấn Tiền truy xuất:**
  - **Viết lại Truy vấn & Mở rộng Đa truy vấn (Query Rewriting & Multi-Query Expansion):** Viết lại các câu hỏi nối tiếp trong hội thoại ("Còn bộ nhớ của nó thì sao?") thành truy vấn tìm kiếm độc lập, hoặc sinh 3–4 cách diễn đạt tương đương rồi hợp nhất qua RRF.
  - **HyDE (Hypothetical Document Embeddings):** Yêu cầu LLM phác thảo một câu trả lời giả định ngắn, nhúng bản phác thảo đó và tìm các tài liệu thật gần nó nhất trong không gian nhúng (thu hẹp sự bất đối xứng từ vựng giữa câu hỏi và câu trả lời).
- **Truy xuất rồi Xếp hạng lại Hai Giai đoạn:** Bi-Encoder + BM25 + RRF lấy top-50 ứng viên trong $`O(\log N)`$; một **Cross-Encoder** (ví dụ: BGE-Reranker, Cohere Rerank) chấm điểm đồng thời cả 50 cặp `[query; chunk]` và giữ lại top-5.
- **Độ liên quan Biên Cực đại (Maximal Marginal Relevance — MMR):** Tránh lãng phí token ngữ cảnh cho 5 đoạn gần trùng hệt nhau bằng cách chọn tham lam tài liệu tiếp theo $`d \in R \setminus S`$ cực đại hóa:

```math
\operatorname{MMR}(d) = \lambda \cdot \operatorname{sim}(q, d) - (1 - \lambda) \cdot \max_{d' \in S} \operatorname{sim}(d, d')
```

trong đó $`\lambda \in [0.5, 0.8]`$ cân bằng giữa mức độ liên quan tới truy vấn và độ dư thừa so với tập đã chọn $S$.

### 4.3 Mở rộng Modular, Agentic & GraphRAG

- **Self-RAG & Corrective RAG (CRAG):** Chèn một bộ đánh giá độ liên quan gọn nhẹ giữa tầng truy xuất và tạo sinh. Nếu các đoạn truy xuất đạt điểm dưới ngưỡng tin cậy, **CRAG** loại bỏ các đoạn nhiễu và kích hoạt viết lại truy vấn hoặc tìm kiếm web bên ngoài thay vì ép LLM sinh ảo giác (Gao et al., 2023/2024).
- **GraphRAG (Đa bước & Tổng hợp Toàn cục):** Trích xuất các bộ ba `(entity, relation, entity)` vào đồ thị tri thức. Các truy vấn đa bước cục bộ chạy đường đi ngắn nhất có trọng số hoặc tìm kiếm $`A^*`$ ([OI Wiki — Shortest Path](https://oi-wiki.org/graph/shortest-path/), [OI Wiki — A* Search](https://oi-wiki.org/search/astar/)) để lấy ra chuỗi bằng chứng liên kết; các truy vấn toàn cục trên toàn kho tài liệu tóm tắt các cộng đồng đồ thị phân cấp.

### 4.4 Bộ nhớ Chỉ mục Vector & Tối ưu Hằng số trong `C++23`

Ở quy mô lớn, băng thông RAM chi phối độ trễ tìm kiếm vector. So sánh các đánh đổi chỉ mục cho $`N = 10^6`$ vector nhúng số chiều $`d = 1536`$ (Jégou et al., 2011; Johnson et al., 2019):

| Loại Chỉ mục | Lưu trữ Vector Thô | Độ phức tạp Truy vấn Điển hình | Recall@10 | Trường hợp Sử dụng Tốt nhất |
| --- | --- | --- | --- | --- |
| Phẳng Chính xác (`IndexFlatIP`) | $`6.14\text{ GB}`$ (float32) | $`O(N \cdot d)`$ | `100%` | $`N \le 5 \times 10^4`$, chuẩn đối chiếu chính xác |
| HNSW (`IndexHNSWFlat`, $`M=16`$) | $`6.14\text{ GB}`$ + $`\approx 0.26\text{ GB}`$ đồ thị | $`O(d \cdot \log N)`$ | `95%–99%` | RAG trực tuyến độ trễ thấp ($`10^5 \le N \le 10^7`$) |
| HNSW Lượng tử hóa Vô hướng (FP16 / Int8) | $`3.07\text{ GB}`$ (FP16) / $`1.54\text{ GB}`$ (Int8) | $`O(d \cdot \log N)`$ | `94%–98%` | Máy chủ thực tế giới hạn bộ nhớ |
| IVF-PQ (`m = 64` vector con, 8-bit) | $`64\text{ MB}`$ (nén $`96\times`$) | $`O(n_{\text{probe}} \cdot \frac{N}{n_{\text{list}}} \cdot m)`$ | `80%–92%` | Kho tỷ vector (chấm lại ứng viên đầu bằng vector chính xác) |

**Các Tối ưu Hằng số Tác động Cao trong `C++23`:**
1. **Mảng Dấu thời gian Đã thăm (`O(1)` Reset):** Tuyệt đối không dùng `std::unordered_set<int>` hay `std::fill` trên mảng `visited` kích thước $N$ ở mỗi truy vấn HNSW. Duy trì `std::vector<uint32_t> vis_stamp(N, 0)` và tăng `++cur_stamp` cho mỗi truy vấn (`vis_stamp[u] == cur_stamp` tốn $`O(1)`$ và không cấp phát bộ nhớ!).
2. **Bố cục Vector Phẳng Liên tiếp:** Lưu toàn bộ vector nhúng trong một `std::vector<float>` duy nhất kích thước $`N \times d`$ (hàng $i$ tại vị trí `i * d`) thay vì `std::vector<std::vector<float>>`. Cách này triệt tiêu nhảy con trỏ (pointer chasing) và mở khóa tự động vector hóa SIMD AVX2/NEON cho phép nhân vô hướng.
3. **Trích xuất Top-$k$ bằng Min-Heap:** Với $C$ tài liệu ứng viên và $k$ nhỏ, duy trì một min-heap kích thước $k$ trong $`O(C \log k)`$ thay vì sắp xếp toàn bộ $C$ phần tử trong $`O(C \log C)`$.

---

## 5. Cài đặt Tham chiếu Chuẩn mực (`C++23`) & Hàng rào Phòng tránh Lỗi

Dưới đây là một **Bộ máy Truy xuất Kết hợp Mini-RAG bằng `C++23`** hoàn chỉnh, tự độc lập, sẵn sàng cho môi trường thi đấu, cài đặt đầy đủ:
1. **Chỉ mục đảo Okapi BM25** (danh sách xuất hiện đã tách token, IDF Robertson–Sparck Jones chính xác, bão hòa TF, chuẩn hóa độ dài, trích xuất Top-$k$ bằng min-heap $`O(C \log k)`$).
2. **Đồ thị Lân cận Đa tầng HNSW** (lấy mẫu tầng hàm mũ kiểu Danh sách nhảy $`m_L = 1 / \ln M`$, hạ tầng tham lam ở các tầng trên, tìm kiếm chùm hai đống `efSearch` ở tầng 0, mảng dấu thời gian đã thăm $`O(1)`$, lưu trữ phẳng liên tiếp `std::vector<float>`).
3. **Hợp nhất Hạng Nghịch đảo (RRF, $`k_{\text{rrf}} = 60`$)** hợp nhất xếp hạng thưa BM25 và dày đặc HNSW.
4. **Tự kiểm thử Tất định & Stress-Test Độ phủ với Vét cạn** trong `main()` (khắc chế trực tiếp các lỗi `WRONG_ANSWER`).

```cpp
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <queue>
#include <random>
#include <span>
#include <string>
#include <string_view>
#include <unordered_map>
#include <utility>
#include <vector>

namespace mini_rag {

// Bộ tách token chữ-số ASCII viết thường.
std::vector<std::string> tokenize(std::string_view text) {
    std::vector<std::string> tokens;
    std::string cur;
    for (unsigned char ch : text) {
        if (std::isalnum(ch)) {
            cur.push_back(static_cast<char>(std::tolower(ch)));
        } else if (!cur.empty()) {
            tokens.push_back(std::move(cur));
            cur.clear();
        }
    }
    if (!cur.empty()) tokens.push_back(std::move(cur));
    return tokens;
}

// ---------- 1. Bộ truy xuất Từ vựng Thưa: Okapi BM25 ----------
class BM25Index {
public:
    explicit BM25Index(double k1 = 1.5, double b = 0.75) : k1_(k1), b_(b) {}

    void add_document(int doc_id, std::string_view text) {
        auto tokens = tokenize(text);
        if (doc_id >= static_cast<int>(doc_len_.size())) {
            doc_len_.resize(doc_id + 1, 0);
        }
        doc_len_[doc_id] = static_cast<int>(tokens.size());
        total_tokens_ += static_cast<int64_t>(tokens.size());
        ++num_docs_;

        std::unordered_map<std::string, int> tf;
        for (const auto& tok : tokens) ++tf[tok];
        for (const auto& [term, freq] : tf) {
            postings_[term].emplace_back(doc_id, freq);
        }
    }

    // Trả về top-k (doc_id, bm25_score) sắp xếp giảm dần theo điểm, tăng dần theo doc_id.
    std::vector<std::pair<int, double>> search(std::string_view query, int k) const {
        if (num_docs_ == 0 || k <= 0) return {};
        auto q_tokens = tokenize(query);
        if (q_tokens.empty()) return {};

        const double avgdl = std::max(1.0, static_cast<double>(total_tokens_) / num_docs_);
        std::unordered_map<int, double> scores;

        for (const auto& q : q_tokens) {
            auto it = postings_.find(q);
            if (it == postings_.end()) continue;
            const auto& plist = it->second;
            const double df = static_cast<double>(plist.size());
            const double idf = std::log((num_docs_ - df + 0.5) / (df + 0.5) + 1.0);

            for (const auto& [doc_id, tf] : plist) {
                const double norm = 1.0 - b_ + b_ * (doc_len_[doc_id] / avgdl);
                const double tf_part = (tf * (k1_ + 1.0)) / (tf + k1_ * norm);
                scores[doc_id] += idf * tf_part;
            }
        }

        // Trích xuất Top-k bằng min-heap O(C log k) (phá hòa: doc_id nhỏ hơn thắng).
        auto cmp = [](const std::pair<double, int>& a, const std::pair<double, int>& b) {
            if (a.first != b.first) return a.first > b.first;
            return a.second < b.second;
        };
        std::priority_queue<std::pair<double, int>, std::vector<std::pair<double, int>>, decltype(cmp)> min_heap(cmp);

        for (const auto& [doc_id, sc] : scores) {
            min_heap.emplace(sc, doc_id);
            if (static_cast<int>(min_heap.size()) > k) min_heap.pop();
        }

        std::vector<std::pair<int, double>> res;
        res.reserve(min_heap.size());
        while (!min_heap.empty()) {
            res.emplace_back(min_heap.top().second, min_heap.top().first);
            min_heap.pop();
        }
        std::reverse(res.begin(), res.end());
        return res;
    }

private:
    double k1_, b_;
    int num_docs_ = 0;
    int64_t total_tokens_ = 0;
    std::vector<int> doc_len_;
    std::unordered_map<std::string, std::vector<std::pair<int, int>>> postings_;
};

// ---------- 2. Bộ truy xuất Vector Dày đặc: Mini-HNSW ----------
class MiniHNSW {
public:
    MiniHNSW(int dim, int M = 16, int ef_construction = 64, uint64_t seed = 42)
        : dim_(dim),
          M_(std::max(2, M)),
          M_max0_(2 * std::max(2, M)),
          ef_construction_(std::max(M, ef_construction)),
          m_L_(1.0 / std::log(static_cast<double>(std::max(2, M)))),
          rng_(seed) {}

    void add_vector(int doc_id, std::span<const float> raw_vec) {
        assert(static_cast<int>(raw_vec.size()) == dim_);
        const int idx = static_cast<int>(doc_ids_.size());
        doc_ids_.push_back(doc_id);

        // Lưu vector đã chuẩn hóa L2 liên tiếp trong bộ nhớ để tối ưu cache khi tính cosine.
        const size_t base = vectors_.size();
        vectors_.resize(base + dim_);
        double norm_sq = 0.0;
        for (int j = 0; j < dim_; ++j) {
            norm_sq += static_cast<double>(raw_vec[j]) * raw_vec[j];
        }
        const float inv_norm = (norm_sq > 1e-12) ? static_cast<float>(1.0 / std::sqrt(norm_sq)) : 0.0f;
        for (int j = 0; j < dim_; ++j) {
            vectors_[base + j] = raw_vec[j] * inv_norm;
        }

        const int level = sample_level();
        layers_.emplace_back(level + 1);
        vis_stamp_.push_back(0);

        if (entry_point_ == -1) {
            entry_point_ = idx;
            max_level_ = level;
            return;
        }

        const std::span<const float> q(vectors_.data() + base, dim_);
        int cur = entry_point_;

        // Pha 1: Hạ tầng tham lam từ max_level_ xuống level + 1.
        for (int lc = max_level_; lc > level; --lc) {
            cur = greedy_closest(q, cur, lc);
        }

        // Pha 2: Tìm kiếm chùm và nối cạnh hai chiều từ min(level, max_level_) xuống 0.
        for (int lc = std::min(level, max_level_); lc >= 0; --lc) {
            auto candidates = search_layer(q, cur, ef_construction_, lc);
            const int max_deg = (lc == 0) ? M_max0_ : M_;
            const int take = std::min(max_deg, static_cast<int>(candidates.size()));

            layers_[idx][lc].reserve(take);
            for (int i = 0; i < take; ++i) {
                int nb = candidates[i].second;
                layers_[idx][lc].push_back(nb);
                layers_[nb][lc].push_back(idx);
                if (static_cast<int>(layers_[nb][lc].size()) > max_deg) {
                    prune_neighbors(nb, lc, max_deg);
                }
            }
            if (!candidates.empty()) cur = candidates[0].second;
        }

        if (level > max_level_) {
            max_level_ = level;
            entry_point_ = idx;
        }
    }

    // Trả về top-k (doc_id, cosine_similarity) sắp xếp giảm dần.
    std::vector<std::pair<int, double>> search(std::span<const float> raw_query, int k, int ef_search = 64) {
        if (entry_point_ == -1 || k <= 0) return {};
        assert(static_cast<int>(raw_query.size()) == dim_);
        ef_search = std::max(ef_search, k);  // Hàng rào an toàn: efSearch bắt buộc >= k.

        std::vector<float> q(dim_);
        double norm_sq = 0.0;
        for (int j = 0; j < dim_; ++j) norm_sq += static_cast<double>(raw_query[j]) * raw_query[j];
        const float inv_norm = (norm_sq > 1e-12) ? static_cast<float>(1.0 / std::sqrt(norm_sq)) : 0.0f;
        for (int j = 0; j < dim_; ++j) q[j] = raw_query[j] * inv_norm;

        int cur = entry_point_;
        for (int lc = max_level_; lc > 0; --lc) {
            cur = greedy_closest(q, cur, lc);
        }
        auto best = search_layer(q, cur, ef_search, 0);

        const int out_n = std::min(k, static_cast<int>(best.size()));
        std::vector<std::pair<int, double>> res;
        res.reserve(out_n);
        for (int i = 0; i < out_n; ++i) {
            res.emplace_back(doc_ids_[best[i].second], 1.0 - static_cast<double>(best[i].first));
        }
        return res;
    }

    // Quét vét cạn chính xác phục vụ kiểm thử đơn vị / stress-test.
    std::vector<std::pair<int, double>> brute_force_search(std::span<const float> raw_query, int k) const {
        if (doc_ids_.empty() || k <= 0) return {};
        std::vector<float> q(dim_);
        double norm_sq = 0.0;
        for (int j = 0; j < dim_; ++j) norm_sq += static_cast<double>(raw_query[j]) * raw_query[j];
        const float inv_norm = (norm_sq > 1e-12) ? static_cast<float>(1.0 / std::sqrt(norm_sq)) : 0.0f;
        for (int j = 0; j < dim_; ++j) q[j] = raw_query[j] * inv_norm;

        std::vector<std::pair<double, int>> all;
        all.reserve(doc_ids_.size());
        for (int i = 0; i < static_cast<int>(doc_ids_.size()); ++i) {
            all.emplace_back(1.0 - cosine_dist(q, i), doc_ids_[i]);
        }
        std::sort(all.begin(), all.end(), [](const auto& a, const auto& b) {
            if (a.first != b.first) return a.first > b.first;
            return a.second < b.second;
        });
        std::vector<std::pair<int, double>> res;
        for (int i = 0; i < std::min(k, static_cast<int>(all.size())); ++i) {
            res.emplace_back(all[i].second, all[i].first);
        }
        return res;
    }

private:
    using DistNode = std::pair<float, int>;

    int sample_level() {
        std::uniform_real_distribution<double> dist(1e-12, 1.0);
        return static_cast<int>(std::floor(-std::log(dist(rng_)) * m_L_));
    }

    float cosine_dist(std::span<const float> q, int node_idx) const {
        const float* v = vectors_.data() + static_cast<size_t>(node_idx) * dim_;
        float dot = 0.0f;
        for (int j = 0; j < dim_; ++j) dot += q[j] * v[j];
        return 1.0f - dot;
    }

    int greedy_closest(std::span<const float> q, int cur, int lc) const {
        float cur_d = cosine_dist(q, cur);
        bool improved = true;
        while (improved) {
            improved = false;
            for (int nb : layers_[cur][lc]) {
                float d = cosine_dist(q, nb);
                if (d < cur_d) {
                    cur_d = d;
                    cur = nb;
                    improved = true;
                }
            }
        }
        return cur;
    }

    // Tìm kiếm chùm hai đống trên tầng lc dùng mảng dấu thời gian đã thăm O(1).
    std::vector<DistNode> search_layer(std::span<const float> q, int ep, int ef, int lc) {
        if (++cur_stamp_ == 0) {
            std::fill(vis_stamp_.begin(), vis_stamp_.end(), 0);
            cur_stamp_ = 1;
        }
        vis_stamp_[ep] = cur_stamp_;

        // C: min-heap các ứng viên chờ mở rộng; W: max-heap lưu top-ef nút gần nhất.
        std::priority_queue<DistNode, std::vector<DistNode>, std::greater<DistNode>> C;
        std::priority_queue<DistNode> W;

        const float d0 = cosine_dist(q, ep);
        C.emplace(d0, ep);
        W.emplace(d0, ep);

        while (!C.empty()) {
            const auto [c_dist, c_node] = C.top();
            C.pop();
            if (c_dist > W.top().first && static_cast<int>(W.size()) >= ef) break;

            for (int nb : layers_[c_node][lc]) {
                if (vis_stamp_[nb] == cur_stamp_) continue;
                vis_stamp_[nb] = cur_stamp_;
                const float d = cosine_dist(q, nb);
                if (static_cast<int>(W.size()) < ef || d < W.top().first) {
                    C.emplace(d, nb);
                    W.emplace(d, nb);
                    if (static_cast<int>(W.size()) > ef) W.pop();
                }
            }
        }

        std::vector<DistNode> res;
        res.reserve(W.size());
        while (!W.empty()) {
            res.push_back(W.top());
            W.pop();
        }
        std::sort(res.begin(), res.end());
        return res;
    }

    void prune_neighbors(int node_idx, int lc, int max_deg) {
        const std::span<const float> v(vectors_.data() + static_cast<size_t>(node_idx) * dim_, dim_);
        auto& nbs = layers_[node_idx][lc];
        std::vector<DistNode> scored;
        scored.reserve(nbs.size());
        for (int nb : nbs) scored.emplace_back(cosine_dist(v, nb), nb);
        std::nth_element(scored.begin(), scored.begin() + max_deg, scored.end());
        nbs.clear();
        for (int i = 0; i < max_deg; ++i) nbs.push_back(scored[i].second);
    }

    int dim_, M_, M_max0_, ef_construction_;
    double m_L_;
    int entry_point_ = -1;
    int max_level_ = -1;
    uint32_t cur_stamp_ = 0;
    std::mt19937_64 rng_;
    std::vector<int> doc_ids_;
    std::vector<float> vectors_;
    std::vector<std::vector<std::vector<int>>> layers_;
    std::vector<uint32_t> vis_stamp_;
};

// ---------- 3. Hợp nhất Hạng Nghịch đảo (RRF, k = 60) ----------
std::vector<std::pair<int, double>> reciprocal_rank_fusion(
    const std::vector<std::vector<std::pair<int, double>>>& ranked_lists,
    int k_out,
    double k_rrf = 60.0) {
    std::unordered_map<int, double> fused;
    for (const auto& lst : ranked_lists) {
        for (size_t i = 0; i < lst.size(); ++i) {
            const int doc_id = lst[i].first;
            const double rank_1based = static_cast<double>(i + 1);  // Bắt buộc đánh chỉ số từ 1!
            fused[doc_id] += 1.0 / (k_rrf + rank_1based);
        }
    }

    std::vector<std::pair<int, double>> res(fused.begin(), fused.end());
    std::sort(res.begin(), res.end(), [](const auto& a, const auto& b) {
        if (std::abs(a.second - b.second) > 1e-12) return a.second > b.second;
        return a.first < b.first;
    });
    if (static_cast<int>(res.size()) > k_out) res.resize(k_out);
    return res;
}

}  // namespace mini_rag

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    // 1. Minh họa Mini Hybrid RAG (BM25 + HNSW + RRF)
    const std::vector<std::string> corpus = {
        "ERR_409_CONFLICT occurs when optimistic locking version mismatches in vector upsert.",
        "HNSW builds a multi-layer proximity graph inspired by skip lists for logarithmic ANN search.",
        "Okapi BM25 scores lexical relevance using term frequency saturation and length normalization.",
        "Reciprocal Rank Fusion combines sparse BM25 and dense semantic rankings without score calibration.",
        "GraphRAG uses shortest paths and community summaries for multi-hop reasoning across entities."
    };

    // Các vector nhúng ngữ nghĩa 4-D mẫu đã căn chỉnh theo cụm chủ đề.
    const std::vector<std::vector<float>> embeddings = {
        {0.95f, 0.10f, 0.05f, 0.05f},  // doc 0: error / upsert
        {0.10f, 0.92f, 0.20f, 0.10f},  // doc 1: HNSW / skip list
        {0.10f, 0.15f, 0.95f, 0.10f},  // doc 2: BM25
        {0.15f, 0.60f, 0.70f, 0.10f},  // doc 3: RRF hybrid
        {0.10f, 0.30f, 0.10f, 0.92f}   // doc 4: GraphRAG
    };

    mini_rag::BM25Index bm25;
    mini_rag::MiniHNSW hnsw(/*dim=*/4, /*M=*/8, /*ef_construction=*/32, /*seed=*/2026);
    for (int i = 0; i < static_cast<int>(corpus.size()); ++i) {
        bm25.add_document(i, corpus[i]);
        hnsw.add_vector(i, embeddings[i]);
    }

    const std::string query = "how to combine BM25 and dense vector rankings";
    const std::vector<float> q_vec = {0.10f, 0.58f, 0.72f, 0.10f};

    auto sparse_res = bm25.search(query, 5);
    auto dense_res = hnsw.search(q_vec, 5, 16);
    auto fused_res = mini_rag::reciprocal_rank_fusion({sparse_res, dense_res}, 3);

    assert(!fused_res.empty() && fused_res[0].first == 3);
    std::cout << "Hybrid RAG Top-3 (RRF):\n";
    for (const auto& [doc_id, sc] : fused_res) {
        std::cout << "  doc=" << doc_id << " rrf=" << std::fixed << std::setprecision(5)
                  << sc << " | " << corpus[doc_id] << "\n";
    }

    // 2. Stress-Test Recall@10 của HNSW so với Vét cạn Chính xác trên 600 vector 16-D ngẫu nhiên.
    constexpr int N = 600, D = 16, K = 10, Q = 30;
    std::mt19937 rng(12345);
    std::normal_distribution<float> gauss(0.0f, 1.0f);

    mini_rag::MiniHNSW stress_hnsw(D, 16, 64, 99);
    std::vector<float> buf(D);
    for (int i = 0; i < N; ++i) {
        for (int j = 0; j < D; ++j) buf[j] = gauss(rng);
        stress_hnsw.add_vector(i, buf);
    }

    int hits = 0;
    for (int t = 0; t < Q; ++t) {
        for (int j = 0; j < D; ++j) buf[j] = gauss(rng);
        auto exact = stress_hnsw.brute_force_search(buf, K);
        auto approx = stress_hnsw.search(buf, K, 64);
        for (const auto& [id, _] : approx) {
            for (const auto& [eid, __] : exact) {
                if (id == eid) {
                    ++hits;
                    break;
                }
            }
        }
    }
    const double recall = static_cast<double>(hits) / (Q * K);
    std::cout << "HNSW Stress-Test Recall@10 over " << N << " vectors (D=" << D << "): "
              << std::fixed << std::setprecision(3) << recall << "\n";
    assert(recall >= 0.90);
    return 0;
}
```

### Hàng rào Phòng tránh Lỗi (Cá nhân hóa theo Lịch sử Kết quả Nộp bài của `Raiden_Shougun`)

| Mẫu Kết quả (`data/cf_profile.md`) | Lỗi Cài đặt RAG / CP Phổ biến | Hàng rào Phòng tránh Cụ thể |
| --- | --- | --- |
| `WRONG_ANSWER` (52) | Dùng thứ hạng đánh chỉ số từ 0 (`i`) thay vì từ 1 (`i + 1`) trong RRF, hoặc quên `+ 1` trong IDF của BM25 (sinh IDF âm khi $`n(q_i) > N / 2`$). | Luôn kiểm tra `1.0 / (60.0 + (i + 1))` và công thức IDF không âm kiểu Lucene `log((N - df + 0.5) / (df + 0.5) + 1.0)`. |
| `WRONG_ANSWER` (52) | Đặt `efSearch < k` trong HNSW, làm cắt cụt ngầm danh sách top-$k$ trả về hoặc sụt giảm Recall@k. | Ép ngưỡng `ef_search = std::max(ef_search, k)` và chạy stress-test Recall@k đối chiếu với vét cạn trên các vector ngẫu nhiên (như trong `main()` ở trên). |
| `WRONG_ANSWER` (52) | Phá hòa số thực không tất định gây dao động thứ tự giữa các lần chạy. | Luôn bổ sung bộ so sánh phụ tất định (`doc_id` tăng dần) trong đống và `std::sort`. |
| `RUNTIME_ERROR` (4) | Chia cho 0 khi chuẩn hóa vector nhúng chuẩn bằng 0 (`NaN` làm hỏng mọi phép so sánh đống phía sau) hoặc khi `num_docs == 0` (`avgdl == 0`). | Kiểm tra `norm_sq > 1e-12` trước khi chia và trả về sớm khi chỉ mục rỗng hoặc truy vấn rỗng. |
| `RUNTIME_ERROR` (4) | Truy cập `entry_point_ == -1` ở lần chèn HNSW đầu tiên hoặc tràn ngăn xếp khi dựng Trie/Cây k-D đệ quy quá sâu. | Xử lý tường minh trường hợp cơ sở nút đầu tiên; giữ vòng tìm kiếm HNSW ở dạng lặp. |
| `TIME_LIMIT_EXCEEDED` (4) | Dùng `std::unordered_set<int>` hoặc `memset`/`std::fill` trên toàn bộ $N$ nút ở mỗi truy vấn HNSW, hoặc `std::sort` toàn bộ ứng viên. | Dùng mảng nguyên `vis_stamp` với `++cur_stamp_` (reset $`O(1)`$), lưu trữ phẳng liên tiếp `std::vector<float>` và min-heap kích thước $k$ ($`O(C \log k)`$). |

---

## 6. Bộ Bài tập Chọn lọc theo Chủ đề (Lộ trình Luyện tập Cá nhân hóa)

Mọi bài Codeforces dưới đây đều đã được xác minh có **độ giao bằng 0** với `solved_problem_ids` trong `data/cf_profile.json`. Hoàn thành lộ trình này giúp làm chủ mọi nguyên lý thuật toán đứng sau một bộ máy RAG thực tế đồng thời đánh trúng các thẻ yếu của `Raiden_Shougun` (`strings`, `shortest paths`, `graphs`, `divide and conquer`, `bitmasks`, `implementation`).

### Cấp độ 1: Nền tảng / Khởi động (Dưới Vùng Mục tiêu)

| Nền tảng & Mã bài | Rating / Độ khó | Biến thể / Kỹ thuật con Cụ thể Được Kiểm tra | Gợi ý Khởi đầu 1 Dòng (Không tiết lộ Lời giải) |
| --- | --- | --- | --- |
| [Codeforces 4C — Registration System](https://codeforces.com/problemset/problem/4/C) | `1300` | Từ điển thuật ngữ đảo bằng bảng băm & xử lý trùng lặp tài liệu/khóa | Duy trì một ánh xạ tần suất từ khóa chuỗi sang số lần đã xuất hiện và chỉ nối thêm số đếm khi nó khác 0. |
| [Luogu P1429 — 平面最近点对（加强版）](https://www.luogu.com.cn/problem/P1429) | 提高+ / 省选− (~1600–1800) | Tìm kiếm Láng giềng Gần nhất Euclid 2D Chính xác (Chia để trị / Cây k-D) | Sắp xếp các điểm theo hoành độ $x$, giải đệ quy hai nửa và chỉ kiểm tra các cặp trong dải có chênh lệch tung độ $y$ nhỏ hơn khoảng cách tốt nhất $d$ hiện tại. |

### Cấp độ 2: Vùng Mục tiêu Cốt lõi (`1800–2000`)

| Nền tảng & Mã bài | Rating / Độ khó | Biến thể / Kỹ thuật con Cụ thể Được Kiểm tra | Gợi ý Khởi đầu 1 Dòng (Không tiết lộ Lời giải) |
| --- | --- | --- | --- |
| [Codeforces 706D — Vasiliy's Multiset](https://codeforces.com/problemset/problem/706/D) | `1800` | Tìm kiếm láng giềng gần nhất/xa nhất trên vector nhị phân bằng 0-1 Trie động (lượng tử hóa Hamming/XOR) | Chèn/xóa các số nguyên 30-bit kèm số đếm cây con trong 0-1 Trie và chọn tham lam bit đối nghịch từ MSB xuống LSB. |
| [Codeforces 514C — Watto and Mechanism](https://codeforces.com/problemset/problem/514/C) | `1900` | Truy xuất từ vựng mờ (truy vấn sai khác đúng 1 ký tự qua Trie / Băm chuỗi kép) | Tính trước băm đa thức kép của tất cả chuỗi trong từ điển (hoặc DFS trên Trie kèm cờ `used_mismatch`) và kiểm thử $`2 \lvert s \rvert`$ phép sửa đơn ký tự. |
| [Codeforces 1902E — Collapsing Strings](https://codeforces.com/problemset/problem/1902/E) | `1900` | Tổng hợp Trie tiền tố đảo trên toàn kho giữa mọi cặp tài liệu | Nhận xét rằng tổng độ dài sau rút gọn bằng $`2n \sum \lvert s_i \rvert`$ trừ hai lần tổng độ dài LCP giữa mọi $`s_i`$ và $`s_j`$ đảo ngược, có thể tổng hợp tuyến tính trên một cây Trie duy nhất. |
| [Codeforces 1200E — Compress Words](https://codeforces.com/problemset/problem/1200/E) | `2000` | Khử trùng lặp phần chồng lấp phân đoạn dạng luồng (hàm tiền tố KMP / Băm trượt) | Với mỗi từ mới $`w`$ đi vào, bạn chỉ cần khớp tiền tố của nó với đúng $`\min(\lvert \text{ans} \rvert, \lvert w \rvert)`$ ký tự cuối cùng của văn bản đã ghép hiện tại. |

### Cấp độ 3: Thử thách / Cấp độ Olympiad (`2200+` / 省选 / NOI / IOI China)

| Nền tảng & Mã bài | Rating / Độ khó | Biến thể / Kỹ thuật con Cụ thể Được Kiểm tra | Gợi ý Khởi đầu 1 Dòng (Không tiết lộ Lời giải) |
| --- | --- | --- | --- |
| [Codeforces 429D — Tricky Function](https://codeforces.com/problemset/problem/429/D) | `2200` | Nhúng tổng tiền tố vào không gian Euclid 2D + NNS Cặp điểm gần nhất | Viết lại $`f(i, j)`$ thành bình phương khoảng cách Euclid giữa hai điểm 2D $`(i, \text{pref}[i])`$ và $`(j, \text{pref}[j])`$. |
| [Codeforces 1196F — K-th Path](https://codeforces.com/problemset/problem/1196/F) | `2200` | Truy xuất đường đi ngắn nhất đa nguồn top-$k$ & cắt tỉa cạnh ứng viên | Quan sát rằng đường đi ngắn nhất thứ $k$ trên toàn đồ thị chỉ có thể sử dụng $k$ cạnh có trọng số nhỏ nhất, thu gọn tập đỉnh hoạt động xuống tối đa $`2k`$. |
| [Luogu P2093 — [国家集训队] JZPFAR](https://www.luogu.com.cn/problem/P2093) | 省选 / NOI− (~2200–2400) | Cây k-D + min-heap kích thước $k$ cắt tỉa hộp bao hợp lệ cho $k$-NN / $k$ điểm xa nhất | Xây dựng Cây k-D 2D lưu hộp bao cây con, theo dõi top-$k$ khoảng cách trong một min-heap và duyệt nhánh con triển vọng hơn trước. |
| [Luogu P4148 — 简单题](https://www.luogu.com.cn/problem/P4148) | 省选 / NOI− (~2300–2500) | Cây k-D động trực tuyến với tái xây dựng kiểu cây Scapegoat (cập nhật chỉ mục vector trực tuyến) | Chèn điểm trực tuyến vào Cây k-D và trải phẳng rồi xây lại bất kỳ cây con nào có kích thước nhánh con vượt quá $`\alpha \cdot \text{sz}[u]`$ ($`\alpha \approx 0.72`$). |
| [Luogu P4357 — [CQOI2016] K 远点对](https://www.luogu.com.cn/problem/P4357) | 省选 / NOI− (~2300) | Tìm kiếm độ tương đồng từng cặp top-$k$ toàn cục qua Cây k-D + heuristic hộp bao | Duy trì một min-heap toàn cục kích thước $`2k`$ trên các cặp có thứ tự và truy vấn từng điểm trên Cây k-D, cắt tỉa khi khoảng cách góc cực đại không vượt quá đỉnh đống. |
| [Luogu P2483 — 【模板】k 短路 / [SDOI2010] 魔法猪学院](https://www.luogu.com.cn/problem/P2483) | 省选 / NOI− (~2400) | Tìm kiếm đồ thị heuristic $`A^*`$ / $k$ đường đi ngắn nhất Eppstein (định tuyến bằng chứng GraphRAG) | Chạy Dijkstra trên đồ thị đảo ngược từ đích $t$ để thu được hàm heuristic chính xác $`h(u) = \text{dist}(u, t)`$, sau đó mở rộng trạng thái theo thứ tự tăng dần của $`g(u) + h(u)`$. |
| [QOJ #7769 — Axium Crisis (2023–2024 国家集训队互测 R6)](https://qoj.ac/problem/7769) | IOI China Selection (~2700+) | Dung lượng cấu trúc 0-1 Trie nâng cao & phân rã đường đi trên cây | Mô hình hóa trực tiếp các ràng buộc mức bit trên 0-1 Trie và phân tích cách các cây con phân hoạch dung lượng dọc theo đường đi từ gốc đến lá. |

---

## 7. Trích dẫn Nguồn gốc

### 7.1 OI Wiki (Cấu trúc Dữ liệu & Thuật toán Chuẩn)
- [OI Wiki — k-D Tree](https://oi-wiki.org/ds/kdt/)
- [OI Wiki — Skip List (跳表)](https://oi-wiki.org/ds/skiplist/)
- [OI Wiki — Trie (字典树)](https://oi-wiki.org/string/trie/)
- [OI Wiki — AC Automaton (AC 自动机)](https://oi-wiki.org/string/ac-automaton/)
- [OI Wiki — String Hash (字符串哈希)](https://oi-wiki.org/string/hash/)
- [OI Wiki — Binary Heap (二叉堆)](https://oi-wiki.org/ds/binary-heap/)
- [OI Wiki — Hash Table (哈希表)](https://oi-wiki.org/ds/hash/)
- [OI Wiki — Shortest Path (最短路)](https://oi-wiki.org/graph/shortest-path/)
- [OI Wiki — A* Search](https://oi-wiki.org/search/astar/)

### 7.2 Tuyển tập Luận văn Đội tuyển Quốc gia Trung Quốc (国家集训队论文)
- **魏冉 (Wei Ran, 2005).** *《让算法的效率“跳起来”！——浅谈“跳跃表”的相关操作及其应用》* (2005年国家集训队论文).
- **齐鑫 (Qi Xin, 2005).** *《搜索方法中的剪枝优化》* (国家集训队论文).
- **王赟 (Wang Yun, 2006).** *《Trie图的构建、活用与改进》* (2006年国家集训队论文).
- **董华星 (Dong Huaxing, 2009).** *《浅析字母树在信息学竞赛中的应用》* (2009年国家集训队论文).
- **李骥扬 (Li Jiyang, 2009).** *《线段跳表——跳表的一个拓展》* (2009年国家集训队论文).
- **林立 (Lin Li, 2021).** *《浅析一些维护二维点的算法》* (IOI 2021 中国国家集训队论文).

### 7.3 Tài liệu Gốc về RAG & Truy xuất Thông tin
- **Lewis, P., Perez, E., Piktus, A., et al. (2020).** *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*. NeurIPS 2020. [https://arxiv.org/abs/2005.11401](https://arxiv.org/abs/2005.11401)
- **Robertson, S., & Zaragoza, H. (2009).** *The Probabilistic Relevance Framework: BM25 and Beyond*. Foundations and Trends in Information Retrieval, 3(4), 333–389. [https://doi.org/10.1561/1500000019](https://doi.org/10.1561/1500000019)
- **Karpukhin, V., Oğuz, B., Min, S., et al. (2020).** *Dense Passage Retrieval for Open-Domain Question Answering*. EMNLP 2020. [https://arxiv.org/abs/2004.04906](https://arxiv.org/abs/2004.04906)
- **Malkov, Y. A., & Yashunin, D. A. (2018/2020).** *Efficient and Robust Approximate Nearest Neighbor Search Using Hierarchical Navigable Small World Graphs*. IEEE TPAMI, 42(4), 824–836. [https://arxiv.org/abs/1603.09320](https://arxiv.org/abs/1603.09320)
- **Jégou, H., Douze, M., & Schmid, C. (2011).** *Product Quantization for Nearest Neighbor Search*. IEEE TPAMI, 33(1), 117–128.
- **Johnson, J., Douze, M., & Jégou, H. (2019).** *Billion-scale similarity search with GPUs*. IEEE Transactions on Big Data. [https://arxiv.org/abs/1702.08734](https://arxiv.org/abs/1702.08734)
- **Cormack, G. V., Clarke, C. L. A., & Buettcher, S. (2009).** *Reciprocal Rank Fusion outperforms Condorcet and individual Rank Learning Methods*. SIGIR 2009, pp. 758–759. [https://doi.org/10.1145/1571941.1572114](https://doi.org/10.1145/1571941.1572114)
- **Gao, Y., Xiong, Y., Gao, X., et al. (2023/2024).** *Retrieval-Augmented Generation for Large Language Models: A Survey*. [https://arxiv.org/abs/2312.10997](https://arxiv.org/abs/2312.10997)
- **Es, S., James, J., Espinosa-Anke, L., & Schockaert, S. (2023).** *RAGAS: Automated Evaluation of Retrieval Augmented Generation*. [https://arxiv.org/abs/2309.15217](https://arxiv.org/abs/2309.15217)

### 7.4 Nguồn Bài tập Lập trình Thi đấu & Đối chiếu Chéo
- **Codeforces:** [4C](https://codeforces.com/problemset/problem/4/C), [706D](https://codeforces.com/problemset/problem/706/D), [514C](https://codeforces.com/problemset/problem/514/C), [1902E](https://codeforces.com/problemset/problem/1902/E), [1200E](https://codeforces.com/problemset/problem/1200/E), [429D](https://codeforces.com/problemset/problem/429/D), [1196F](https://codeforces.com/problemset/problem/1196/F) ([Codeforces API](https://codeforces.com/apiHelp))
- **Luogu:** [P1429](https://www.luogu.com.cn/problem/P1429), [P2093](https://www.luogu.com.cn/problem/P2093), [P4148](https://www.luogu.com.cn/problem/P4148), [P4357](https://www.luogu.com.cn/problem/P4357), [P2483](https://www.luogu.com.cn/problem/P2483)
- **QOJ:** [#7769](https://qoj.ac/problem/7769)
- **Lưu trữ Nghiên cứu Nội bộ:** [docs/research/rag-for-the-beginner-from-zero-to-hero.md](../research/rag-for-the-beginner-from-zero-to-hero.md)
