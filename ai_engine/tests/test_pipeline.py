from __future__ import annotations

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from ai_engine.schemas.request import ComplaintRequest
from ai_engine.services.classification import classify_complaint
from ai_engine.services.department import department_for_category
from ai_engine.services.entity_extraction import extract_entities
from ai_engine.services.language import detect_language
from ai_engine.services.letter_generation import generate_letter
from ai_engine.services.preprocessing import preprocess_text
from ai_engine.services.voice import VoiceInputError, transcribe_audio
from ai_engine.training.train_model import DEFAULT_DATASET, train_model


class ComplaintPipelineTests(unittest.TestCase):
    def test_request_requires_exactly_one_input(self) -> None:
        with self.assertRaises(ValueError):
            ComplaintRequest()
        with self.assertRaises(ValueError):
            ComplaintRequest(complaint_text="text", audio_base64="YXVkaW8=")
        self.assertEqual(
            ComplaintRequest(complaint_text="text").complaint_text,
            "text",
        )

    def test_preprocessing_and_language_detection_preserve_indic_text(self) -> None:
        self.assertEqual(preprocess_text("  पानी\t नहीं  "), "पानी नहीं")
        self.assertEqual(detect_language("मेरे इलाके में पानी नहीं है"), "hi")
        self.assertEqual(detect_language("The road has potholes"), "en")

    def test_keyword_classification_routes_and_generates_letter(self) -> None:
        result = classify_complaint("There is no water supply in our street.")
        self.assertEqual(result.category, "water_supply")
        self.assertGreaterEqual(result.confidence, 0.65)
        department = department_for_category(result.category)
        self.assertEqual(department, "Water Supply Department")
        letter = generate_letter("Water is not available.", result.category, department)
        self.assertIn("Subject: Request for assistance with water supply", letter)

    def test_entity_extraction_returns_distinct_contact_details(self) -> None:
        entities = extract_entities(
            "Call 9876543210 or call 9876543210; email help@example.org. "
            "Ticket ID: GRV-2024/15 on 2024-06-10."
        )
        self.assertEqual(entities["phone_numbers"], ["9876543210"])
        self.assertEqual(entities["emails"], ["help@example.org"])
        self.assertEqual(entities["dates"], ["2024-06-10"])
        self.assertEqual(entities["reference_ids"], ["GRV-2024/15"])

    def test_audio_validation_rejects_bad_payload_before_external_call(self) -> None:
        with self.assertRaises(VoiceInputError):
            transcribe_audio("not-base64")
        with self.assertRaises(VoiceInputError):
            transcribe_audio("YXVkaW8=", mime_type="text/plain")

    def test_training_saves_a_classifier_that_predicts_a_known_category(self) -> None:
        with TemporaryDirectory() as temporary_directory:
            model_path = Path(temporary_directory) / "classifier.joblib"
            model = train_model(DEFAULT_DATASET, model_path)
            self.assertTrue(model_path.is_file())
            self.assertEqual(
                model.predict(["There has been no water supply to our street for three days."])[0],
                "water_supply",
            )


if __name__ == "__main__":
    unittest.main()
