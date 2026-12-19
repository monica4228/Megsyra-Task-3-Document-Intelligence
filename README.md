# AI Document Intelligence System – Task 3

## Project Overview

The AI Document Intelligence System is an AI-powered application developed using Python and Google's Gemini API.

It automatically processes PDF documents, extracts their text, generates summaries, and identifies important information in structured JSON format.

## Features

1. **PDF Text Extraction:** Reads PDF documents and extracts text from all pages.
2. **AI Summarization:** Generates simple and organised summaries.
3. **Information Extraction:** Identifies document titles, topics, important concepts, key points, dates, and conclusions.
4. **Structured JSON Output:** Stores extracted information in JSON format.
5. **Result Storage:** Saves summaries and extracted information locally.

## Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK
- PyPDF
- Python-dotenv
- JSON

## Project Structure

```text
Megsyra-Task-3-Document-Intelligence/
├── backend/
│   ├── config.py
│   ├── document_processor.py
│   ├── information_extractor.py
│   ├── summarizer.py
│   └── main.py
├── documents/
├── output/
├── .gitignore
├── requirements.txt
└── README.md
```

## How It Works

1. The user places a PDF in the documents folder.
2. The application extracts text using PyPDF.
3. Gemini generates a summary of the document.
4. Gemini extracts important information in JSON format.
5. Both results are saved in the output folder.

## How to Run

1. Install the required packages:

```bash
python -m pip install -r requirements.txt
```

2. Create `backend/.env` and configure your Gemini API key:

```text
GEMINI_API_KEY=your_api_key
```

3. Place a PDF inside the documents folder.

4. Run the application:

```bash
python backend/main.py
```

## Testing Results

The application was successfully tested using an ECE study document.

- PDF pages processed: 51
- Text extraction: Successful
- AI summarization: Successful
- Important information extraction: Successful
- JSON output generation: Successful
- Summary saved as `summary.txt`
- Extracted information saved as `extracted_information.json`

## Learning Outcomes

Through this project, I gained practical experience in:

- PDF text extraction using Python.
- Generative AI integration.
- Prompt engineering.
- AI-based document summarization.
- Structured information extraction.
- JSON data handling.

## Acknowledgement

Developed as part of the AI/ML and Generative AI Internship at **Megsyra Solutions**.