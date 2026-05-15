import os

BOT_TOKEN = os.getenv("BOT_TOKEN")
YANDEX_API_KEY = os.getenv("YANDEX_API_KEY")
YANDEX_FOLDER_ID = os.getenv("YANDEX_FOLDER_ID")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не найден в переменных окружения!")
if not YANDEX_API_KEY:
    raise ValueError("YANDEX_API_KEY не найден в переменных окружения!")
if not YANDEX_FOLDER_ID:
    raise ValueError("YANDEX_FOLDER_ID не найден в переменных окружения!")

MAX_HISTORY = 10
MAX_TOKENS = 800
TEMPERATURE = 0.7
TIMEOUT = 15
