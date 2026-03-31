# Local RAG Lab (Google Gemini API & ChromaDB)

Một dự án tối giản minh họa cơ chế hoạt động của hệ thống **Retrieval-Augmented Generation (RAG)** chạy tại local, sử dụng **Google Gemini API** làm LLM và **ChromaDB** làm cơ sở dữ liệu vector (Vector Store).

Dự án này rất phù hợp để học hỏi và rèn luyện các nguyên lý cơ bản của kỹ thuật RAG (RAG from Scratch) - quy trình từ khi đọc một file văn bản cho đến khi chatbot trả lời dựa trên file đó.

## Tính năng chính

- **Document Ingestion**: Tự động đọc file văn bản (`txt`), cắt nhỏ (chunking) và nhúng vector (embedding).
- **Local Vector Storage**: Sử dụng `chromadb` để lưu trữ vector hoàn toàn tại local, không cần cài đặt database server phức tạp.
- **Q&A Chatbot**: Tích hợp Google Gemini API qua gói `google-genai` mới nhất để sinh câu trả lời chi tiết, dựa trên nội dung tìm được trong tài liệu.

## Trúc thư mục

```text
rag-lab/
├── docs/                # Thư mục chứa tài liệu để nhồi vào hệ thống (thả được nhiều file .txt)
├── src/                 # Chứa mã nguồn logic chính
│   ├── chunker.py       # Tách tài liệu lớn thành các chunk nhỏ
│   ├── generator.py     # Gọi Gemini API để sinh câu trả lời (LLM)
│   ├── rag_pipeline.py  # Quy trình RAG (Ingest & Ask)
│   ├── retriever.py     # Tìm kiếm và trích xuất chunk liên quan từ Vector Store
│   └── vectorstore.py   # Quản lý lưu trữ/truy vấn ChromaDB
├── main.py              # File chạy chính của chương trình
├── .env.example         # File mẫu chứa cấu hình biến môi trường
└── requirements.txt     # Danh sách các thư viện cần cài đặt
```

## Hướng dẫn Cài đặt

### Bước 1: Yêu cầu hệ thống
- Tương thích với Python 3.9 trở lên.

### Bước 2: Tạo môi trường ảo (Virtual Environment)
Mở terminal và chạy lệnh sau (khuyên dùng để tránh xung đột thư viện):

```bash
python3 -m venv venv

# Kích hoạt trên Mac/Linux:
source venv/bin/activate

# Kích hoạt trên Windows:
venv\Scripts\activate
```

### Bước 3: Cài đặt thư viện
```bash
pip3 install -r requirements.txt
```

### Bước 4: Cấu hình API Key
1. Truy cập [Google AI Studio](https://aistudio.google.com/app/apikey) và tạo một API Key miễn phí.
2. Copy file `.env.example` thành `.env`:
   ```bash
   cp .env.example .env
   ```
3. Mở file `.env` và thêm API Key của bạn:
   ```env
   GEMINI_API_KEY=your_google_api_key_here
   ```

### Bước 5: Chuẩn bị dữ liệu tài liệu
Hãy đổ tất cả hoặc bất kỳ lượng file văn bản `.txt` nào bạn có vào trong thư mục `docs/`. Hệ thống sẽ tự động gom và "tiêu hóa" toàn bộ số file này vào làm kho tàng kiến thức cho chatbot RAG.

## Hướng dẫn Sử dụng

Khởi chạy hệ thống bằng lệnh:

```bash
python3 main.py
```

**Quy trình diễn ra khi chương trình khởi chạy:**
1. **Load và Ingest**: Chương trình sẽ quét hàng loạt và đọc toàn bộ các file `.txt` có trong folder `docs/`, cắt ra thành nhiều đoạn nhỏ và đồng nhất chúng vào ChromaDB trong một lần duy nhất.
2. **Chatbot Sẵn sàng**: Bạn có thể bắt đầu đặt câu hỏi liên quan đến nội dung tài liệu. 
3. Nếu muốn dừng chương trình, bạn gõ `thoát`, `q` hoặc nhấn `Ctrl+C`.

## Cơ chế RAG trong dự án này

- `query` (Câu hỏi của bạn) -> `ChromaDB` trả về 2 đoạn văn bản liên quan nhất (Contexts).
- `Contexts` + `query` -> Góp thành một Prompt gửi lên `Gemini API`.
- `Gemini API` -> Câu trả lời chính xác, bám sát tài liệu.
