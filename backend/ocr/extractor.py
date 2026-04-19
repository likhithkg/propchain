import fitz  # PyMuPDF
import pytesseract
import cv2
import numpy as np
from PIL import Image
import re
import os

# ✅ Set Tesseract path (Windows)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


class OCRExtractor:

    def extract(self, file_path):
        ext = os.path.splitext(file_path)[1].lower()

        if ext == ".pdf":
            return self.extract_from_pdf(file_path)
        elif ext in [".png", ".jpg", ".jpeg"]:
            return self.extract_from_image(file_path)
        else:
            raise ValueError("Unsupported file type")

    # ---------------- PDF ----------------
    def extract_from_pdf(self, file_path):
        text = ""

        try:
            doc = fitz.open(file_path)

            for page in doc:
                text += page.get_text()

            doc.close()

            # fallback if empty
            if len(text.strip()) < 20:
                print("⚠️ PDF text empty → using OCR fallback...")
                text = self.ocr_pdf(file_path)

        except Exception as e:
            print("⚠️ PDF read failed → using OCR fallback...", e)
            text = self.ocr_pdf(file_path)

        return text

    def ocr_pdf(self, file_path):
        doc = fitz.open(file_path)
        full_text = ""

        for page in doc:
            pix = page.get_pixmap()
            img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)

            full_text += self.process_image(img)

        doc.close()
        return full_text

    # ---------------- IMAGE ----------------
    def extract_from_image(self, file_path):
        img = Image.open(file_path)
        return self.process_image(img)

    def process_image(self, img):
        img_np = np.array(img)

        gray = cv2.cvtColor(img_np, cv2.COLOR_BGR2GRAY)
        thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)[1]

        text = pytesseract.image_to_string(thresh)
        return text

    # ---------------- PARSER ----------------
    def parse_fields(self, text):
        data = {}

        owner = re.findall(r"Owner\s*:\s*(.*)", text)
        data["owner"] = owner[0].strip() if owner else None

        survey = re.findall(r"Survey\s*No\s*:\s*([\d/]+)", text)
        data["survey_number"] = survey[0] if survey else None

        area = re.findall(r"Area\s*:\s*(\d+)", text)
        data["area"] = int(area[0]) if area else None

        value = re.findall(r"Value\s*:\s*(\d+)", text)
        data["property_value"] = int(value[0]) if value else None

        return data


# ---------------- TEST ----------------
if __name__ == "__main__":
    extractor = OCRExtractor()

    # 🔥 Use image for now (stable)
    file_path = "sample.png"

    text = extractor.extract(file_path)
    parsed = extractor.parse_fields(text)

    print("\n📄 Extracted Text:\n")
    print(text)

    print("\n📊 Parsed Data:\n")
    print(parsed)