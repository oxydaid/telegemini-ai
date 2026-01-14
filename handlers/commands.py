from aiogram import Router, types
from aiogram.filters import Command
from services.gemini_service import gemini_service
from config.settings import config

router = Router()

def is_admin(user_id):
    return user_id == config.ADMIN_ID

@router.message(Command("start"))
async def cmd_start(message: types.Message):

    if config.BOT_MODE == "private" and not is_admin(message.from_user.id):
        await message.answer("🔒 Maaf, bot ini sedang dalam mode **PRIVATE**.\nHanya admin yang bisa menggunakannya.")
        return

    text = (
        "🤖 **Halo! Saya Asisten AI Gemini.**\n\n"
        "Fitur:\n"
        "• Chat & Tanya Jawab\n"
        "• Analisa Dokumen (PDF, TXT, DOCX)\n"
        "• Analisa Foto/Gambar\n"
        "• Support Voice Note (Segera)\n\n"
        "Ketik /help untuk lihat perintah lain."
    )
    await message.answer(text, parse_mode="Markdown")

@router.message(Command("credits"))
async def cmd_credits(message: types.Message):
    text = (
        "👨‍💻 **CREDITS & DEVELOPER**\n\n"
        "Bot ini dibuat dan dikembangkan oleh:\n"
        "🌟 **Aghata - Oxyda** 🌟\n\n"
        "Ditenagai oleh:\n"
        "• Python & Aiogram\n"
        "• Google Gemini AI\n"
        "• Kopi & Begadang ☕️"
    )
    await message.answer(text, parse_mode="Markdown")

@router.message(Command("private"))
async def cmd_private(message: types.Message):

    if not is_admin(message.from_user.id):
        await message.answer("❌ Kamu bukan Admin!")
        return

    config.BOT_MODE = "private"
    await message.answer("🔒 **Mode PRIVATE Aktif.**\nHanya Admin yang bisa menggunakan bot ini sekarang.")

@router.message(Command("public"))
async def cmd_public(message: types.Message):
    if not is_admin(message.from_user.id):
        await message.answer("❌ Kamu bukan Admin!")
        return

    config.BOT_MODE = "public"
    await message.answer("🌍 **Mode PUBLIC Aktif.**\nSemua orang bisa menggunakan bot ini sekarang.")

@router.message(Command("model"))
async def cmd_model(message: types.Message):

    if config.BOT_MODE == "private" and not is_admin(message.from_user.id):
        return

    current_model = gemini_service.model_name

    if "flash" in current_model:
        new_model = gemini_service.switch_model("lite")
        text = "🧠 **Mode Diganti ke: GEMINI FLASH LITE**\nLebih hemat token, lebih cepat, cocok untuk user gratisan."
    else:
        new_model = gemini_service.switch_model("flash")
        text = "⚡ **Mode Diganti ke: GEMINI FLASH**\nRespon super cepat dan hemat token."

    await message.answer(text, parse_mode="Markdown")

@router.message(Command("reset"))
async def cmd_reset(message: types.Message):
    gemini_service.clear_memory(message.from_user.id)
    await message.answer("🧹 Memori percakapan telah dihapus. Mulai topik baru!")

@router.message(Command("help"))
async def cmd_help(message: types.Message):
    text = (
        "**Daftar Perintah:**\n"
        "/start - Mulai bot\n"
        "/reset - Hapus ingatan chat bot\n"
        "/model - Ganti otak (Flash ↔ Pro)\n"
        "/credits - Info developer\n"
        "\n**Admin Only:**\n"
        "/public - Buka akses untuk umum\n"
        "/private - Kunci akses (Hanya Admin)"
    )
    await message.answer(text, parse_mode="Markdown")