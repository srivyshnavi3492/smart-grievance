# AI Engine

The API processes a written complaint or an audio recording and returns a
normalized complaint, detected language, category and confidence, responsible
department, extracted contact/reference details, and a draft letter.

## Flow

`request validation -> optional audio transcription -> text preprocessing -> language detection -> classification -> department routing -> entity extraction + letter generation -> response`

Text classification uses the trained TF-IDF/logistic-regression model when
`models/complaint_classifier.joblib` exists. Until then, it uses the built-in
keyword fallback. The included CSV is a small example training set; replace it
with reviewed, representative, labeled complaints before deployment.

Audio transcription uses Gemini and requires `GEMINI_API_KEY`. Copy
`.env.example` to `.env` and set the key to enable audio processing. Text
complaints work without the key.

## Run

From the workspace root, install the root `requirements.txt`, then train the
optional classifier and start the API:

```powershell
python -m ai_engine.training.train_model
python -m uvicorn ai_engine.main:app --reload
```

Open `/docs` for the interactive API documentation. Submit text to
`POST /complaints/process`:

```json
{
  "complaint_text": "There has been no water supply to our street for three days."
}
```

Provide exactly one of `complaint_text` or `audio_base64`. Audio input accepts
base64-encoded audio up to 15 MB, with an `audio_mime_type` such as `audio/wav`.
An optional `language` value overrides script-based language detection.
