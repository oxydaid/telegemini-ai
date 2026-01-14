import os
import asyncio
from aiogram import Router, types, F
from services.gemini_service import gemini_service
from config.settings import config

from utils.text_cleaner import format_to_html, chunk_text

router = Router()

TMP_DIR = "tmp"
if not os.path.exists(TMP_DIR):
    os.makedirs(TMP_DIR)

async def download_and_process(message: types.Message, file_id: str, file_name: str, caption: str):
    user_id = message.from_user.id

    processing_msg = await message.answer("sedang mengunduh dan menganalisa media...")
    await message.bot.send_chat_action(chat_id=message.chat.id, action="upload_document")

    file_path = os.path.join(TMP_DIR, f"{user_id}_{file_name}")

    try:
        bot = message.bot
        file_info = await bot.get_file(file_id)
        await bot.download_file(file_info.file_path, file_path)

        final_caption = caption if caption else "Jelaskan secara detail mengenai file/gambar ini."

        response = await gemini_service.send_file_message(user_id, file_path, final_caption)

        safe_response = format_to_html(response)
        chunks = chunk_text(safe_response)

        await processing_msg.delete()

        for chunk in chunks:
            try:
                await message.answer(chunk, parse_mode="HTML")
            except Exception:
                await message.answer(chunk)

            await asyncio.sleep(0.3)

    except Exception as e:
        await processing_msg.edit_text(f"Terjadi kesalahan: {str(e)}")

    finally:
        if os.path.exists(file_path):
            os.remove(file_path)

@router.message(F.document)
async def handle_document(message: types.Message):

    if config.BOT_MODE == "private" and message.from_user.id != config.ADMIN_ID:
        await message.answer("🔒 Bot sedang maintenance/private mode.")
        return
    
    if message.document.file_size > 20 * 1024 * 1024:
        await message.answer("Maaf, ukuran file maksimal 20MB.")
        return

    await download_and_process(
        message=message,
        file_id=message.document.file_id,
        file_name=message.document.file_name,
        caption=message.caption
    )

@router.message(F.photo)
async def handle_photo(message: types.Message):
    if config.BOT_MODE == "private" and message.from_user.id != config.ADMIN_ID:
        await message.answer("🔒 Bot sedang maintenance/private mode.")
        return
    
    photo = message.photo[-1]

    if photo.file_size > 20 * 1024 * 1024:
        await message.answer("Maaf, ukuran gambar terlalu besar.")
        return

    fake_name = f"img_{photo.file_unique_id}.jpg"

    await download_and_process(
        message=message,
        file_id=photo.file_id,
        file_name=fake_name,
        caption=message.caption
    )