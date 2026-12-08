# Smart Grievance Management System – AI Engine

## Project Overview
The AI Engine processes citizen grievances submitted through text or voice. It supports language detection, complaint preprocessing, speech-to-text conversion, complaint classification, department mapping, and formal grievance letter generation.

## Technologies Used
- Python
- FastAPI
- Sarvam AI Speech-to-Text
- Google Gemini API
- Scikit-learn
- Pandas
- NumPy

## Folder Structure
```text
ai_engine/
├── main.py
├── requirements.txt
├── .env.example
├── services/
├── schemas/
├── dataset/
├── models/
├── training/
└── test_audio/
```

## Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/srivyshnavi3492/smart-grievance.git
cd smart-grievance
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv
```

Windows PowerShell:
```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies
```bash
pip install -r ai_engine/requirements.txt
```

### 4. Configure API keys
Create a `.env` file inside `ai_engine` using `.env.example` as a template. Add your own Sarvam and Gemini API keys.

### 5. Start the AI Engine
```bash
cd ai_engine
uvicorn main:app --reload --port 8000
```

### 6. Open API documentation
Visit:
http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Check AI Engine status |
| GET | `/test-nlp` | Test text preprocessing |
| GET | `/test-language` | Test language detection |
| POST | `/process` | Process text complaints |
| POST | `/process-audio` | Process voice complaints |

## Sample Text Input
```json
{
  "complaint_text": "There is a water problem in our area"
}
```

## Sample Audio Input
Upload a WAV file using the `file` field in multipart/form-data to `/process-audio`.

## Security
Never upload `.env` or actual API keys to GitHub.