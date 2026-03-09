import httpx
import os
from groq import Groq
import config

# Клиент для Groq (текст)
groq_client = None
if config.GROQ_API_KEY:
    groq_client = Groq(api_key=config.GROQ_API_KEY)

async def get_text_response(prompt: str, model: str = config.DEFAULT_TEXT_MODEL) -> str:
    """Получает ответ от Groq или другой текстовой модели."""
    if not groq_client:
        return "Ошибка: GROQ_API_KEY не задан в настройках."
    
    try:
        completion = groq_client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "Ты - полезный ИИ ассистент, клон бота SYNTX."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=2048,
        )
        return completion.choices[0].message.content
    except Exception as e:
        return f"Ошибка при запросе к Groq: {str(e)}"

async def generate_image_url(prompt: str) -> str:
    """Генерирует изображение через бесплатный API Pollinations.ai."""
    # Pollinations.ai генерирует изображение по URL с закодированным промптом
    import urllib.parse
    encoded_prompt = urllib.parse.quote(prompt)
    # Возвращаем прямую ссылку на изображение
    return f"https://image.pollinations.ai/prompt/{encoded_prompt}?width=1024&height=1024&nologo=true"

async def get_gemini_response(prompt: str) -> str:
    """Заглушка для Gemini (если пользователь захочет расширить)."""
    # Реализация может быть добавлена при наличии ключа
    return "Gemini API не настроен."
