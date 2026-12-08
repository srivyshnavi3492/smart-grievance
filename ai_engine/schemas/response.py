"""Validated API response models."""

from __future__ import annotations

from pydantic import BaseModel, Field


class ComplaintResponse(BaseModel):
    complaint_id: str
    complaint_text: str
    language: str
    category: str
    confidence: float = Field(ge=0, le=1)
    department: str
    entities: dict[str, list[str]]
    letter: str
