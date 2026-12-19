
import json

from google.genai import types
from config import create_gemini_client, MODEL_NAME

client = create_gemini_client()


def extract_important_information(document_text):

    prompt = f"""
    You are an intelligent document information extraction assistant.

    Read the document and extract the following information:

    - document_title
    - document_type
    - main_topic
    - important_concepts
    - key_points
    - important_dates
    - conclusion

    Return the result as valid JSON only.

    If any information is unavailable, use an empty string
    or an empty list.

    Document:
    {document_text}
    """

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json"
        )
    )

    extracted_data = json.loads(response.text)

    return extracted_data
