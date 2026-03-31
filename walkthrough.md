# Trực quan hóa Hệ thống Local RAG

> [!NOTE] 
> RAG là gì? Hãy coi RAG là hình thức AI làm "bài thi mở". Thay vì nhồi nhét ghi nhớ kiến thức (quá tải và dễ bịa chuyện), hệ thống sẽ chủ động lấy tài liệu nội bộ đưa cho AI đọc và định hướng trả lời người dùng chính xác. 
>
> Về mặt thuật ngữ, **Retrieval-Augmented Generation (RAG)** là viết tắt của:
> *   **Retrieval (Truy xuất):** Tìm kiếm thông tin từ nguồn ngoài (như database, vector DB, file docs,…).
> *   **Augmented (Bổ sung):** Bổ sung thêm các thông tin nội bộ vừa tìm được vào ngữ cảnh gốc.
> *   **Generation (Sinh văn bản):** Xử lý và sinh ra câu trả lời bằng LLM (như Gemini, GPT,...).
> 
> **Hiểu đơn giản:** RAG = Lấy thêm dữ liệu liên quan → Đưa vào LLM → Rồi mới trả lời. 

Dự án này (`rag-lab`) chia quy trình làm 2 phần chính:

---

## 1. Nạp Dữ Liệu (Chuẩn bị kiến thức)

Quá trình này chỉ xảy ra khi có tài liệu mới cần đưa vào cơ sở dữ liệu cục bộ.

```mermaid
flowchart TD
    A["Tệp Văn Bản"] -->|Đọc file| B("Chunker\n(Băm nhỏ tài liệu)")
    B -->|Các đoạn văn nhỏ| C("Embedder\n(Biến chữ thành vector số)")
    C -->|Vector số học| D[("ChromaDB\n(Local Database)")]
```

### 1.1. Chuẩn bị file thô (.txt)
Văn bản là đầu vào thô nguyên bản của hệ thống.

### 1.2. Băm nhỏ tài liệu (`chunker.py`)
Mô hình ngôn ngữ có giới hạn ngữ cảnh nhất định, vì thế tài liệu dài cần được chia thành nhiều đoạn nhỏ trước khi xử lý.

> [!TIP] Chiến thuật cắt Chunk
> *   **Kích thước (Chunk Size):** Thường từ 500 - 1500 ký tự. Quá nhỏ sẽ làm mất đại từ nhân xưng, quá lớn sẽ làm loãng trọng tâm khiến tìm kiếm giảm chính xác.
> *   **Độ gối đầu (Overlap):** Thường lấy 10-20% kích thước chunk. Giúp giữ nguyên cụm từ hoặc câu bị đoạn cắt chia rẽ, đảm bảo mạch ý nghĩa thông suốt.

### 1.3. Mã hóa thành Vector (`embedder.py`)
Sử dụng Embedding API để số hóa từng đoạn văn bản thành mảng tọa độ (vector) trên không gian số học.

> [!IMPORTANT] Số chiều của Embedding (Dimensions)
> Embedding biểu diễn văn bản trong không gian đa chiều. Hai độ dài/chiều không gian càng gần thì ý nghĩa càng đồng điệu.
> * **384 - 768 chiều:** Mô hình mã nguồn mở cực nhẹ chạy local (MiniLM, BGE). Nhanh nhẹ nhưng khả năng phân tách hàm ý phức tạp còn hạn chế.
> * **1536 chiều:** Tiêu chuẩn công nghiệp phổ biến trên cloud (như OpenAI `text-embedding-3-small`).
> * **3072 chiều:** Độ chính xác cực cao chuyên biệt hóa dành cho y khoa, tài chính, luật trị nhưng tốn kém tài nguyên nhất.

### 1.4. Lưu trữ vào Vector Database (`vectorstore.py`)
Lưu tất cả tọa độ véc-tơ đã tạo vào cơ sở dữ liệu, cụ thể ở đây là sử dụng hệ thống ChromaDB.

> [!CAUTION] Hệ thống Vector DB hoạt động như thế nào?
> * Nhờ thuật toán tìm kiếm không gian gần nhất (ANN), cơ sở dữ liệu có thể lùng sục ra đáp án một cách chớp nhoáng mà không cần duyệt toàn bộ file hệ thống.
> * **Collections:** Database phân chia độc lập các miền kiến thức/chủ đề tách rời bằng "Collection" một cách quy củ, giống như "Table" trong SQL.
> * **Metadata:** Bảng dữ liệu có thể gắn thẻ nhãn cho từng đoạn văn bản, cho phép áp dụng bộ lọc tùy biến trước (ví dụ: chỉ tìm trong chương 3).

---

## 2. Hỏi Đáp và Trả Lời (Quy trình RAG)

Vòng lặp xảy ra liên tục khi người dùng trực tiếp tương tác gõ câu hỏi từ ứng dụng.

```mermaid
flowchart TD
    User(("Người dùng")) -->|1. Đặt câu hỏi| Q["Câu hỏi"]
    Q -->|2. Dịch thành Vector| E("Embedder")
    E -->|3. Mang tọa độ quét trên DB| DB[("ChromaDB")]
    DB -->|4. Lọc ra đoạn trích gần nhất| C["Tài liệu ngữ cảnh\n(Top K chunks)"]
    C -->|5. Trộn thành biến dữ liệu| P("Prompt Tổng Hợp")
    Q -->|5. Trộn thành biến dữ liệu| P
    P -->|6. Chèn vào LLM phân tích| LLM("LLM (Gemini 2.5 Flash)")
    LLM -->|7. Tạo xuất câu trả lời chuẩn| User
```

### 2.1. Mã hóa truy vấn (`embedder.py`)
Câu hỏi của người dùng ngay lập tức được mã hóa thành hệ mét vector bằng chính mô hình nhúng đã dùng ban nãy.

### 2.2. Tìm kiếm nhanh (`retriever.py`)
Thả vector câu hỏi vào thuật toán của ChromaDB để rà soát khoảng cách (Cosine Similarity). Nhặt thẳng top (VD: k=2) những văn bản có vị trí toán học sát rạt quanh câu hỏi nhô lên. 

### 2.3. Tổng hợp thông tin (`generator.py`)
Nhét toàn bộ câu hỏi và lượng chữ thông tin tìm được vào khuôn mẫu. Một "mệnh lệnh prompt" xuất hiện sẽ hướng dẫn nhiệm vụ trả lời thông tin tường minh và cấm đoán LLM không bịa chuyện trái ngữ cảnh tài liệu cấp cho.

### 2.4. Trích xuất câu trả lời
Mô hình Ngôn ngữ có quy mô lớn (LLM - Gemini) bắt đầu dùng năng lực quy nạp văn phong tốt để tóm lược thông tin trong "chiếc mỏ neo" được cấp, đưa ra kết quả cuối sạch sẽ và phản hồi phía người dùng hoàn tất chu trình.
