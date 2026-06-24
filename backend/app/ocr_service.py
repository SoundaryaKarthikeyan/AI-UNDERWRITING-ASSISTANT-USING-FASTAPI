import pytesseract

from pdf2image import convert_from_path

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Users\DELL\AppData\Local\Programs\Tesseract-OCR\tesseract.exe"
)

def extract_text_from_scanned_pdf(
    pdf_path
):

    pages = convert_from_path(
        pdf_path,
        poppler_path=r"C:\poppler\poppler-26.02.0\Library\bin"
    )

    text = ""

    for page in pages:

        page_text = pytesseract.image_to_string(
            page
        )

        text += page_text

    return text