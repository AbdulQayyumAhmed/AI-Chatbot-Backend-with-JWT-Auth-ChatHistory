from google import genai
from app.core.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

async def get_ai_response(prompt: str) -> str:
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        raw_reply = response.text
        if not raw_reply:
            raise ValueError("Empty response from Gemini API")
        clean_reply = " ".join(raw_reply.replace("\n"," ").replace("\r"," ").split())
        return clean_reply
    except Exception as e:
        raise RuntimeError(f"Gemini API error: {str(e)}")