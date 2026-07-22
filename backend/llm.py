import google.genai as genai
from backend.config import GEMINI_API_KEY

# Configure Gemini
client = genai.Client(api_key=GEMINI_API_KEY)
MODEL = "gemini-2.0-flash"


def ask_llm(prompt: str) -> str:
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )
        return response.text.strip()
    except Exception as exc:
        raise RuntimeError(f"Gemini request failed: {exc}") from exc
