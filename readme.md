

# 🤖 Telegram Gemini AI Bot

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)
![Aiogram](https://img.shields.io/badge/Aiogram-3.x-blueviolet?style=for-the-badge&logo=telegram)
![Gemini](https://img.shields.io/badge/Gemini-1.5-orange?style=for-the-badge&logo=google)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker)

Bot Telegram canggih yang ditenagai oleh **Google Gemini 1.5 AI**. Bot ini tidak hanya dapat memproses teks, tetapi juga memiliki kemampuan **Multimodal** untuk menganalisa gambar, membaca dokumen PDF, dan file kode secara real-time.

Dibangun dengan arsitektur yang bersih (*Clean Architecture*) menggunakan **Python**, **Aiogram**, dan **Google Gen AI SDK v1.0**.

---

## ✨ Fitur Unggulan

* 🧠 **Smart Memory:** Bot mengingat konteks percakapan sebelumnya (Multi-turn conversation).
* 👁️ **Vision & Analysis:** Kirim gambar atau foto, bot bisa menjelaskan isinya.
* 📄 **Document Reading:** Upload PDF, TXT, CSV, atau file kode (PY, PHP, HTML), bot akan membaca dan merangkumnya.
* ⚡ **Dual Model Switch:** Ganti otak bot sesuka hati:
    * **Flash:** Respon super cepat & hemat kuota.
    * **Pro:** Analisa mendalam & lebih pintar.
* 🛡️ **Access Control:** Mode **Public** (semua orang bisa pakai) atau **Private** (hanya Admin).
* 🔄 **Long Message Handling:** Otomatis memecah jawaban panjang menjadi beberapa pesan (Chunking) agar tidak error di Telegram.
* 🐳 **Docker Ready:** Siap di-deploy ke VPS dengan satu perintah.

---

## 🛠️ Tech Stack

* **Language:** Python 3.10+
* **Framework:** Aiogram 3.x (Asynchronous)
* **AI Engine:** Google Gemini 1.5 (via `google-genai` SDK)
* **Environment:** Docker & Docker Compose

---

## 📂 Struktur Project

```text
telegram-gemini-bot/
├── config/
│   ├── settings.py       # Loader konfigurasi .env
│   └── prompt.py         # (Opsional) System instruction
├── handlers/
│   ├── commands.py       # Handle /start, /help, /model, dll
│   ├── messages.py       # Handle chat teks & reply
│   └── documents.py      # Handle upload file & foto
├── services/
│   └── gemini_service.py # Logic komunikasi ke Google API
├── utils/
│   └── text_cleaner.py   # Formatter HTML & Chunking pesan
├── .env                  # File rahasia (Token & API Key)
├── main.py               # Entry point
├── requirements.txt      # Dependency list
└── Dockerfile            # Konfigurasi Container
```

---

## 🚀 Cara Instalasi (Local)

1. **Clone Repository**
```bash
git clone [https://github.com/username/repo-name.git](https://github.com/username/repo-name.git)
cd repo-name
```


2. **Buat Virtual Environment**
```bash
python -m venv venv

# Windows
.\venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```


3. **Install Dependencies**
```bash
pip install -r requirements.txt
```


4. **Konfigurasi .env**
Duplikasi file `.env.example` (jika ada) atau buat file `.env` baru:
```ini
BOT_TOKEN=123456:ABC-Def...
GEMINI_API_KEY=AIzaSyD...
ADMIN_ID=123456789
```


5. **Jalankan Bot**
```bash
python main.py
```

---

## 🐳 Cara Deploy (Docker)

Sangat disarankan untuk penggunaan di VPS (Production).

1. **Build Image**
```bash
docker build -t gemini-bot .

```


2. **Jalankan Container**
```bash
docker run -d \
  --name my-bot \
  --restart unless-stopped \
  --env-file .env \
  gemini-bot

```


---

## 🎮 Daftar Perintah (Commands)

| Command | Deskripsi | Akses |
| --- | --- | --- |
| `/start` | Memulai bot & cek status | Semua |
| `/help` | Melihat daftar bantuan | Semua |
| `/reset` | Menghapus ingatan chat (New Topic) | Semua |
| `/model` | Ganti model (Flash ↔ Pro) | Admin/Semua |
| `/credits` | Info Developer | Semua |
| `/private` | Kunci bot (Maintenance Mode) | **Admin** |
| `/public` | Buka akses bot untuk umum | **Admin** |

---

## 📝 Catatan Penting

* **Limit Telegram:** Bot otomatis memecah pesan jika lebih dari 4096 karakter.
* **Limit File:** Ukuran file maksimal dibatasi **20MB** untuk menjaga kinerja server.
* **Supported Files:** PDF, TXT, HTML, CSS, PY, PHP, JS, CSV, Markdown.

---

## 👨‍💻 Credits

Dikembangkan ☕ oleh **Oxyda / Aghata**.

