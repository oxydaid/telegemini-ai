from google import genai
from google.genai import types
from config.settings import config
import asyncio

class GeminiService:
    def __init__(self):

        self.client = genai.Client(api_key=config.GEMINI_API_KEY)
        self.model_name = "gemini-flash-latest"
        self.chat_sessions = {}

    def switch_model(self, model_type="flash"):
        """
        Ganti model antara Flash (Cepat) dan Lite (Lebih Hemat).
        """
        if model_type == "pro":
            self.model_name = "gemini-flash-latest"
        else:
            self.model_name = "gemini-flash-lite-latest"
        
        # Reset sesi chat agar menggunakan model baru
        self.chat_sessions = {}
        return self.model_name

    def _get_chat_session(self, user_id):
        if user_id not in self.chat_sessions:
            self.chat_sessions[user_id] = self.client.aio.chats.create(
                model=self.model_name
            )
        return self.chat_sessions[user_id]

    async def send_text_message(self, user_id, text):
        try:
            chat = self._get_chat_session(user_id)
            response = await chat.send_message(text)
            return response.text
        except Exception as e:
            return f"Error Gemini: {str(e)}"

    async def send_file_message(self, user_id, file_path, caption=None):
        try:
            chat = self._get_chat_session(user_id)

            print(f"Sedang mengupload file: {file_path}...")

            file_upload = await self.client.aio.files.upload(
                file=file_path, 
                config={'display_name': f"User File {user_id}"}
            )

            while file_upload.state.name == "PROCESSING":
                await asyncio.sleep(1)
                file_upload = await self.client.aio.files.get(name=file_upload.name)

            if file_upload.state.name == "FAILED":
                return "Gagal memproses file di server Google."

            prompt_text = caption if caption else "Analisa dokumen/gambar ini."

            response = await chat.send_message([file_upload, prompt_text])

            return response.text

        except Exception as e:

            print(f"Full Error: {e}")
            return f"Error File Processing: {str(e)}"

    def clear_memory(self, user_id):
        if user_id in self.chat_sessions:
            del self.chat_sessions[user_id]
            return True
        return False

gemini_service = GeminiService()