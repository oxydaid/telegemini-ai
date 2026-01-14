import asyncio
import logging
import sys
from aiogram import Bot, Dispatcher
from config.settings import config

# Import handlers
from handlers import commands, messages, documents

async def main():
    # 1. Setup Logging
    # Agar kita tahu apa yang terjadi di console (terutama error)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
        stream=sys.stdout
    )
    logger = logging.getLogger(__name__)
    logger.info("Starting Bot...")

    # 2. Inisialisasi Bot & Dispatcher
    bot = Bot(token=config.BOT_TOKEN)
    dp = Dispatcher()

    # 3. Registrasi Router (Urutan itu PENTING!)
    # Command harus dicek duluan, baru file, baru text message biasa.
    dp.include_router(commands.router)   # Handle /start, /reset
    dp.include_router(documents.router)  # Handle upload file
    dp.include_router(messages.router)   # Handle chat biasa

    # 4. Hapus webhook lama (jika ada) dan mulai polling
    await bot.delete_webhook(drop_pending_updates=True)
    logger.info("Bot is running...")
    
    try:
        await dp.start_polling(bot)
    except Exception as e:
        logger.error(f"Error occurred: {e}")
    finally:
        await bot.session.close()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot stopped by user")