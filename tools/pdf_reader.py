import fitz
import pytesseract
from PIL import Image
import io

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text(pdf_path):

    doc = fitz.open(pdf_path)

    full_text = ""

    for page_num in range(len(doc)):

        page = doc[page_num]

        text = page.get_text()

        if text.strip():
            full_text += text

        else:
            pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))

            img_bytes = pix.tobytes("png")

            image = Image.open(io.BytesIO(img_bytes))

            ocr_text = pytesseract.image_to_string(image)

            full_text += ocr_text

    return full_text