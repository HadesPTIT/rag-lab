import os
from src.chunker import load_and_chunk_file
from src.vectorstore import add_to_vectorstore
from src.retriever import retrieve_similar_chunks
from src.generator import generate_answer

def ingest_directory(dirpath: str, collection_name: str = "rag_docs"):
    """
    Duyệt tất cả các file text trong thư mục và nhồi vào VectorDB
    """
    if not os.path.exists(dirpath):
        print(f"Không tìm thấy thư mục {dirpath}.")
        return

    all_chunks = []
    
    for filename in os.listdir(dirpath):
        if filename.endswith(".txt"):
            filepath = os.path.join(dirpath, filename)
            print(f"Đang đọc file: {filepath}...")
            chunks = load_and_chunk_file(filepath)
            print(f"  -> Cắt được {len(chunks)} đoạn (chunks).")
            all_chunks.extend(chunks)
            
    if all_chunks:
        print(f"Tổng cộng có {len(all_chunks)} chunks chuẩn bị đưa vào ChromaDB.")
        add_to_vectorstore(all_chunks, collection_name)
    else:
        print(f"Cảnh báo: Không tìm thấy file .txt nào trong thư mục {dirpath}")

def ingest_document(filepath: str, collection_name: str = "rag_docs"):
    """
    Quy trình nhồi dữ liệu (Ingestion Pipeline)
    File -> Chunks -> Embeddings -> ChromaDB
    """
    print(f"Bắt đầu xử lý file: {filepath}")
    chunks = load_and_chunk_file(filepath)
    print(f"Đã cắt file thành {len(chunks)} đoạn (chunks).")
    
    add_to_vectorstore(chunks, collection_name)

def ask_question(query: str, collection_name: str = "rag_docs"):
    """
    Quy trình trả lời câu hỏi (RAG Pipeline)
    Query -> Embed -> Chroma Search (Top K) -> Context + Query -> LLM -> Answer
    """
    print("--------------------------------------------------")
    print(f"Question: {query}")
    print("Đang tìm kiếm thông tin liên quan trong Database (ChromaDB)...")
    
    # Mặc định mình lấy 2 đoạn liên quan nhất (top_k=2)
    contexts = retrieve_similar_chunks(query, top_k=2, collection_name=collection_name)
    
    if not contexts:
        print("Không tìm thấy thông tin phù hợp trong DB.")
        return
        
    print(f"Đã tìm thấy {len(contexts)} đoạn liên quan để làm context.")
    for i, ctx in enumerate(contexts):
         print(f"  [Context {i+1}]: {ctx[:50]}...")
    
    print("Đang gửi Context + Câu hỏi lên Gemini API...")
    answer = generate_answer(query, contexts)
    print("\nTrả lời:")
    print(answer)
    print("--------------------------------------------------")
