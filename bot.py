import os
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from aiogram import Router

TOKEN = os.getenv("BOT_TOKEN")
WEBAPP_URL = os.getenv("WEBAPP_URL")
if not TOKEN or not WEBAPP_URL:
    raise RuntimeError("BOT_TOKEN va WEBAPP_URL muhit o‘zgaruvchilarini kiriting.")

bot = Bot(TOKEN)
dp = Dispatcher()
router = Router()

@router.message(CommandStart())
async def start(message: Message):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[[
        InlineKeyboardButton(text="🎄 O‘yinni boshlash", web_app=WebAppInfo(url=WEBAPP_URL))
    ]])
    await message.answer(
        "Assalomu alaykum! 🎄\\n\\n"
        "«Bilimli archa» o‘yinida 20 ta test savoliga javob bering. "
        "Har bir to‘g‘ri javob uchun archangizga bitta o‘yinchoq ilinadi. "
        "Tayyor bo‘lsangiz, boshlang!",
        reply_markup=keyboard
    )

async def main():
    dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
