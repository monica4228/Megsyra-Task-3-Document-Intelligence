
from pathlib import Path
from pypdf import PdfReader


def extract_text_from_pdf(pdf_path):

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError("PDF file not found.")

    reader = PdfReader(pdf_path)

    extracted_text = ""

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text()

        if text:
            extracted_text += text + "\n"

        print(f"Processed page {page_number}")

    if not extracted_text.strip():
        raise ValueError("No readable text found in this PDF.")

    print("\nPDF text extraction completed!")

    return extracted_text
