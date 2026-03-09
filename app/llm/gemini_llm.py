
# from google import genai


# class GeminiLLM:
#     def __init__(self, api_key: str, model_name: str = "gemini-1.5-pro"):
#         self.client = genai.Client(api_key=api_key)
#         self.model_name = model_name

#     def generate(self, prompt: str, max_tokens: int = 1400) -> str:
#         response = self.client.models.generate_content(
#             model=self.model_name,
#             contents=prompt,
#             config={
#                 "max_output_tokens": max_tokens,
#                 "temperature": 0.3,
#             }
#         )
#         return response.text
from google import genai


class GeminiLLM:
    def __init__(self, api_key: str, model_name: str = "models/gemini-1.5-flash"):
        self.client = genai.Client(api_key=api_key)
        self.model_name = model_name

    def generate(self, prompt: str) -> str:
        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt
            )

            if hasattr(response, "text"):
                return response.text

            return ""

        except Exception as e:
            raise RuntimeError(f"Gemini failed → {e}")