
from services.gemini_service import process_grievance

complaint = "మా ప్రాంతంలో గత 3 రోజులుగా నీటి సమస్య ఉంది."

result = process_grievance(complaint)

print("\nEXTRACTED COMPLAINT DETAILS")
print("Problem:", result["problem"])
print("Location:", result["location"])
print("Duration:", result["duration"])
print("Impact:", result["impact"])

print("\nGENERATED GRIEVANCE LETTER")
print("Subject:", result["subject"])
print("Body:", result["letter_body"])
