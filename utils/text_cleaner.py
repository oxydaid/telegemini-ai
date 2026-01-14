import re
import html

def format_to_html(text):
    """
    Mengubah Markdown Gemini menjadi HTML yang valid untuk Telegram.
    Telegram HTML supports: <b>, <i>, <code>, <pre>, <s>, <u>, <a href>
    """

    parts = re.split(r"(```.*?```)", text, flags=re.DOTALL)

    final_text = ""

    for part in parts:

        if part.startswith("```") and part.endswith("```"):

            content = part.strip("`")

            first_line_break = content.find("\n")
            if first_line_break > -1:

# Opsional: Telegram tidak highlight syntax via API

                code_content = content[first_line_break+1:]
            else:
                code_content = content

            code_content = html.escape(code_content)
            final_text += f"<pre><code>{code_content}</code></pre>"

        else:

            part = html.escape(part)

# Judul) menjadi Bold (<b>Judul</b>)

# (1-6) lalu spasi

            part = re.sub(r'^\#{1,6}\s+(.*?)$', r'<b>\1</b>', part, flags=re.MULTILINE)

            part = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', part)

            part = re.sub(r'(?<!\w)_(.*?)_(?!\w)', r'<i>\1</i>', part)

            part = re.sub(r'^\*\s+', r'• ', part, flags=re.MULTILINE)

            part = re.sub(r'^\-\s+', r'• ', part, flags=re.MULTILINE)

            part = re.sub(r'^(\d+\.)\s+', r'\1 ', part, flags=re.MULTILINE)

            final_text += part

    return final_text

def chunk_text(text, limit=4000):
    """
    Memecah teks panjang menjadi list potongan-potongan kecil (max 4000 char).
    Menggunakan limit 4000 (bukan 4096) untuk memberikan buffer aman bagi tag HTML.
    """
    if len(text) <= limit:
        return [text]

    chunks = []
    current_chunk = ""

    lines = text.split("\n")

    for line in lines:

        if len(current_chunk) + len(line) + 1 > limit:

            chunks.append(current_chunk)
            current_chunk = line + "\n"
        else:

            current_chunk += line + "\n"

    if current_chunk:
        chunks.append(current_chunk)

    return chunks