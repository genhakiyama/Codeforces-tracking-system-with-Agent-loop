# Ghi chú Nghiên cứu Nguồn gốc: RAG cho Người mới Bắt đầu (Từ Con số 0 đến Thành thạo)

> **Chủ đề:** Tạo sinh Tăng cường Truy xuất (Retrieval-Augmented Generation — RAG) từ con số 0 đến thành thạo — kết nối tài liệu gốc về AI/Truy xuất thông tin (IR) với các cấu trúc dữ liệu và thuật toán lập trình thi đấu kinh điển đứng sau các hệ thống truy xuất, đánh chỉ mục và xếp hạng.
> **Ngữ cảnh Hồ sơ Mục tiêu:** `Raiden_Shougun` (Codeforces Expert, Rating `1764`, Vùng luyện tập khuyến nghị `1800–2000`, Ngôn ngữ ưu tiên `C++23`, Các thẻ cốt lõi còn yếu: `segment trees`, `shortest paths`, `strings`, `graphs`, `implementation`).

---

## 1. Cầu nối Khái niệm: Tại sao RAG là một Quy trình Cấu trúc Dữ liệu & Thuật toán

**Tạo sinh Tăng cường Truy xuất (Retrieval-Augmented Generation — RAG)** kết hợp một mô hình ngôn ngữ tham số tiền huấn luyện (LLM) với một **bộ nhớ ngoài phi tham số** (kho tài liệu có thể tìm kiếm) sao cho câu trả lời luôn có căn cứ từ bằng chứng được truy xuất thay vì chỉ dựa vào trọng số đã bị đóng băng tại thời điểm huấn luyện (Lewis et al., 2020).

Đối với người mới bắt đầu đi từ **con số 0 đến thành thạo**, mô hình tư duy rõ ràng nhất là phân rã RAG thành hai pha và năm giai đoạn thuật toán:

1. **Quy trình Đánh chỉ mục Ngoại tuyến (Offline Indexing Pipeline):** Nạp tài liệu → Phân đoạn (Chunking) → Biểu diễn (Token thưa + Vector dày đặc) → Xây dựng chỉ mục (Chỉ mục đảo + Chỉ mục Vector ANN).
2. **Quy trình Truy vấn Trực tuyến (Online Query Pipeline):** Biến đổi truy vấn → Truy xuất kết hợp (BM25 + Dense ANN) → Hợp nhất xếp hạng (RRF) & Xếp hạng lại bằng Cross-Encoder → Tăng cường lời nhắc (Prompt Augmentation) & Tạo sinh có căn cứ → Đánh giá (chỉ số IR + RAGAS).

Mọi giai đoạn trọng yếu về mặt tính toán của RAG đều xây dựng trực tiếp trên các cấu trúc dữ liệu và thuật toán kinh điển được ghi chép trên **OI Wiki** và phân tích sâu trong **Tuyển tập luận văn Đội tuyển Quốc gia Trung Quốc (国家集训队论文)**:

| Giai đoạn Quy trình RAG | Thành phần Hệ thống Thực tế | Nguyên lý Thuật toán Cốt lõi | Tham chiếu OI Wiki / CP Chính |
| --- | --- | --- | --- |
| Tra cứu Từ vựng & Token | Chỉ mục đảo (Inverted Index), BPE / WordPiece Trie | Trie, Otomat AC (AC Automaton), Bảng băm (Hash Table) | [OI Wiki — Trie](https://oi-wiki.org/string/trie/), [OI Wiki — Hash Table](https://oi-wiki.org/ds/hash/) |
| Láng giềng Gần nhất Không gian Chính xác | Tìm kiếm Vector số chiều thấp, Cắt tỉa hộp bao | Cây k-D (k-D Tree), Cặp điểm gần nhất Chia để trị | [OI Wiki — k-D Tree](https://oi-wiki.org/ds/kdt/) |
| Đánh chỉ mục Vector ANN Số chiều cao | Đồ thị Lân cận Đa tầng HNSW | Cấu trúc phân tầng Danh sách nhảy (Skip List) + Tìm kiếm Đồ thị Tham lam | [OI Wiki — Skip List](https://oi-wiki.org/ds/skiplist/) |
| Chọn lọc Ứng viên Top-$k$ | Chấm điểm BM25, Tìm kiếm chùm HNSW (Beam Search), RRF | Đống nhị phân (Binary Heap) / Hàng đợi ưu tiên (`efSearch`) | [OI Wiki — Binary Heap](https://oi-wiki.org/ds/binary-heap/) |
| Truy xuất Đa bước / Đồ thị | GraphRAG, $k$ Đường đi Bằng chứng Ngắn nhất | Dijkstra, Tìm kiếm Heuristic $`A^*`$ | [OI Wiki — A* Search](https://oi-wiki.org/search/astar/), [OI Wiki — Shortest Path](https://oi-wiki.org/graph/shortest-path/) |

---

## 2. Nguồn Ưu tiên #1: Định nghĩa Chuẩn & Độ phức tạp từ OI Wiki

Tất cả các URL dưới đây là các trang chuẩn đã xác minh trên `https://oi-wiki.org/`, định nghĩa chính xác các cấu trúc dữ liệu làm nền tảng cho các bộ máy truy xuất RAG.

### 2.1 Cây k-D (k-D Tree — Tìm kiếm Láng giềng Gần nhất $k$ chiều Chính xác & Có cắt tỉa)

- **Nguồn:** [OI Wiki — k-D Tree](https://oi-wiki.org/ds/kdt/)
- **Định nghĩa:** Một cây phân hoạch không gian nhị phân tổ chức các điểm trong $`\mathbb{R}^d`$. Mỗi nút trong chia tập điểm hiện tại theo một trục tọa độ (luân phiên các chiều $`0, 1, \dots, d-1`$ hoặc chọn chiều có phương sai lớn nhất) tại trung vị tìm được trong thời gian tuyến tính bằng `std::nth_element`.
- **Hộp bao & Bất biến Cắt tỉa:** Mỗi cây con lưu trữ siêu hình chữ nhật song song trục (axis-aligned hyperrectangle) $`[L_j, R_j]`$ cho từng chiều $`j \in [0, d)`$. Với một vector truy vấn $`q`$, bình phương khoảng cách Euclid nhỏ nhất có thể từ $`q`$ tới bất kỳ điểm nào nằm trong cây con $`u`$ là:

```math
\operatorname{dist}_{\min}^2(q, u) = \sum_{j=0}^{d-1} \max\!\left(0,\; L_{u,j} - q_j,\; q_j - R_{u,j}\right)^2
```

- **Tìm kiếm & Độ phức tạp:**
  - Xây dựng: $`O(n \log n)`$ khi dùng `nth_element` ở mỗi tầng (hoặc $`O(d \cdot n \log n)`$ nếu tính phương sai trên cả $`d`$ chiều).
  - Truy vấn miền trực giao trong $`d`$ chiều: $`O(n^{1 - 1/d})`$.
  - Chèn động: duy trì cân bằng thông qua **tái xây dựng kiểu cây Scapegoat (Scapegoat-tree rebuilding)** (xây dựng lại cây con khi $`\max(\text{sz}[lc], \text{sz}[rc]) > \alpha \cdot \text{sz}[u]`$, thường chọn $`\alpha \in [0.7, 0.75]`$).
  - **Tại sao RAG vượt ra ngoài Cây k-D (Lời nguyền số chiều — Curse of Dimensionality):** Với $`d = 2`$ hoặc $`d = 3`$, cắt tỉa hộp bao rất nhanh; tuy nhiên, đối với vector nhúng dày đặc của LLM ($`d \in \{384, 768, 1536, 3072\}`$), $`n^{1 - 1/d} \to n`$ và hầu như mọi siêu hình chữ nhật đều giao với siêu cầu truy vấn. Do đó, các hệ thống RAG thực tế chuyển từ Cây k-D chính xác sang **Tìm kiếm Láng giềng Gần nhất Xấp xỉ (ANNS)** như HNSW và IVF-PQ.

### 2.2 Danh sách nhảy (Skip List — Phân tầng Xác suất Đa tầng, Tiền thân của HNSW)

- **Nguồn:** [OI Wiki — Skip List (跳表)](https://oi-wiki.org/ds/skiplist/)
- **Định nghĩa:** Một danh sách liên kết đa tầng ngẫu nhiên hóa, trong đó tầng $`0`$ chứa toàn bộ $`n`$ phần tử đã sắp xếp, và mỗi phần tử ở tầng $`l`$ được nâng lên tầng $`l+1`$ một cách độc lập với xác suất $`p`$ (thường là $`p = 1/2`$ hoặc $`p = 1/4`$).
- **Độ phức tạp Kỳ vọng:**
  - Chiều cao cực đại kỳ vọng: $`O(\log_{1/p} n)`$.
  - Thời gian tìm kiếm, chèn và xóa kỳ vọng: $`O(\log n)`$.
  - Bộ nhớ kỳ vọng: $`O(n)`$ vì $`\sum_{l=0}^{\infty} n p^l = \frac{n}{1-p}`$.
- **Liên kết Trực tiếp tới RAG (HNSW):** Malkov & Yashunin (2018) đã mô hình hóa trực tiếp đồ thị **Hierarchical Navigable Small World (HNSW)** dựa trên nguyên lý Danh sách nhảy: các tầng trên chứa số lượng nút giảm theo cấp số nhân với các cạnh tầm xa để điều hướng thô trong $`O(\log n)`$, trong khi tầng $`0`$ chứa toàn bộ các vector nhúng với các liên kết lân cận tầm ngắn để tinh chỉnh cục bộ đạt độ phủ (recall) cao.

### 2.3 Cây Trie, Otomat AC và Băm Chuỗi (Đánh chỉ mục Từ vựng & Tách Token)

- **Nguồn:**
  - [OI Wiki — Trie (字典树)](https://oi-wiki.org/string/trie/)
  - [OI Wiki — AC Automaton (AC 自动机)](https://oi-wiki.org/string/ac-automaton/)
  - [OI Wiki — String Hash (字符串哈希)](https://oi-wiki.org/string/hash/)
- **Cơ chế & Độ phức tạp:**
  - **Trie:** Lưu trữ từ điển gồm $`M`$ token/thuật ngữ với tổng độ dài $`L`$, hỗ trợ tra cứu/chèn trong $`O(\lvert s \rvert)`$ cho mỗi token truy vấn $`s`$. Dùng trong tách token tiền tố dài nhất của BPE/WordPiece và từ điển thuật ngữ của chỉ mục đảo.
  - **Otomat AC (AC Automaton):** Mở rộng Trie với các liên kết thất bại kiểu KMP (con trỏ `fail`) để khớp đồng thời toàn bộ từ khóa trong từ điển trên luồng tài liệu độ dài $`T`$ trong thời gian $`O(T + \text{matches})`$ — lý tưởng cho lọc siêu dữ liệu (metadata filtering) trong RAG, che giấu thông tin nhạy cảm (PII redaction) và các lớp kiểm soát an toàn (guardrails).
  - **Băm Trượt Đa thức (Polynomial Rolling Hash):** Ánh xạ chuỗi con $`s[l \dots r]`$ sang $`H(s) = \sum_{i=0}^{\lvert s \rvert - 1} s_i B^{\lvert s \rvert - 1 - i} \bmod P`$, cho phép kiểm tra đẳng thức chuỗi con trong $`O(1)`$, tạo dấu vân tay phân đoạn Rabin-Karp và phát hiện tài liệu gần trùng lặp (shingling).

### 2.4 Đống nhị phân & Hàng đợi Ưu tiên (Truy xuất Top-$k$ & Tìm kiếm Chùm)

- **Nguồn:** [OI Wiki — Binary Heap (二叉堆)](https://oi-wiki.org/ds/binary-heap/)
- **Cơ chế & Độ phức tạp:** Một cây nhị phân đầy đủ duy trì bất biến min-heap hoặc max-heap với thao tác `push`/`pop` trong $`O(\log k)`$ và `top` trong $`O(1)`$.
- **Vai trò trong RAG:**
  - Chọn lọc Top-$k$ dạng luồng trên $`N`$ điểm ứng viên BM25 hoặc RRF bằng một min-heap kích thước $`k`$ trong thời gian $`O(N \log k)`$ và bộ nhớ phụ $`O(k)`$ (tốt hơn hẳn so với sắp xếp toàn bộ $`O(N \log N)`$ khi $`k \ll N`$).
  - Tìm kiếm chùm hai đống (dual-heap beam search) trong HNSW (min-heap `C` lưu các ứng viên chưa mở rộng + max-heap `W` lưu top-`ef` láng giềng gần nhất động).

### 2.5 Bảng băm (Danh sách Xuất hiện Chỉ mục đảo & LSH)

- **Nguồn:** [OI Wiki — Hash Table (哈希表)](https://oi-wiki.org/ds/hash/)
- **Cơ chế & Độ phức tạp:** Ánh xạ khóa thuật ngữ sang danh sách xuất hiện `(doc_id, term_freq)` trong thời gian kỳ vọng $`O(1)`$ thông qua nối kết (chaining) hoặc định địa chỉ mở (open addressing). Trong Băm Nhạy Cục bộ (Locality-Sensitive Hashing — LSH) và khử trùng lặp MinHash, các thùng băm gom nhóm các đoạn tài liệu gần giống hệt nhau với thời gian truy vấn kỳ vọng dưới tuyến tính.

### 2.6 Đường đi Ngắn nhất & Tìm kiếm Heuristic $`A^*`$ (GraphRAG & Định tuyến Bằng chứng)

- **Nguồn:**
  - [OI Wiki — Shortest Path (最短路)](https://oi-wiki.org/graph/shortest-path/)
  - [OI Wiki — A* Search](https://oi-wiki.org/search/astar/)
- **Cơ chế & Bất biến:** $`A^*`$ mở rộng các trạng thái theo thứ tự tăng dần của $`f(v) = g(v) + h(v)`$, trong đó $`g(v)`$ là chi phí đường đi chính xác từ điểm bắt đầu và $`h(v)`$ là hàm heuristic hợp lệ ($`h(v) \le h^*(v)`$). Khi $`h`$ nhất quán ($`h(u) \le w(u, v) + h(v)`$), mỗi nút chỉ được lấy ra tối ưu tối đa một lần. Trong RAG, nguyên lý này trực tiếp nâng đỡ **duyệt đồ thị tri thức đa bước trong GraphRAG** và truy xuất $k$ đường đi bằng chứng ngắn nhất.

---

## 3. Nguồn Ưu tiên #2: Tuyển tập Luận văn Đội tuyển Quốc gia Trung Quốc (国家集训队论文)

Các luận văn Đội tuyển Quốc gia Trung Quốc đã xác minh dưới đây cung cấp phân tích lý thuyết sâu sắc, các chứng minh khấu hao/xác suất và kỹ thuật tối ưu cài đặt cho đúng các trụ cột thuật toán của RAG:

| Tác giả | Năm | Tên Luận văn (Đội tuyển Quốc gia Trung Quốc / NOI-IOI China) | Đóng góp Lý thuyết Cốt lõi & Ánh xạ sang RAG |
| --- | --- | --- | --- |
| 魏冉 (Wei Ran) | 2005 | *《让算法的效率“跳起来”！——浅谈“跳跃表”的相关操作及其应用》* (2005年国家集训队论文) | Chứng minh chặt chẽ về chiều cao xác suất và độ dài tìm kiếm kỳ vọng $`O(\log n)`$ cho Danh sách nhảy (Skip List); giải thích trực tiếp phân tích hạ tầng logarit sau này được Malkov & Yashunin (2018) điều chỉnh cho HNSW. |
| 李骥扬 (Li Jiyang) | 2009 | *《线段跳表——跳表的一个拓展》* (2009年国家集训队论文) | Mở rộng cấu trúc nhảy xác suất đa tầng cho truy vấn đoạn/hình học, minh họa cách các lối tắt phân tầng tăng tốc truy xuất không gian và miền. |
| 王赟 (Wang Yun) | 2006 | *《Trie图的构建、活用与改进》* (2006年国家集训队论文) | Xây dựng chặt chẽ và tối ưu bố cục bộ nhớ cho Đồ thị Trie (Otomat AC với bảng chuyển trạng thái hoàn chỉnh), cho phép chuyển trạng thái $`O(1)`$ mỗi ký tự phục vụ đánh chỉ mục từ vựng thông lượng cao và lớp kiểm soát đa từ khóa. |
| 董华星 (Dong Huaxing) | 2009 | *《浅析字母树在信息学竞赛中的应用》* (2009年国家集训队论文) | Mô hình hóa có hệ thống cây tiền tố (Trie và 0-1 Trie) cho nén từ điển, khớp tiền tố và truy xuất láng giềng gần nhất/xa nhất mức bit (XOR cực đại/cực tiểu) — phiên bản nhị phân rời rạc tương đương với tìm kiếm láng giềng gần nhất trên vector dày đặc. |
| 林立 (Lin Li) | 2021 | *《浅析一些维护二维点的算法》* (IOI 2021 中国国家集训队论文) | Phân tích phân hoạch không gian (Cây k-D, băm lưới, cấu trúc cặp điểm gần nhất gia tăng ngẫu nhiên) cùng đánh đổi hằng số/cắt tỉa cho truy vấn láng giềng gần nhất động và truy vấn miền trực giao. |
| 齐鑫 (Qi Xin) | 2005 | *《搜索方法中的剪枝优化》* (国家集训队论文) | Hình thức hóa cắt tỉa cận dưới hợp lệ và các bất biến của tìm kiếm heuristic ($`A^*`$), áp dụng trực tiếp cho cắt tỉa hộp bao trong Cây k-D và mở rộng ứng viên ưu tiên tốt nhất (best-first) trong ANN dựa trên đồ thị / GraphRAG. |

---

## 4. Tài liệu Gốc về RAG & Truy xuất Thông tin (Lý thuyết Từ Con số 0 đến Thành thạo)

### 4.1 Kiến trúc RAG Nền tảng: RAG-Sequence và RAG-Token

- **Nguồn gốc:** Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir Karpukhin, Naman Goyal, Heinrich Küttler, Mike Lewis, Wen-tau Yih, Tim Rocktäschel, Sebastian Riedel, and Douwe Kiela (2020). *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*. NeurIPS 2020. URL: `https://arxiv.org/abs/2005.11401`
- **Hai Thành phần:**
  1. **Bộ truy xuất (Retriever)** $`p_\eta(z \mid x)`$: trả về phân phối trên top-$`k`$ đoạn văn $`z`$ với truy vấn đầu vào $`x`$ (ban đầu là DPR trên chỉ mục MIPS/FAISS).
  2. **Bộ tạo sinh (Generator)** $`p_\theta(y_i \mid x, z, y_{1:i-1})`$: một LLM chuỗi-sang-chuỗi (ban đầu là BART-large) có điều kiện theo truy vấn $`x`$, đoạn văn truy xuất $`z`$ và các token đã sinh trước đó $`y_{1:i-1}`$.
- **Mô hình RAG-Sequence:** Sử dụng *cùng một* tài liệu truy xuất $`z`$ để sinh toàn bộ chuỗi đích $`y`$, lấy biên (marginalize) trên top-$`k`$ tài liệu:

```math
p_{\text{RAG-Sequence}}(y \mid x) \approx \sum_{z \in \text{top-}k(p_\eta(\cdot \mid x))} p_\eta(z \mid x) \prod_{i=1}^{N} p_\theta(y_i \mid x, z, y_{1:i-1})
```

- **Mô hình RAG-Token:** Cho phép bộ tạo sinh chú ý tới một tài liệu truy xuất *khác nhau* tại mỗi token đầu ra $`y_i`$:

```math
p_{\text{RAG-Token}}(y \mid x) \approx \prod_{i=1}^{N} \sum_{z \in \text{top-}k(p_\eta(\cdot \mid x))} p_\eta(z \mid x)\, p_\theta(y_i \mid x, z, y_{1:i-1})
```

- **In-Context RAG Hiện đại (Tiêu chuẩn Thực hành Từ Con số 0 đến Thành thạo):** Các quy trình LLM hiện đại (ví dụ: GPT/Gemini/Llama/Claude với cửa sổ ngữ cảnh dài) xấp xỉ phép lấy biên bằng **nối ngữ cảnh trực tiếp (in-context concatenation)**: truy xuất top-$`k`$ đoạn $`z_1, \dots, z_k`$, tùy chọn xếp hạng lại, định dạng vào một lời nhắc duy nhất $`[z_1; \dots; z_k; x]`$, và lấy mẫu $`y \sim p_\theta(y \mid z_1, \dots, z_k, x)`$ trong một lượt lan truyền xuôi duy nhất.

### 4.2 Truy xuất Từ vựng Thưa: Okapi BM25

- **Nguồn gốc:** Stephen Robertson and Hugo Zaragoza (2009). *The Probabilistic Relevance Framework: BM25 and Beyond*. Foundations and Trends in Information Retrieval, 3(4), 333–389. URL: `https://doi.org/10.1561/1500000019`
- **Công thức Chấm điểm:** Với truy vấn $`Q = \{q_1, \dots, q_m\}`$ và tài liệu $`D`$ có độ dài $`\lvert D \rvert`$ trong kho gồm $`N`$ tài liệu với độ dài tài liệu trung bình $`\text{avgdl}`$:

```math
\operatorname{BM25}(D, Q) = \sum_{i=1}^{m} \operatorname{IDF}(q_i) \cdot \frac{f(q_i, D) \cdot (k_1 + 1)}{f(q_i, D) + k_1 \cdot \left(1 - b + b \cdot \frac{\lvert D \rvert}{\text{avgdl}}\right)}
```

trong đó tần suất nghịch đảo tài liệu (IDF) theo Robertson–Sparck Jones là:

```math
\operatorname{IDF}(q_i) = \ln\!\left(\frac{N - n(q_i) + 0.5}{n(q_i) + 0.5} + 1\right)
```

- **Tham số & Trực giác:**
  - $`f(q_i, D)`$: tần suất xuất hiện của thuật ngữ $`q_i`$ trong $`D`$; $`n(q_i)`$: số lượng tài liệu chứa $`q_i`$.
  - $`k_1 \in [1.2, 2.0]`$ (mặc định $`1.5`$): kiểm soát **bão hòa tần suất từ (term-frequency saturation)** (lợi ích biên giảm dần khi một từ lặp lại nhiều lần).
  - $`b \in [0, 1]`$ (mặc định $`0.75`$): kiểm soát **chuẩn hóa độ dài tài liệu (document length normalization)**.
- **Điểm mạnh & Chế độ Lỗi:** Xuất sắc với mã định danh chính xác, từ viết tắt hiếm, mã lỗi và danh từ riêng (nơi vector nhúng dày đặc thường làm mờ chi tiết). Thất bại khi gặp **lệch từ vựng (vocabulary mismatch)** (từ đồng nghĩa/diễn đạt lại như "car" so với "automobile").

### 4.3 Truy xuất Ngữ nghĩa Dày đặc: Bi-Encoder & DPR

- **Nguồn gốc:** Vladimir Karpukhin, Barlas Oğuz, Sewon Min, Patrick Lewis, Ledell Wu, Sergey Edunov, Danqi Chen, and Wen-tau Yih (2020). *Dense Passage Retrieval for Open-Domain Question Answering*. EMNLP 2020. URL: `https://arxiv.org/abs/2004.04906`
- **Kiến trúc Bi-Encoder:** Hai bộ mã hóa $`E_Q(\cdot)`$ và $`E_P(\cdot)`$ ánh xạ truy vấn và đoạn văn một cách độc lập vào $`\mathbb{R}^d`$, cho phép tính trước ngoại tuyến toàn bộ vector đoạn văn. Độ tương đồng được tính bằng tích vô hướng hoặc độ tương đồng cosine (tương đương tích vô hướng khi vector được chuẩn hóa $`L_2`$):

```math
\operatorname{sim}(q, p) = \frac{E_Q(q)^\top E_P(p)}{\lVert E_Q(q) \rVert_2 \, \lVert E_P(p) \rVert_2}
```

- **Hàm mất mát Huấn luyện Tương phản (InfoNCE / Negative Log-Likelihood với Mẫu âm Trong lô & Mẫu âm Khó):** Với truy vấn $`q_i`$, một đoạn văn dương tính $`p_i^+`$ và $`m`$ đoạn văn âm tính $`\{p_{i,j}^-\}_{j=1}^m`$:

```math
\mathcal{L}\!\left(q_i, p_i^+, \{p_{i,j}^-\}\right) = -\log \frac{\exp\!\left(\operatorname{sim}(q_i, p_i^+)/\tau\right)}{\exp\!\left(\operatorname{sim}(q_i, p_i^+)/\tau\right) + \sum_{j=1}^{m} \exp\!\left(\operatorname{sim}(q_i, p_{i,j}^-)/\tau\right)}
```

- **Điểm mạnh & Chế độ Lỗi:** Nắm bắt tốt sự tương đương ngữ nghĩa và cách diễn đạt lại bất chấp khác biệt từ vựng. Gặp khó khăn với các mã định danh chính xác ngoài từ vựng (OOV), mã SKU hoặc thuật ngữ chuyên ngành chưa từng xuất hiện khi huấn luyện mô hình nhúng.

### 4.4 Đánh chỉ mục Vector Khả mở rộng: HNSW & IVF-PQ

- **Nguồn gốc (HNSW):** Yu A. Malkov and D. A. Yashunin (2018/2020). *Efficient and Robust Approximate Nearest Neighbor Search Using Hierarchical Navigable Small World Graphs*. IEEE TPAMI, 42(4), 824–836. URL: `https://arxiv.org/abs/1603.09320`
- **Nguồn gốc (FAISS / PQ):** Hervé Jégou, Matthijs Douze, and Cordelia Schmid (2011), *Product Quantization for Nearest Neighbor Search* (IEEE TPAMI); Jeff Johnson, Matthijs Douze, and Hervé Jégou (2019), *Billion-scale similarity search with GPUs*, URL: `https://arxiv.org/abs/1702.08734`.
- **Cơ chế Thuật toán HNSW:**
  - **Lấy mẫu Tầng Hàm mũ (Tương tự Danh sách nhảy):** Khi chèn vector $`x`$, tầng cực đại $`l`$ của nó được lấy mẫu theo:

```math
l = \left\lfloor -\ln\!\left(\operatorname{uniform}(0, 1)\right) \cdot m_L \right\rfloor, \qquad m_L = \frac{1}{\ln M}
```

  - **Các Siêu tham số Chính:**
    - `M`: số cạnh ra tối đa của mỗi nút ở mỗi tầng (thường từ `16`–`64`; tầng 0 cho phép $`M_{\max 0} = 2M`$).
    - `efConstruction`: bề rộng chùm khi chèn vào chỉ mục (càng cao ⇒ chất lượng đồ thị càng tốt, tốc độ xây dựng chậm hơn).
    - `efSearch`: bề rộng chùm khi tìm kiếm truy vấn ở tầng 0 (càng cao ⇒ độ phủ recall càng cao, độ trễ cao hơn; bắt buộc thỏa $`\text{efSearch} \ge k`$).
  - **Độ phức tạp Truy vấn:** $`O(d \cdot \log N)`$ phép đánh giá khoảng cách thực nghiệm cho mỗi truy vấn (so với $`O(d \cdot N)`$ của quét phẳng vét cạn).
  - **Dấu chân Bộ nhớ & Lượng tử hóa:** Lưu trữ $`N = 10^6`$ vector float32 kích thước $`d = 1536`$ tiêu tốn xấp xỉ $`6.14\text{ GB}`$ RAM thô cộng thêm các cạnh đồ thị ($`O(N \cdot M)`$). **Lượng tử hóa Tích (Product Quantization — PQ)** tách mỗi vector $`d`$ chiều thành $`m`$ vector con được lượng tử hóa về $`2^8 = 256`$ tâm cụm mỗi phần, nén từ $`4d`$ byte xuống còn $`m`$ byte (ví dụ: nén $`64\times`$) kết hợp bảng tra khoảng cách bất đối xứng.

### 4.5 Truy xuất Kết hợp & Hợp nhất Hạng Nghịch đảo (RRF)

- **Nguồn gốc:** Gordon V. Cormack, Charles L. A. Clarke, and Stefan Buettcher (2009). *Reciprocal Rank Fusion outperforms Condorcet and individual Rank Learning Methods*. SIGIR 2009, pp. 758–759. URL: `https://doi.org/10.1145/1571941.1572114`
- **Tại sao RRF vượt trội hơn Cộng điểm Thô:** BM25 sinh ra điểm dương không bị chặn trên (ví dụ: $`[0, 45]`$) trong khi độ tương đồng cosine nằm trong $`[-1, 1]`$. Tổ hợp tuyến tính điểm thô rất dễ gãy giữa các truy vấn khác nhau. RRF chỉ phụ thuộc **vào vị trí xếp hạng**, nhờ đó bất biến theo thang đo và không cần tinh chỉnh siêu tham số:

```math
\operatorname{RRF}(d) = \sum_{r \in \mathcal{R}} \frac{1}{k_{\text{rrf}} + \operatorname{rank}_r(d)}
```

trong đó $`\mathcal{R}`$ là tập các bộ truy xuất (ví dụ: BM25 và Dense HNSW), $`\operatorname{rank}_r(d) \in \{1, 2, \dots\}`$ là thứ hạng đánh chỉ số từ 1 của tài liệu $`d`$ trong bộ truy xuất $`r`$, và Cormack et al. (2009) đã xác lập thực nghiệm $`k_{\text{rrf}} = 60`$ là hằng số làm mượt mặc định ổn định.

### 4.6 Từ Naive RAG đến Advanced & Modular RAG

- **Nguồn gốc:** Yunfan Gao, Yun Xiong, Xinyu Gao, Kangxiang Jia, Jinliu Pan, Yuxi Bi, Yi Dai, Jiawei Sun, Meng Wang, and Haofen Wang (2023/2024). *Retrieval-Augmented Generation for Large Language Models: A Survey*. URL: `https://arxiv.org/abs/2312.10997`
- **Thang Trưởng thành Ba Giai đoạn:**
  1. **Naive RAG (Mức 0):** Phân đoạn kích thước cố định → một chỉ mục vector nhúng dày đặc duy nhất → truy xuất cosine top-$`k`$ → nhồi trực tiếp vào lời nhắc. Các chế độ lỗi phổ biến: cắt đứt đoạn giữa câu, độ phủ thấp với từ khóa chính xác, loãng ngữ cảnh kiểu "thất lạc ở giữa" (lost in the middle) và ảo giác khi các đoạn truy xuất không liên quan.
  2. **Advanced RAG (Trung cấp):**
     - **Kỹ thuật Phân đoạn (Chunking Engineering):** Phân đoạn đệ quy theo ký tự/cấu trúc có phần chồng lấp (ví dụ: 256–512 token, chồng lấp 10%–20%), **Truy xuất Tài liệu Cha / Nhỏ-sang-Lớn (Parent-Document / Small-to-Big Retrieval)** (nhúng các đoạn con nhỏ để truy xuất sắc nét, nạp cửa sổ đoạn cha lớn hơn để LLM giữ mạch lạc) và làm giàu siêu dữ liệu.
     - **Tiền truy xuất (Pre-Retrieval):** Viết lại truy vấn (query rewriting), mở rộng đa truy vấn (multi-query expansion), HyDE (Hypothetical Document Embeddings) và lọc siêu dữ liệu.
     - **Truy xuất Kết hợp + Xếp hạng lại Hậu truy xuất:** BM25 + Dense + RRF lấy ra top-50/100 ứng viên ($`O(\log N)`$), sau đó một **Cross-Encoder Reranker** (chú ý đồng thời trên cặp `[query; doc]` qua toàn bộ cơ chế self-attention) chấm lại từ top-50 xuống top-5 với độ chính xác cao hơn nhiều, kết hợp Maximal Marginal Relevance (MMR) để tăng tính đa dạng.
  3. **Modular / Agentic RAG (Thành thạo):** Định tuyến thích ứng (tự quyết định có cần truy xuất hay không), **Self-RAG** (token tự phản ánh để kiểm chứng mức độ liên quan và tính có căn cứ), **CRAG** (Corrective RAG — dự phòng tìm kiếm web khi độ tin cậy truy xuất thấp) và **GraphRAG** (đồ thị tri thức thực thể-quan hệ + tóm tắt cộng đồng cho tổng hợp toàn cục/đa bước).

### 4.7 Đánh giá Định lượng: Chỉ số IR Cổ điển & RAGAS

- **Nguồn gốc:** Shahul Es, Jithin James, Luis Espinosa-Anke, and Steven Schockaert (2023). *RAGAS: Automated Evaluation of Retrieval Augmented Generation*. URL: `https://arxiv.org/abs/2309.15217`
- **Các Chỉ số Tầng Truy xuất (Tất định):**
  - **Recall@k:** Tỷ lệ tài liệu liên quan thực sự có mặt trong tập top-$`k`$ được truy xuất.
  - **MRR (Mean Reciprocal Rank):** Trung bình của $`1 / \text{rank}_1`$ với $`\text{rank}_1`$ là thứ hạng của đoạn liên quan đầu tiên.
  - **NDCG@k (Normalized Discounted Cumulative Gain):**

```math
\operatorname{DCG}@k = \sum_{i=1}^{k} \frac{2^{\text{rel}_i} - 1}{\log_2(i + 1)}, \qquad \operatorname{NDCG}@k = \frac{\operatorname{DCG}@k}{\operatorname{IDCG}@k}
```

- **Bộ ba Đánh giá RAG Đầu-Cuối (Khung RAGAS Không cần Đáp án Tham chiếu):**
  1. **Độ trung thực (Faithfulness):** Tỷ lệ các mệnh đề nguyên tử trong câu trả lời được tạo sinh có thể suy ra hợp logic từ ngữ cảnh truy xuất (đo lường trực tiếp hiện tượng ảo giác).
  2. **Độ liên quan của Câu trả lời (Answer Relevance):** Mức độ tương thích ngữ nghĩa giữa câu trả lời được tạo sinh và câu hỏi gốc của người dùng.
  3. **Độ chính xác & Độ phủ Ngữ cảnh (Context Precision & Context Recall):** Tỷ lệ tín hiệu trên nhiễu của các đoạn đã xếp hạng và mức độ bao phủ các sự kiện chuẩn (ground-truth facts) trong ngữ cảnh truy xuất.

---

## 5. Nguồn Ưu tiên #3: Bài tập Thực hành Đã xác minh trên Codeforces, Luogu & QOJ

Mọi mã bài Codeforces dưới đây đều đã được đối chiếu chéo với `data/cf_profile.json` (`solved_problem_ids`) và có **độ giao bằng 0** với các bài đã giải. Tập bài tạo thành một lộ trình hoàn chỉnh **Nền tảng → Mục tiêu Cốt lõi (1800–2000) → Thử thách** bao phủ đúng các nguyên lý thuật toán cốt lõi bên trong một bộ máy RAG.

| Cấp độ | Nền tảng & Mã bài | Rating / Độ khó | Nguyên lý Thuật toán RAG Được Kiểm tra | Thẻ Chuẩn & Ràng buộc Chính |
| --- | --- | --- | --- | --- |
| Nền tảng | [Codeforces 4C — Registration System](https://codeforces.com/problemset/problem/4/C) | `1300` | Từ điển đảo bảng băm & phát hiện trùng lặp | `data structures`, `hashing`, `implementation`; $`n \le 10^5`$ |
| Nền tảng | [Luogu P1429 — 平面最近点对（加强版）](https://www.luogu.com.cn/problem/P1429) | 提高+ / 省选− (~1600–1800) | Tìm kiếm Láng giềng Gần nhất 2D Chính xác (Chia để trị / Cây k-D) | `divide and conquer`, `k-D Tree`, `geometry`; $`n \le 2 \times 10^5`$ |
| Mục tiêu Cốt lõi | [Codeforces 706D — Vasiliy's Multiset](https://codeforces.com/problemset/problem/706/D) | `1800` | Tìm kiếm láng giềng gần nhất/xa nhất trên vector nhị phân bằng 0-1 Trie động | `binary search`, `bitmasks`, `data structures`, `trees`; $`q \le 2 \times 10^5`$ |
| Mục tiêu Cốt lõi | [Codeforces 514C — Watto and Mechanism](https://codeforces.com/problemset/problem/514/C) | `1900` | Truy xuất từ vựng mờ (truy vấn sai khác đúng 1 ký tự qua Trie / Băm chuỗi kép) | `binary search`, `data structures`, `hashing`, `strings`; tổng độ dài $`\le 6 \times 10^5`$ |
| Mục tiêu Cốt lõi | [Codeforces 1902E — Collapsing Strings](https://codeforces.com/problemset/problem/1902/E) | `1900` | Tổng hợp Trie tiền tố đảo trên toàn bộ kho tài liệu | `data structures`, `hashing`, `strings`, `trees`; $`\sum \lvert s_i \rvert \le 10^6`$ |
| Mục tiêu Cốt lõi | [Codeforces 1200E — Compress Words](https://codeforces.com/problemset/problem/1200/E) | `2000` | Khử trùng lặp phần chồng lấp phân đoạn dạng luồng (hàm tiền tố KMP / Băm trượt) | `hashing`, `implementation`, `strings`; $`\sum \lvert s_i \rvert \le 10^6`$ |
| Thử thách | [Codeforces 429D — Tricky Function](https://codeforces.com/problemset/problem/429/D) | `2200` | Nhúng tổng tiền tố vào không gian Euclid 2D + NNS Cặp điểm gần nhất | `data structures`, `divide and conquer`, `geometry`; $`n \le 10^5`$ |
| Thử thách | [Codeforces 1196F — K-th Path](https://codeforces.com/problemset/problem/1196/F) | `2200` | Truy xuất đường đi ngắn nhất đa nguồn top-$k$ & cắt tỉa cạnh | `brute force`, `constructive algorithms`, `shortest paths`, `sortings`; $`k \le 400`$ |
| Thử thách | [Luogu P2093 — [国家集训队] JZPFAR](https://www.luogu.com.cn/problem/P2093) | 省选 / NOI− (~2200–2400) | Cây k-D + min-heap kích thước $k$ cắt tỉa $k$-NN / $k$ điểm xa nhất | `k-D Tree`, `heap`, `geometry`; $`n \le 10^5, k \le 20`$ |
| Thử thách | [Luogu P4148 — 简单题](https://www.luogu.com.cn/problem/P4148) | 省选 / NOI− (~2300–2500) | Cây k-D động trực tuyến với tái xây dựng kiểu cây Scapegoat (cập nhật chỉ mục vector trực tuyến) | `k-D Tree`, `2D range query`; $`n \le 2 \times 10^5`$, bắt buộc trực tuyến (forced online) |
| Thử thách | [Luogu P4357 — [CQOI2016] K 远点对](https://www.luogu.com.cn/problem/P4357) | 省选 / NOI− (~2300) | Tìm kiếm độ tương đồng từng cặp top-$k$ toàn cục qua Cây k-D + heuristic hộp bao | `k-D Tree`, `heap`; $`n \le 10^5, k \le 100`$ |
| Thử thách | [Luogu P2483 — 【模板】k 短路 / [SDOI2010] 魔法猪学院](https://www.luogu.com.cn/problem/P2483) | 省选 / NOI− (~2400) | Tìm kiếm đồ thị heuristic $`A^*`$ / $k$ đường đi ngắn nhất Eppstein (định tuyến bằng chứng GraphRAG) | `shortest paths`, `A*`, `leftist tree`; $`n \le 5000, m \le 2 \times 10^5`$ |
| Thử thách | [QOJ #7769 — Axium Crisis (2023–2024 国家集训队互测 R6)](https://qoj.ac/problem/7769) | IOI China Selection (~2700+) | Dung lượng cấu trúc 0-1 Trie nâng cao & phân rã đường đi trên cây | `0-1 Trie`, `trees`, `constructive` |

---

## 6. Nguồn Ưu tiên #4: Đối chiếu Chéo Quốc tế & Tài liệu Kỹ thuật

Chỉ sử dụng để đối chiếu chéo cận độ phức tạp, xác suất đụng độ hàm băm và các thông số kỹ thuật mặc định của chỉ mục vector thực tế:

- **CP-Algorithms — String Hashing:** `https://cp-algorithms.com/string/string-hashing.html` (đối chiếu chéo cận đụng độ băm kép theo nghịch lý ngày sinh khi khử trùng lặp $`10^5`$–$`10^6`$ đoạn tài liệu).
- **CP-Algorithms — Finding the Nearest Pair of Points:** `https://cp-algorithms.com/geometry/nearest_points.html` (đối chiếu chéo cận hằng số đóng gói dải $`O(n \log n)`$ cho cặp điểm gần nhất 2D chính xác).
- **FAISS Official Wiki (Meta AI):** `https://github.com/facebookresearch/faiss/wiki` (đối chiếu chéo đánh đổi bộ nhớ/độ trễ giữa `IndexFlatIP`, `IndexIVFPQ` và `IndexHNSWFlat`).

---

## 7. Danh mục Trích dẫn Nguồn gốc

1. **OI Wiki:**
   - `https://oi-wiki.org/ds/kdt/`
   - `https://oi-wiki.org/ds/skiplist/`
   - `https://oi-wiki.org/string/trie/`
   - `https://oi-wiki.org/string/ac-automaton/`
   - `https://oi-wiki.org/string/hash/`
   - `https://oi-wiki.org/ds/binary-heap/`
   - `https://oi-wiki.org/ds/hash/`
   - `https://oi-wiki.org/search/astar/`
   - `https://oi-wiki.org/graph/shortest-path/`
2. **Tuyển tập Luận văn Đội tuyển Quốc gia Trung Quốc (国家集训队论文):**
   - 魏冉 (2005), *《让算法的效率“跳起来”！——浅谈“跳跃表”的相关操作及其应用》*
   - 齐鑫 (2005), *《搜索方法中的剪枝优化》*
   - 王赟 (2006), *《Trie图的构建、活用与改进》*
   - 董华星 (2009), *《浅析字母树在信息学竞赛中的应用》*
   - 李骥扬 (2009), *《线段跳表——跳表的一个拓展》*
   - 林立 (2021), *《浅析一些维护二维点的算法》*
3. **Các Bài báo Gốc về AI / Truy xuất Thông tin:**
   - Lewis et al. (2020), *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*, NeurIPS 2020 (`https://arxiv.org/abs/2005.11401`)
   - Karpukhin et al. (2020), *Dense Passage Retrieval for Open-Domain Question Answering*, EMNLP 2020 (`https://arxiv.org/abs/2004.04906`)
   - Malkov & Yashunin (2018/2020), *Efficient and Robust Approximate Nearest Neighbor Search Using Hierarchical Navigable Small World Graphs*, IEEE TPAMI (`https://arxiv.org/abs/1603.09320`)
   - Robertson & Zaragoza (2009), *The Probabilistic Relevance Framework: BM25 and Beyond*, FnTIR (`https://doi.org/10.1561/1500000019`)
   - Cormack, Clarke, & Buettcher (2009), *Reciprocal Rank Fusion outperforms Condorcet and individual Rank Learning Methods*, SIGIR 2009 (`https://doi.org/10.1145/1571941.1572114`)
   - Johnson, Douze, & Jégou (2019), *Billion-scale similarity search with GPUs*, IEEE TBD (`https://arxiv.org/abs/1702.08734`)
   - Gao et al. (2023/2024), *Retrieval-Augmented Generation for Large Language Models: A Survey* (`https://arxiv.org/abs/2312.10997`)
   - Es et al. (2023), *RAGAS: Automated Evaluation of Retrieval Augmented Generation* (`https://arxiv.org/abs/2309.15217`)
4. **Các Hệ thống Chấm bài Lập trình Thi đấu:**
   - Codeforces Problemset (`https://codeforces.com/apiHelp`): `4C`, `706D`, `514C`, `1902E`, `1200E`, `429D`, `1196F`
   - Luogu (`https://www.luogu.com.cn/`): `P1429`, `P2093`, `P4148`, `P4357`, `P2483`
   - QOJ (`https://qoj.ac/`): `#7769`
