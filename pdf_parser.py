import io
from pypdf import PdfReader


def extract_text_from_pdf(uploaded_file) -> str:
    """Extract text from an uploaded PDF file."""
    data = uploaded_file.read()
    reader = PdfReader(io.BytesIO(data))

    pages = []
    for page in reader.pages:
        text = page.extract_text() or ""
        pages.append(text)

    result = "\n".join(pages).strip()

    if not result:
        raise ValueError(
            "No selectable text was found. If this is a scanned/image PDF, "
            "use an OCR-enabled PDF first."
        )

    return result
