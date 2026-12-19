# AI Document Intelligence System – Task 3

## PROJECT OVERVIEW

The AI Document Intelligence System is an AI-powered application developed using Python and Google's Gemini API.

It helps users analyse PDF documents by extracting text, generating summaries, and identifying important information in a structured JSON format.

## FEATURES

1. **PDF Document Processing:** Reads and extracts text from PDF documents.
2. **AI Summarization:** Generates clear summaries containing the main topic, important concepts, key points, and conclusions.
3. **Information Extraction:** Extracts document title, document type, main topic, important concepts, key points, important dates, and conclusion.
4. **Structured JSON Output:** Saves extracted information in JSON format.
5. **File Storage:** Saves the generated summary and extracted information in the output folder.

## TECHNOLOGIES USED

- Python
- Google Gemini API
- Google GenAI SDK
- PyPDF
- Python-dotenv
- JSON

## PROJECT STRUCTURE

```text
Megsyra-Task-3-Document-Intelligence/
│
├── backend/
│   ├── config.py
│   ├── document_processor.py
│   ├── information_extractor.py
│   ├── main.py
│   ├── summarizer.py
│   └── .env
│
├── documents/
│   └── Unit 5.pdf
│
├── output/
│   ├── summary.txt
│   └── extracted_information.json
│
├── .gitignore
├── README.md
└── requirements.txt
```

## WORKFLOW

1. Select a PDF document from the documents folder.
2. Extract text from all PDF pages using PyPDF.
3. Send the extracted text to Gemini for summarization.
4. Generate a structured summary.
5. Extract important information in JSON format.
6. Save the generated results in the output folder.

## HOW TO RUN

Install the required packages:

```bash
python -m pip install -r requirements.txt
```

Run the application from the project root folder:

```bash
python backend/main.py
```

Make sure the Gemini API key is configured in `backend/.env`.

## TESTING

The application was successfully tested using an educational PDF document containing 51 pages.

The system successfully:
- Extracted text from the PDF.
- Generated an AI-powered document summary.
- Extracted important information in structured JSON format.
- Saved the generated outputs as `summary.txt` and `extracted_information.json`.

## LEARNING OUTCOMES

- Learned how to process PDF documents using Python.
- Understood AI-based document summarization.
- Practised structured information extraction using Gemini.
- Learned how to generate and handle JSON data.
- Improved understanding of modular Python application development.

## ACKNOWLEDGEMENT

This project was developed as part of the Megsyra Solutions AI/ML and Generative AI Internship.