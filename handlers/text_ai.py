from aiogram import Router, types, F
from utils.ai_clients import get_text_response, generate_image_url
import config

router = Router()

# Проверка на администратора (вас)
def is_admin(user_id: int) -> bool:
    return user_id == config.ADMIN_ID

@router.message(F.text)
async def handle_any_text(message: types.Message):
    """Главный обработчик всех текстовых сообщений."""
    if not is_admin(message.from_user.id): return
    
    # Обработка команд генерации изображений
    text = message.text.lower()
    if text.startswith("рисуй") or text.startswith("image") or text.startswith("draw"):
        # Извлекаем промпт (удаляем слово 'рисуй')
        prompt = message.text.split(maxsplit=1)[-1] if len(message.text.split()) > 1 else ""
        
        if not prompt:
            await message.answer("⚠️ Пожалуйста, напишите описание картинки. Например: `рисуй кота в очках`.")
            return
            
        wait_msg = await message.answer("🎨 **Генерирую изображение...** Пожалуйста, подождите.")
        
        try:
            image_url = await generate_image_url(prompt)
            await message.answer_photo(
                photo=image_url, 
                caption=f"🎨 **Ваш запрос:** {prompt}",
                parse_mode="Markdown"
            )
            await wait_msg.delete()
        except Exception as e:
            await message.answer(f"❌ Произошла ошибка при генерации изображения: {str(e)}")
            await wait_msg.delete()
        return

    # Если это обычный текст (не команда рисования)
    # Исключаем системные сообщения меню
    if message.text in ["💬 ChatGPT-4 Omni (Текст)", "🎨 Дизайн с ИИ (Изображения)", "⚙️ Настройки", "ℹ️ Помощь", "🎬 Видео будущего", "🎧 Аудио с ИИ"]:
        return

    # Отправляем запрос в Groq
    wait_msg = await message.answer("💬 **Думаю...**")
    
    try:
        response = await get_text_response(message.text)
        # Если ответ слишком длинный, Telegram может его не принять целиком (лимит 4096 символов)
        if len(response) > 4000:
            for x in range(0, len(response), 4000):
                await message.answer(response[x:x+4000])
        else:
            await message.answer(response)
        await wait_msg.delete()
    except Exception as e:
        await message.answer(f"❌ Произошла ошибка при получении ответа: {str(e)}")
        await wait_msg.delete()
