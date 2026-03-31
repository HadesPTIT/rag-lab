import os
import sys

from src.rag_pipeline import ingest_directory, ask_question

def main():
    print("Khởi chạy hệ thống Local RAG (Google Gemini API)")
    
    # 1. Kiểm tra API Key
    from dotenv import load_dotenv
    load_dotenv()
    if not os.getenv("GEMINI_API_KEY"):
        print("Vui lòng tạo file .env và thêm dòng GEMINI_API_KEY=your_google_ai_studio_api_key")
        print("Mẹo: Lấy key miễn phí tại https://aistudio.google.com/app/apikey")
        sys.exit(1)
        
    docs_dir = "docs"
    if not os.path.exists(docs_dir):
        print(f"Không tìm thấy thư mục {docs_dir}")
        sys.exit(1)

    print("\n--- BƯỚC 1: LOAD VÀ NHÚNG TÀI LIỆU DẠNG VECTOR ---")
    # Tự động nạp toàn bộ file .txt trong folder docs vào DB
    ingest_directory(docs_dir)
    
    print("\n--- BƯỚC 2: RAG CHAT BOT SẴN SÀNG ---")
    print("Gõ 'thoát' hoặc 'exit' để dừng.")
    
    while True:
        try:
            query = input("\nBạn hỏi gì (về tài liệu): ")
            if query.lower() in ["thoát", "exit", "quit", "q"]:
                break
            
            if not query.strip():
                 continue

            ask_question(query)
            
        except KeyboardInterrupt:
            print("\nĐã thoát.")
            break
        except Exception as e:
            print(f"Đã xảy ra lỗi: {e}")

if __name__ == "__main__":
    main()
