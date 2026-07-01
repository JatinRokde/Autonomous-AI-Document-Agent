from google import genai

from app.config import settings
from app.llm.base import BaseLLM


class GeminiLLM(BaseLLM):

    def __init__(self):
        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

    def generate(self, prompt: str) -> str:

        response = self.client.models.generate_content(
            model=settings.MODEL_NAME,
            contents=prompt,
        )

        print("\nFULL GEMINI RESPONSE")
        print(response)
        print()

        return response.text