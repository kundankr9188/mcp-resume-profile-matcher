from langchain_google_genai import ChatGoogleGenerativeAI


class GoogleAIStudioClient:
    def __init__(self, model: str, google_api_key: str, temperature: float = 0.2):
        self.llm = ChatGoogleGenerativeAI(
            model=model,
            google_api_key=google_api_key,
            temperature=temperature,
        )

    def generate_text(self, prompt: str) -> str:
        return self.llm(prompt)
