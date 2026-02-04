import asyncio
from aiogram import Bot, Dispatcher
from apscheduler.schedulers.asyncio import AsyncIOScheduler

from config import BOT_TOKEN
from database import init_db
from scheduler import send_morning_notifications

# Импорты с отладкой
print(">>> Импортируем роутеры...")

from bot.handlers import router
print(">>> handlers.router OK")

from bot.settings_handlers import router as settings_router
print(">>> settings_handlers.router OK")


async def main():
    await init_db()
    
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    
    # ВАЖНО: settings_router ПЕРВЫМ!
    dp.include_router(settings_router)
    print(">>> settings_router подключён")
    
    dp.include_router(router)
    print(">>> router подключён")
    
    scheduler = AsyncIOScheduler(timezone="Europe/Moscow")
    scheduler.add_job(
        send_morning_notifications,
        "cron",
        minute=0,
        args=[bot]
    )
    scheduler.start()
    
    print("✅ Бот запущен!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())