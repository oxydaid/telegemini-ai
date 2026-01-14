import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    BOT_TOKEN = os.getenv("BOT_TOKEN")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

    try:
        ADMIN_ID = int(os.getenv("ADMIN_ID", 0))
    except (ValueError, TypeError):
        ADMIN_ID = 0 

    BOT_MODE = "public" 

    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN tidak ditemukan di .env")
    if not GEMINI_API_KEY:
        raise ValueError("GEMINI_API_KEY tidak ditemukan di .env")

config = Config()