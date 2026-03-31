import os
from google import genai

def get_gemini_client():
    from dotenv import load_dotenv
    load_dotenv() # Load variables from .env
    
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("Lỗi: Không tìm thấy GEMINI_API_KEY trong file .env")
    
    return genai.Client(api_key=api_key)

def embed_text(text: str) -> list[float]:
    """
    Dùng Gemini API để lấy vector (embedding) của đoạn văn bản.
    Model sử dụng: gemini-embedding-001
    """
    client = get_gemini_client()
    # Gọi API embedding của Google
    response = client.models.embed_content(
        model='gemini-embedding-001',
        contents=text
    )
    return response.embeddings[0].values

def embed_texts(texts: list[str]) -> list[list[float]]:
    """
    Nhúng nhiều đoạn văn bản cùng lúc.
    """
    embeddings = []
    for t in texts:
        embeddings.append(embed_text(t))
    return embeddings
