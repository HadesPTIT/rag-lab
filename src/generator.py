from src.embedder import get_gemini_client

def generate_answer(query: str, retrieved_contexts: list[str]) -> str:
    """
    Gửi câu hỏi của người dùng kèm theo kiến thức bổ sung (context) vào Model Gemini.
    Model sẽ dựa trên context đó để sinh ra câu trả lời chính xác.
    """
    client = get_gemini_client()
    
    # Gộp các dòng text tìm được thành một đoạn văn (context) duy nhất
    context_text = "\n\n".join(retrieved_contexts)
    
    # Kỹ thuật Prompt Engineering cơ bản: Yêu cầu AI chỉ trả lời bằng context cung cấp.
    prompt = f"""
Sử dụng nội dung dưới đây để trả lời câu hỏi của tôi. Nếu nội dung không có câu trả lời, hãy nói là "Tôi không biết" dựa trên tài liệu.
Không bịa ra thông tin.

---
Nội dung tài liệu (Context):
{context_text}

---
Câu hỏi: {query}
Câu trả lời:
"""

    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt
    )
    
    return response.text
