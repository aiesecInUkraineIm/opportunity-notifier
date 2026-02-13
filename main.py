import asyncio
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN
from handlers import all_handlers
from modules.db.op_cleaner import run_cleaner


bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

async def main():
    all_handlers(dp)
    asyncio.create_task(run_cleaner(hours=21, minutes=24))
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
