import re
from pypdf import PdfReader
def extract_pdf_text(file_or_path):
    reader=PdfReader(file_or_path)
    pages=[]
    for n,page in enumerate(reader.pages,1):
        raw=page.extract_text() or ""
        # Basic whitespace cleanup; layout/table reconstruction and header/footer removal need review.
        lines=[re.sub(r"\s+"," ",x).strip() for x in raw.splitlines()]
        lines=[x for x in lines if x]
        pages.append(f"[PAGE {n}]\n"+"\n".join(lines))
    return "\n\n".join(pages)
