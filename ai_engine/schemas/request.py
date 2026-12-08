"""Validated API request models."""

from __future__ import annotations

from pydantic import BaseModel, Field, model_validator

MAX_AUDIO_BASE64_LENGTH = 20 * 1024 * 1024


class ComplaintRequest(BaseModel):
    complaint_text: str | None = Field(default=None, max_length=10_000)
    audio_base64: str | None = Field(default=None, max_length=MAX_AUDIO_BASE64_LENGTH)
    audio_mime_type: str = Field(default="audio/wav", max_length=100)
    language: str | None = Field(default=None, max_length=12)

    @model_validator(mode="after")
    def validate_complaint_input(self) -> ComplaintRequest:
        has_text = self.complaint_text is not None
        has_audio = self.audio_base64 is not None
        if has_text == has_audio:
            raise ValueError("Provide exactly one of complaint_text or audio_base64.")
        if has_text and not self.complaint_text.strip():
            raise ValueError("complaint_text must not be empty.")
        if has_audio and not self.audio_base64.strip():
            raise ValueError("audio_base64 must not be empty.")
        return self
