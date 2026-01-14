import os
import asyncio
from aiogram import Router, types, F
from services.gemini_service import gemini_service
from config.settings import config

from utils.text_cleaner import format_to_html, chunk_text

router = Router()
TMP_DIR = "tmp"

@router.message(F.text & ~F.text.startswith("/"))
async def handle_text_message(message: types.Message):
    user_id = message.from_user.id

    if config.BOT_MODE == "private" and user_id != config.ADMIN_ID:
        await message.answer("🔒 Bot sedang maintenance/private mode.")
        return

    user_text = message.text
    bot = message.bot

    if message.reply_to_message:
        reply = message.reply_to_message

        async def process_reply(file_type_obj, is_photo=False):
            await bot.send_chat_action(chat_id=message.chat.id, action="typing")

            if is_photo:
                file_obj = file_type_obj[-1]
                ext = "jpg"
                uniq = file_obj.file_unique_id
            else:
                file_obj = file_type_obj
                ext = file_obj.file_name.split('.')[-1] if '.' in file_obj.file_name else "doc"
                uniq = file_obj.file_unique_id

            file_id = file_obj.file_id
            file_name = f"reply_{uniq}.{ext}"
            file_path = os.path.join(TMP_DIR, f"{user_id}_{file_name}")

            try:
                file_info = await bot.get_file(file_id)
                await bot.download_file(file_info.file_path, file_path)

                response = await gemini_service.send_file_message(user_id, file_path, user_text)

                safe_response = format_to_html(response)
                chunks = chunk_text(safe_response)

                for chunk in chunks:
                    try:
                        await message.answer(chunk, parse_mode="HTML")
                    except Exception:

                        await message.answer(chunk)

                    await asyncio.sleep(0.3)

            finally:
                if os.path.exists(file_path):
                    os.remove(file_path)

        if reply.photo:
            await process_reply(reply.photo, is_photo=True)
            return
        elif reply.document:
            await process_reply(reply.document, is_photo=False)
            return

    await bot.send_chat_action(chat_id=message.chat.id, action="typing")

    response = await gemini_service.send_text_message(user_id, user_text)

    safe_response = format_to_html(response)
    chunks = chunk_text(safe_response)

    for chunk in chunks:
        try:
            await message.answer(chunk, parse_mode="HTML")
        except Exception:
            await message.answer(chunk)
        await asyncio.sleep(0.3)