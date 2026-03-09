# # import google.generativeai as genai

# # MODEL_NAME = "models/gemini-1.5-flash"

# # def generate_text(prompt: str, gemini_api_key: str) -> str:
# #     """
# #     Gemini LLM adapter (user-provided key)
# #     """
# #     genai.configure(api_key=gemini_api_key)

# #     model = genai.GenerativeModel(MODEL_NAME)

# #     response = model.generate_content(
# #         prompt,
# #         generation_config={
# #             "temperature": 0.3,
# #             "max_output_tokens": 800,
# #         }
# #     )

# #     return response.text.strip()
# from google import genai

# class GeminiLLM:
#     def __init__(self, api_key: str):
#         self.client = genai.Client(api_key=api_key)

#     def generate(self, prompt: str) -> str:
#         response = self.client.models.generate_content(
#             model="gemini-1.0-pro",
#             contents=[
#                 {
#                     "role": "user",
#                     "parts": [{"text": prompt}]
#                 }
#             ],
#             config={
#                 "temperature": 0.1,
#                 "max_output_tokens": 700,
#             }
#         )

#         return response.text.strip()


# from google import genai


# class GeminiLLM:
#     def __init__(self, api_key: str, model_name: str = "gemini-2.5-flash"):
#         self.client = genai.Client(api_key=api_key)
#         self.model_name = model_name

#     def generate(self, prompt: str, max_tokens: int = 600) -> str:
#         try:
#             response = self.client.models.generate_content(
#                 model=self.model_name,
#                 contents=prompt,
#                 config={
#                     "max_output_tokens": max_tokens,
#                     "temperature": 0.3,
#                 }
#             )
#             return response.text

#         except Exception as e:
#             # Let caller handle this (FastAPI already does)
#             raise RuntimeError(f"Gemini generation failed: {e}")


# from google import genai
# import google.generativeai as genai


# class GeminiLLM:
#     def __init__(self, api_key: str, model_name: str = "gemini-2.5-flash-lite"):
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
    def __init__(self, api_key: str, model_name: str = "gemini-2.5-flash-lite"):
        self.client = genai.Client(api_key=api_key)
        self.model_name = model_name

    def generate(self, prompt: str, max_tokens: int = 1400) -> str:
        response = self.client.models.generate_content(
            model=self.model_name,
            contents=prompt,
            config={
                "max_output_tokens": max_tokens,
                "temperature": 0.3,
            }
        )
        return response.text
