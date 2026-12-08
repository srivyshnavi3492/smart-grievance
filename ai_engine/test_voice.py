
from services.voice import transcribe_audio
from services.preprocessing import clean_complaint
from services.language import detect_language

# Step 1: Convert voice into text
result = transcribe_audio("test_audio/complaint.wav")

transcript = result["transcript"]

# Step 2: Clean the transcript
cleaned_text = clean_complaint(transcript)

# Step 3: Detect the language
language = detect_language(cleaned_text)

# Step 4: Display results
print("Original Transcript:", transcript)
print("Cleaned Complaint:", cleaned_text)
print("Sarvam Language Code:", result["language_code"])
print("Detected Language:", language)
