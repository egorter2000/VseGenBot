from aiogram import Router, types, F
from aiogram.filters import CommandStart
from keyboards.main_menu import get_main_menu
import config

router = Router()

# Проверка на администратора (вас)
def is_admin(user_id: int) -> bool:
    return user_id == config.ADMIN_ID

@router.message(CommandStart())
async def cmd_start(message: types.Message):
    """Приветственное сообщение и запуск меню."""
    if not is_admin(message.from_user.id):
        await message.answer("⚠️ Доступ закрыт. Этот бот предназначен только для личного пользования.")
        return
    
    # Текст приветствия, как у SYNTX
    welcome_text = (
        "👋 **Добро пожаловать в SYNTX AL Clone!**\n\n"
        "Я ваш персональный ИИ-ассистент. Я объединяю возможности самых современных нейросетей "
        "в одном интерфейсе Telegram.\n\n"
        "**Выберите нужный раздел в меню ниже:**"
    )
    
    await message.answer(
        welcome_text,
        reply_markup=get_main_menu(),
        parse_mode="Markdown"
    )

@router.message(F.text == "💬 ChatGPT-4 Omni (Текст)")
async def text_ai_mode(message: types.Message):
    """Инструкция по использованию текстового режима."""
    if not is_admin(message.from_user.id): return
    await message.answer("📝 **Режим текста активирован.**\nПросто отправьте мне любое сообщение, и я отвечу вам с помощью нейросети Groq (Llama-3).")

@router.message(F.text == "🎨 Дизайн с ИИ (Изображения)")
async def image_ai_mode(message: types.Message):
    """Инструкция по генерации изображений."""
    if not is_admin(message.from_user.id): return
    await message.answer("🎨 **Режим генерации изображений.**\nНапишите промпт (описание картинки) и начните его со слова **'рисуй'** или **'image'**. Например:\n`рисуй кота в космосе`.")

@router.message(F.text == "ℹ️ Помощь")
async def help_command(message: types.Message):
    """Краткая справка."""
    if not is_admin(message.from_user.id): return
    help_text = (
        "🤖 **Как пользоваться ботом:**\n\n"
        "1. **Текст:** Пишите любые вопросы, бот ответит через Groq API.\n"
        "2. **Картинки:** Пишите `рисуй [описание]`, чтобы создать изображение.\n"
        "3. **Настройки:** Здесь можно будет сменить API-ключи (в будущем).\n\n"
        "Этот бот — бесплатный клон для личного пользования."
    )
    await message.answer(help_text, parse_mode="Markdown")

@router.message(F.text == "🎬 Видео будущего")
async def video_placeholder(message: types.Message):
    """Заглушка для видео-генерации."""
    if not is_admin(message.from_user.id): return
    await message.answer("🚫 **Генерация видео пока недоступна.**\nПоскольку видео-модели платные и дорогие, эта функция отключена в бесплатном клоне. Для видео используйте Groq для сценариев или бесплатные веб-сервисы.")

@router.message(F.text == "🎧 Аудио с ИИ")
async def audio_placeholder(message: types.Message):
    """Заглушка для аудио-генерации."""
    if not is_admin(message.from_user.id): return
    await message.answer("🎧 **Аудио-функции в разработке.**\nСкоро здесь будет синтез речи (TTS) и распознавание голоса.")
