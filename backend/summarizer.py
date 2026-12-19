
from config import create_gemini_client, MODEL_NAME

client = create_gemini_client()


def summarize_document(document_text):

    prompt = f"""
    You are an expert document summarization assistant.

    Read the document carefully and create a clear summary.

    Include:
    1. Main topic
    2. Important concepts
    3. Key points
    4. Important conclusions

    Use simple English.
    Organize the summary using headings and bullet points.

    Document:
    {document_text}
    """

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text
