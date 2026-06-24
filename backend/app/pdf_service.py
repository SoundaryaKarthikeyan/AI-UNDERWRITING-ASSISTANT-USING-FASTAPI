import fitz

from app.ocr_service import (
    extract_text_from_scanned_pdf
)


def extract_text(
    pdf_path
):

    text = ""

    document = fitz.open(
        pdf_path
    )

    for page in document:

        text += page.get_text()

    document.close()

    if len(text.strip()) < 50:

        print(
            "OCR fallback activated"
        )

        text = extract_text_from_scanned_pdf(
            pdf_path
        )

    return text