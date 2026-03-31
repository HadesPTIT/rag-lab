def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    """
    Cắt một đoạn văn bản dài thành các đoạn nhỏ (chunks) để dễ embedding.
    Sử dụng overlap (gối lên nhau) để không bị mất context ở giữa các đoạn.
    """
    chunks = []
    # Cắt văn bản thô sơ bằng cách dùng substring
    # Trong thực tế có thể dùng CharacterTextSplitter của Langchain
    start = 0
    text_length = len(text)
    
    while start < text_length:
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - overlap
        
    return chunks

def load_and_chunk_file(filepath: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    """
    Đọc file text và trả về danh sách các chunks.
    """
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()
    return chunk_text(text, chunk_size, overlap)
