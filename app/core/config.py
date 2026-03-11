import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
SECRET_KEY = os.getenv("SECRET_KEY")

if not GEMINI_API_KEY:
    raise ValueError("Gemini API key is missing.")

if not SECRET_KEY:
    raise ValueError("Secret key is missing.")