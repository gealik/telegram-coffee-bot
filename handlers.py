from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.enums import ParseMode
from database import save_message, get_history, clear_history
from ai_client import get_ai_response
from config import MAX_HISTORY

router = Router()

@router.message(Command("start"))
async def cmd_start(message: Message):
    await clear_history(message.from_user.id)
    await message.answer(
        "☕ Добро пожаловать в *«Академия Кофе»*!\n\n"
        "Я — виртуальный ассистент на базе *YandexGPT* (российский ИИ).\n\n"
        "📋 *Команды:*\n"
        "/menu — посмотреть меню\n"
        "/new — очистить историю\n"
        "/help — помощь\n\n"
        "Просто напишите свой вопрос — я отвечу!",
        parse_mode=ParseMode.MARKDOWN
    )

@router.message(Command("menu"))
async def cmd_menu(message: Message):
    menu_text = (
        "☕ *Меню*\n\n"
        "• Эспрессо — 150 ₽\n• Американо — 180 ₽\n• Капучино — 220 ₽\n"
        "• Латте — 240 ₽\n• Раф — 260 ₽\n\n"
        "🥛 *Растительное молоко* +50 ₽\n\n"
        "🍰 *Десерты:*\n• Круассан — 120 ₽\n• Маффин — 100 ₽\n"
        "• Чизкейк — 180 ₽\n• Безглютеновый брауни — 200 ₽\n\n"
        "📍 ул. Ленина, 10 | 🕐 09:00 – 21:00"
    )
    await message.answer(menu_text, parse_mode=ParseMode.MARKDOWN)

@router.message(Command("new"))
async def cmd_new(message: Message):
    await clear_history(message.from_user.id)
    await message.answer("🧹 История диалога очищена!")

@router.message(Command("help"))
async def cmd_help(message: Message):
    help_text = (
        "🆘 *Помощь*\n\n"
        "Я — ИИ-ассистент на базе *YandexGPT*\n\n"
        "✅ Отвечаю на вопросы о меню и ценах\n"
        "✅ Помню контекст диалога\n\n"
        "/start — приветствие\n/menu — меню\n/new — очистить историю\n/help — справка"
    )
    await message.answer(help_text, parse_mode=ParseMode.MARKDOWN)

@router.message(F.text)
async def handle_message(message: Message):
    user_id = message.from_user.id
    user_text = message.text.strip()
    if not user_text:
        return
    await message.bot.send_chat_action(user_id, action="typing")
    await save_message(user_id, "user", user_text)
    history = await get_history(user_id, MAX_HISTORY)
    if history and history[-1]["role"] == "user" and history[-1]["content"] == user_text:
        history = history[:-1]
    ai_response = await get_ai_response(history, user_text)
    await save_message(user_id, "assistant", ai_response)
    await message.answer(ai_response)
