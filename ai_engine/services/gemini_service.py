
import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key is missing")

client = genai.Client(api_key=api_key)


def process_grievance(complaint_text):

    prompt = f"""
    You are an assistant for a government grievance management system.

    Analyze the citizen's complaint and generate a formal grievance letter
    in English.

    RULES:
    1. Understand Telugu, English and mixed-language complaints.
    2. Extract only information actually provided.
    3. Never invent citizen names, addresses, dates or facts.
    4. Use null when information is missing.
    5. Translate the complaint into clear English where necessary.
    6. Generate a polite and professional letter.
    7. Do not invent a department or category.

    Citizen Complaint:
    {complaint_text}
    """

    schema = {
        "type": "OBJECT",
        "properties": {
            "problem": {
                "type": "STRING"
            },
            "location": {
                "type": "STRING",
                "nullable": True
            },
            "duration": {
                "type": "STRING",
                "nullable": True
            },
            "impact": {
                "type": "STRING",
                "nullable": True
            },
            "requested_action": {
                "type": "STRING",
                "nullable": True
            },
            "subject": {
                "type": "STRING"
            },
            "letter_body": {
                "type": "STRING"
            }
        },
        "required": [
            "problem",
            "location",
            "duration",
            "impact",
            "requested_action",
            "subject",
            "letter_body"
        ]
    }

    response = client.models.generate_content(
model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_json_schema": schema
        }
    )

    return json.loads(response.text)
