from aiogram import types
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder

def get_main_menu():
    """Создает главное меню в стиле SYNTX."""
    builder = ReplyKeyboardBuilder()
    
    # Кнопки основного функционала
    builder.row(types.KeyboardButton(text="💬 ChatGPT-4 Omni (Текст)"))
    builder.row(types.KeyboardButton(text="🎨 Дизайн с ИИ (Изображения)"))
    builder.row(types.KeyboardButton(text="🎧 Аудио с ИИ"), types.KeyboardButton(text="🎬 Видео будущего"))
    builder.row(types.KeyboardButton(text="⚙️ Настройки"), types.KeyboardButton(text="ℹ️ Помощь"))
    
    # Регулируем размер кнопок
    return builder.as_markup(resize_keyboard=True)

def get_image_options():
    """Инлайн-кнопки для выбора стиля или параметров изображения."""
    builder = InlineKeyboardBuilder()
    builder.row(types.InlineKeyboardButton(text="1024x1024", callback_index=1, callback_data="size_square"))
    builder.row(types.InlineKeyboardButton(text="HD Качество", callback_index=2, callback_data="quality_hd"))
    return builder.as_markup()
