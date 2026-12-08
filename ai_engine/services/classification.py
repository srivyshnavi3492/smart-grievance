"""Complaint classification with a trained model and a keyword fallback."""

from __future__ import annotations

import logging
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any

import joblib

logger = logging.getLogger(__name__)
MODEL_PATH = Path(__file__).resolve().parents[1] / "models" / "complaint_classifier.joblib"

CATEGORY_KEYWORDS = {
    "water_supply": ("water", "pipeline", "tap", "leakage", "drinking water"),
    "sanitation": ("garbage", "sewer", "drain", "waste", "toilet", "sanitation"),
    "roads": ("road", "pothole", "street", "footpath", "traffic"),
    "electricity": ("electricity", "power", "electric", "streetlight", "transformer"),
    "public_services": ("pension", "ration", "certificate", "office", "benefit"),
}


@dataclass(frozen=True)
class Classification:
    category: str
    confidence: float


@lru_cache(maxsize=1)
def _load_model() -> Any | None:
    if not MODEL_PATH.exists():
        return None
    logger.info("Loading complaint classification model from %s", MODEL_PATH)
    return joblib.load(MODEL_PATH)


def classify_complaint(text: str) -> Classification:
    model = _load_model()
    if model is not None:
        probabilities = model.predict_proba([text])[0]
        best_index = int(probabilities.argmax())
        return Classification(
            category=str(model.classes_[best_index]),
            confidence=float(probabilities[best_index]),
        )

    normalized = text.casefold()
    scores = {
        category: sum(normalized.count(keyword) for keyword in keywords)
        for category, keywords in CATEGORY_KEYWORDS.items()
    }
    category, score = max(scores.items(), key=lambda item: item[1])
    if score == 0:
        return Classification(category="other", confidence=0.35)
    return Classification(
        category=category,
        confidence=min(0.95, 0.65 + 0.08 * (score - 1)),
    )
