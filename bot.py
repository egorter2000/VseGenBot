import asyncio
import logging
import sys
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties

import config
from handlers import start, text_ai

# Настройка логирования
logging.basicConfig(level=logging.INFO, stream=sys.stdout)

async def main() -> None:
    # Инициализация бота
    if not config.TELEGRAM_BOT_TOKEN:
        logging.error("❌ TELEGRAM_BOT_TOKEN не задан!")
        return
        
    bot = Bot(
        token=config.TELEGRAM_BOT_TOKEN, 
        default=DefaultBotProperties(parse_mode=ParseMode.MARKDOWN)
    )
    
    # Инициализация диспетчера
    dp = Dispatcher()
    
    # Подключение обработчиков (handlers)
    dp.include_router(start.router)
    dp.include_router(text_ai.router)
    
    # Запуск бота (Polling)
    logging.info("🚀 Бот запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
