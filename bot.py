import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.client.bot import DefaultBotProperties
from config import BOT_TOKEN
from database import init_db
from handlers import router

# Настройка прокси (используйте любой работающий прокси)
# Примеры прокси (можно найти бесплатные или использовать свой VPN):
PROXY_URL = "socks5://127.0.0.1:1080"  # если у вас есть VPN с SOCKS5
# ИЛИ для HTTP прокси:
# PROXY_URL = "http://ваш_прокси:порт"

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

async def main():
    logger.info("Запуск бота...")
    await init_db()
    logger.info("База данных готова")
    
    # Создаём сессию с прокси (если прокси не нужен - закомментируйте)
    # session = AiohttpSession(proxy=PROXY_URL)
    # bot = Bot(token=BOT_TOKEN, session=session, default=DefaultBotProperties())
    
    # Временное решение - без прокси, но с увеличенным таймаутом
    session = AiohttpSession(timeout=60)
    bot = Bot(token=BOT_TOKEN, session=session, default=DefaultBotProperties())
    
    dp = Dispatcher()
    dp.include_router(router)
    logger.info("Бот запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
