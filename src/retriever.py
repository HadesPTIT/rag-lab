from src.embedder import embed_text
from src.vectorstore import get_or_create_collection

def retrieve_similar_chunks(query: str, top_k: int = 2, collection_name: str = "rag_docs") -> list[str]:
    """
    Nhận câu hỏi người dùng, nhúng thành vector và tìm kiếm trong ChromaDB.
    """
    # 1. Chuyển câu hỏi (query) thành vector
    query_vector = embed_text(query)
    
    # 2. Tìm kiếm các vector giống nó nhất trong ChromaDB
    collection = get_or_create_collection(collection_name)
    results = collection.query(
        query_embeddings=[query_vector],
        n_results=top_k
    )
    
    # 3. Trả về văn bản (documents) của các chunk tìm được
    # `results["documents"]` trả về list các lists
    if not results or "documents" not in results or not results["documents"]:
        return []
        
    return results["documents"][0]
