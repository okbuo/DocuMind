import pytesseract
from PIL import Image
import pdfplumber

def perform_ocr(path: str) -> str:
    if path.lower().endswith(".pdf"):
        text = ""
        with pdfplumber.open(path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text() or ""
                text += page_text + "\n"
        if text.strip() == "":
            image = Image.open(path)
            text = pytesseract.image_to_string(image)
        return text
    image = Image.open(path)
    return pytesseract.image_to_string(image)

