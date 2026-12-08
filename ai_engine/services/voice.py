
import os
from dotenv import load_dotenv
from sarvamai import SarvamAI

load_dotenv()

def transcribe_audio(file_path):
    api_key = os.getenv("SARVAM_API_KEY")

    if not api_key:
        raise ValueError("Sarvam API key is missing")

    client = SarvamAI(api_subscription_key=api_key)

    with open(file_path, "rb") as audio:
        response = client.speech_to_text.transcribe(
            file=audio,
            model="saaras:v4",
            mode="transcribe",
            language_code="unknown"
        )

    return {
        "transcript": response.transcript,
        "language_code": response.language_code
    }
