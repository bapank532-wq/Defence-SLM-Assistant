
import re
from pypdf import PdfReader


def extract_pdf_text(file_or_path):
    reader = PdfReader(file_or_path)
    pages = []

    for page_num, page in enumerate(reader.pages, start=1):
        raw = page.extract_text() or ""

        # Normalize common UTF-8 mojibake patterns
        raw = raw.replace("â€˜", "‘")
        raw = raw.replace("â€™", "’")
        raw = raw.replace("â€œ", "“")
        raw = raw.replace("â€\u009d", "”")
        raw = raw.replace("â€“", "–")
        raw = raw.replace("â€”", "—")

        # Remove null characters and control characters
        raw = raw.replace("\x00", "")
        raw = re.sub(r"[\x01-\x08\x0b\x0c\x0e-\x1f]", "", raw)

        # Preserve paragraph breaks; join wrapped lines
        paragraphs = re.split(r"\n\s*\n", raw)

        cleaned = []
        for paragraph in paragraphs:
            lines = [
                re.sub(r"\s+", " ", line).strip()
                for line in paragraph.splitlines()
            ]
            lines = [line for line in lines if line]

            if lines:
                cleaned.append(" ".join(lines))

        page_text = "\n\n".join(cleaned)
        pages.append(f"===== PDF PAGE {page_num} =====\n{page_text}")

    return "\n\n".join(pages)
