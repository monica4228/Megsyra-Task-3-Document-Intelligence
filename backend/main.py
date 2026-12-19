
from pathlib import Path

from document_processor import extract_text_from_pdf
from summarizer import summarize_document
from information_extractor import extract_important_information


# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent

DOCUMENTS_DIR = BASE_DIR / "documents"
OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def main():

    print("\n===== AI DOCUMENT INTELLIGENCE SYSTEM =====")

    pdf_files = list(DOCUMENTS_DIR.glob("*.pdf"))

    if not pdf_files:
        print("No PDF documents found in the documents folder.")
        return

    print("\nAvailable PDF documents:")

    for index, pdf in enumerate(pdf_files, start=1):
        print(f"{index}. {pdf.name}")

    try:
        choice = int(input("\nSelect a PDF number: "))

        if choice < 1 or choice > len(pdf_files):
            print("Invalid selection.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    selected_pdf = pdf_files[choice - 1]

    print(f"\nSelected document: {selected_pdf.name}")

    try:

        # Step 1: Extract document text
        print("\nStep 1: Extracting document text...")

        document_text = extract_text_from_pdf(selected_pdf)

        # Step 2: Generate summary
        print("\nStep 2: Generating AI summary...")

        summary = summarize_document(document_text)

        print("\n===== DOCUMENT SUMMARY =====")
        print(summary)

        # Step 3: Extract important information
        print("\nStep 3: Extracting important information...")

        information = extract_important_information(document_text)

        print("\n===== IMPORTANT INFORMATION =====")
        print(information)

        # Step 4: Save results
        summary_file = OUTPUT_DIR / "summary.txt"
        information_file = OUTPUT_DIR / "extracted_information.json"

        summary_file.write_text(summary, encoding="utf-8")

        import json

        with open(information_file, "w", encoding="utf-8") as file:
            json.dump(information, file, indent=4, ensure_ascii=False)

        print("\nResults saved successfully!")
        print("Summary:", summary_file)
        print("Extracted information:", information_file)

    except Exception as error:

        print("\nAn error occurred:", error)


if __name__ == "__main__":
    main()
