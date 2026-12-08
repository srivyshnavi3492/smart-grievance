
import os
import tempfile
import traceback

from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from typing import Optional

from services.preprocessing import clean_complaint
from services.language import detect_language
from services.voice import transcribe_audio
from services.gemini_service import process_grievance
from services.classification import classify_complaint
from services.department import department_for_category

app = FastAPI()


# CLASSIFICATION AND DEPARTMENT MAPPING
def get_grievance_routing(cleaned, result):

    problem = result.get("problem") or ""
    classification_text = f"{problem} {cleaned}"

    classification = classify_complaint(classification_text)

    department = department_for_category(classification.category)

    return {
        "category": classification.category,
        "confidence": classification.confidence,
        "department": department
    }


# HOME ROUTE
@app.get("/")
def home():
    return {"message": "AI Engine Running"}


# NLP TEST ROUTE
@app.get("/test-nlp")
def test_nlp():

    complaint = "There is a water problem"

    return {
        "original": complaint,
        "processed": clean_complaint(complaint)
    }


# LANGUAGE DETECTION TEST
@app.get("/test-language")
def test_language():

    complaints = [
        "There is a water problem",
        "మా ప్రాంతంలో నీటి సమస్య ఉంది",
        "మా area లో water problem ఉంది"
    ]

    return [
        {
            "complaint": text,
            "language": detect_language(text)
        }
        for text in complaints
    ]


# TEXT COMPLAINT REQUEST MODEL
class ComplaintRequest(BaseModel):
    complaint_text: str


# RESPONSE MODELS
class ExtractedDetails(BaseModel):
    problem: Optional[str] = None
    location: Optional[str] = None
    duration: Optional[str] = None
    impact: Optional[str] = None
    requested_action: Optional[str] = None


class Letter(BaseModel):
    subject: str
    body: str


class ComplaintResponse(BaseModel):
    original_complaint: str
    cleaned_complaint: str
    language: str
    category: str
    confidence: float
    department: str
    extracted_details: ExtractedDetails
    letter: Letter
    status: str


class AudioComplaintResponse(BaseModel):
    transcript: str
    sarvam_language_code: str
    cleaned_complaint: str
    language: str
    category: str
    confidence: float
    department: str
    extracted_details: ExtractedDetails
    letter: Letter
    status: str


# TEXT COMPLAINT PROCESSING
@app.post("/process", response_model=ComplaintResponse)
def process_complaint(request: ComplaintRequest):

    try:
        original = request.complaint_text

        print("\nSTEP 1: Cleaning complaint")
        cleaned = clean_complaint(original)

        print("STEP 2: Detecting language")
        language = detect_language(cleaned)

        print("STEP 3: Processing with Gemini")
        result = process_grievance(cleaned)

        print("STEP 4: Classification")
        routing = get_grievance_routing(cleaned, result)

        print("STEP 5: Preparing response")

        return {
            "original_complaint": original,
            "cleaned_complaint": cleaned,
            "language": language,

            "category": routing["category"],
            "confidence": routing["confidence"],
            "department": routing["department"],

            "extracted_details": {
                "problem": result["problem"],
                "location": result["location"],
                "duration": result["duration"],
                "impact": result["impact"],
                "requested_action": result["requested_action"]
            },

            "letter": {
                "subject": result["subject"],
                "body": result["letter_body"]
            },

            "status": "success"
        }

    except Exception as e:

        print("\n========== TEXT PROCESSING ERROR ==========")
        print("Error:", repr(e))
        traceback.print_exc()
        print("============================================")

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# VOICE COMPLAINT PROCESSING
@app.post("/process-audio", response_model=AudioComplaintResponse)
async def process_audio(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".wav"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a WAV audio file"
        )

    temp_path = None

    try:
        print("\nSTEP 1: Saving audio file")

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".wav"
        ) as temp:

            temp.write(await file.read())
            temp_path = temp.name

        print("STEP 2: Transcribing audio using Sarvam")

        voice_result = transcribe_audio(temp_path)
        transcript = voice_result["transcript"]

        if not transcript:
            raise HTTPException(
                status_code=422,
                detail="No speech detected in audio"
            )

        print("STEP 3: Cleaning transcript")

        cleaned = clean_complaint(transcript)
        language = detect_language(cleaned)

        print("STEP 4: Processing with Gemini")

        result = process_grievance(cleaned)

        print("STEP 5: Classification")

        routing = get_grievance_routing(cleaned, result)

        print("STEP 6: Preparing response")

        return {
            "transcript": transcript,
            "sarvam_language_code": voice_result["language_code"],
            "cleaned_complaint": cleaned,
            "language": language,

            "category": routing["category"],
            "confidence": routing["confidence"],
            "department": routing["department"],

            "extracted_details": {
                "problem": result["problem"],
                "location": result["location"],
                "duration": result["duration"],
                "impact": result["impact"],
                "requested_action": result["requested_action"]
            },

            "letter": {
                "subject": result["subject"],
                "body": result["letter_body"]
            },

            "status": "success"
        }

    except HTTPException:
        raise

    except Exception as e:

        print("\n========== AUDIO PROCESSING ERROR ==========")
        print("Error:", repr(e))
        traceback.print_exc()
        print("============================================")

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
