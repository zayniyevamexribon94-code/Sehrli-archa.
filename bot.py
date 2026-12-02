import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart

TOKEN = os.getenv("BOT_TOKEN", "SIZNING_BOT_TOKENINGIZ")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start_cmd(message: types.Message):
    await message.answer("🎄 Assalomu alaykum! Mexribonning sehrli Yangi yil o'yiniga xush kelibsiz! Tilagingizni yozing ✨")

@dp.message()
async def wish_handler(message: types.Message):
    await message.answer(f"🎁 «{message.text}» tilagingiz Sehrli archaga ilindi! Yangi yilda albatta amalga oshsin!")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
