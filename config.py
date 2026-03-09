import os
from dotenv import load_dotenv

# Загружаем переменные из .env (для локальной разработки)
# На Railway эти переменные будут заданы в настройках (Environment Variables)
load_dotenv()

# Основные настройки бота
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID", 0))  # Ваш ID в Telegram для личного доступа

# API ключи для нейросетей
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")  # Если есть, для DALL-E/GPT
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")  # Если есть, для Gemini

# Настройки моделей
DEFAULT_TEXT_MODEL = "llama-3.3-70b-versatile"  # Модель Groq
DEFAULT_IMAGE_MODEL = "pollinations"  # По умолчанию бесплатная генерация
