import openai
from typing import List, Dict

class OpenAIClient:
    def __init__(self, api_key: str, model: str = "gpt-3.5-turbo"):
        self.client = openai.OpenAI(api_key=api_key)
        self.model = model

    def chat(self, messages: List[Dict]) -> str:
        """
        Gọi OpenAI API với messages format chuẩn OpenAI
        Messages format: [{"role": "user|assistant|system", "content": "text"}]
        """
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception as e:
            raise Exception(f"Lỗi khi gọi OpenAI API: {str(e)}")

    def chat_stream(self, messages: List[Dict]):
        """
        Stream response từ OpenAI API
        """
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                stream=True
            )
            
            for chunk in response:
                if chunk.choices[0].delta.content is not None:
                    yield chunk.choices[0].delta.content
                    
        except Exception as e:
            raise Exception(f"Lỗi khi stream OpenAI API: {str(e)}")

    def generate_content(self, messages: List[Dict]) -> object:
        """
        Wrapper method để tương thích với interface cũ của Gemini
        Trả về object có thuộc tính .text
        """
        class OpenAIResponse:
            def __init__(self, text: str):
                self.text = text
        
        content = self.chat(messages)
        return OpenAIResponse(content)

    def generate_content_stream(self, messages: List[Dict]):
        """
        Stream response cho RAG system
        """
        return self.chat_stream(messages)

    def health_check(self) -> bool:
        """
        Kiểm tra kết nối với OpenAI API
        """
        try:
            # Gọi một API đơn giản để test kết nối
            self.client.models.list()
            return True
        except Exception:
            return False
