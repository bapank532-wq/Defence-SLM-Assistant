import re
from pypdf import PdfReader


def extract_pdf_text(file_or_path, start_page=None, end_page=None):
    reader = PdfReader(file_or_path)

    total_pages = len(reader.pages)
    start = 1 if start_page is None else start_page
    end = total_pages if end_page is None else end_page

    if start < 1 or end > total_pages or start > end:
        raise ValueError(
            f"Invalid page range: {start}-{end}. "
            f"PDF contains {total_pages} pages."
        )

    pages = []

    for page_num in range(start, end + 1):
        page = reader.pages[page_num - 1]
        raw = page.extract_text() or ""

        # Normalize common UTF-8 mojibake patterns
        replacements = {
            "Ã¢â‚¬Ëœ": "‘",
            "Ã¢â‚¬â„¢": "’",
            "Ã¢â‚¬Å“": "“",
            "Ã¢â‚¬\u009d": "”",
            "â€˜": "‘",
            "â€™": "’",
            "â€œ": "“",
            "â€\u009d": "”",
            "â€“": "–",
            "â€”": "—",
        }

        for old, new in replacements.items():
            raw = raw.replace(old, new)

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
