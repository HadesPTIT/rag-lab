import chromadb
import hashlib
from src.embedder import embed_texts

# Khởi tạo client lưu trữ local trong thư mục ./chroma_db
chroma_client = chromadb.PersistentClient(path="./chroma_db")

def get_or_create_collection(collection_name: str = "rag_docs"):
    """
    Lấy collection (bảng dữ liệu) nếu có, nếu chưa có thì tạo mới.
    """
    return chroma_client.get_or_create_collection(name=collection_name)

def add_to_vectorstore(chunks: list[str], collection_name: str = "rag_docs"):
    """
    Nhúng vector cho các chunks và lưu vào ChromaDB.
    """
    if not chunks:
        return

    collection = get_or_create_collection(collection_name)
    
    # 1. Gọi Gemini biến text thành Vector
    print(f"Bắt đầu embedding {len(chunks)} chunks bằng Gemini API...")
    embeddings = embed_texts(chunks)
    
    # 2. Tạo ID ngẫu nhiên cho mỗi đoạn bằng cách băm văn bản (Tránh lỗi trùng ID khi chạy lại)
    ids = []
    for chunk in chunks:
        # Nhờ việc băm(hash), nếu nội dung đoạn chữ giống nhau thì ID giống nhau -> DB sẽ hiểu là đè lên nhau
        chunk_hash = hashlib.md5(chunk.encode("utf-8")).hexdigest()
        ids.append(f"chunk_{chunk_hash}")
    
    # 3. Lưu vào DB bằng UPSERT (Thêm mới nếu chưa có, Cập nhật nếu ID đã tồn tại)
    collection.upsert(
        documents=chunks,
        embeddings=embeddings,
        ids=ids
    )
    print("Đã lưu dữ liệu vào ChromaDB thành công!")
