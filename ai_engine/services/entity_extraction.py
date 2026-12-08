"""Extract simple contact and reference details from complaint text."""

from __future__ import annotations

import re

EMAIL_PATTERN = re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.IGNORECASE)
PHONE_PATTERN = re.compile(r"(?<!\d)(?:\+?91[\s-]?)?[6-9]\d{9}(?!\d)")
DATE_PATTERN = re.compile(
    r"\b(?:\d{4}-\d{2}-\d{2}|\d{1,2}[/-]\d{1,2}[/-]\d{2,4})\b"
)
REFERENCE_PATTERN = re.compile(
    r"\b(?:complaint|reference|ticket)\s*(?:id|no\.?|number)?\s*[:#-]?\s*"
    r"([A-Z0-9][A-Z0-9/-]{3,})\b",
    re.IGNORECASE,
)


def _unique_matches(pattern: re.Pattern[str], text: str, group: int = 0) -> list[str]:
    return list(dict.fromkeys(match.group(group) for match in pattern.finditer(text)))


def extract_entities(text: str) -> dict[str, list[str]]:
    return {
        "emails": _unique_matches(EMAIL_PATTERN, text),
        "phone_numbers": _unique_matches(PHONE_PATTERN, text),
        "dates": _unique_matches(DATE_PATTERN, text),
        "reference_ids": _unique_matches(REFERENCE_PATTERN, text, group=1),
    }
