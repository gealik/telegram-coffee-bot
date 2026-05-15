import asyncio
import aiohttp
import json
from config import YANDEX_API_KEY, YANDEX_FOLDER_ID, MAX_HISTORY

SYSTEM_PROMPT = """Ты - вежливый ассистент кофейни "Академия Кофе". 
Отвечай кратко и дружелюбно.

МЕНЮ:
☕ Эспрессо 150 руб, Американо 180 руб, Капучино 220 руб, Латте 240 руб, Раф 260 руб
🥛 Растительное молоко +50 руб (соевое, овсяное, миндальное, кокосовое)
🍰 Круассан 120 руб, Маффин 100 руб, Чизкейк 180 руб, Брауни 200 руб
📍 Адрес: Петрозаводск, ул. Ленина 10
🕐 Режим работы: 09:00-21:00"""

async def get_ai_response(messages_history: list, user_message: str) -> str:
    try:
        context = ""
        for msg in messages_history[-5:]:
            if msg["role"] == "user":
                context += f"Пользователь: {msg['content']}\n"
            else:
                context += f"Ассистент: {msg['content']}\n"
        
        full_text = f"{SYSTEM_PROMPT}\n\nИстория:\n{context}\nПользователь: {user_message}\nАссистент:"
        
        url = "https://llm.api.cloud.yandex.net/foundationModels/v1/completion"
        headers = {"Authorization": f"Api-Key {YANDEX_API_KEY}", "Content-Type": "application/json"}
        data = {
            "modelUri": f"gpt://{YANDEX_FOLDER_ID}/yandexgpt-lite",
            "completionOptions": {"stream": False, "temperature": 0.7, "maxTokens": 800},
            "messages": [{"role": "system", "text": SYSTEM_PROMPT}, {"role": "user", "text": full_text}]
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=headers, json=data, timeout=15) as response:
                if response.status == 200:
                    result = await response.json()
                    return result["result"]["alternatives"][0]["message"]["text"]
                else:
                    return "⚠️ Сервис ИИ временно недоступен. Попробуйте позже."
    except Exception as e:
        print(f"[AI Error] {e}")
        return "❌ Произошла ошибка. Попробуйте ещё раз."
