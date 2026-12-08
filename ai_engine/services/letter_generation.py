"""Generate a formal complaint letter from the processed complaint."""

from __future__ import annotations


def generate_letter(complaint_text: str, category: str, department: str) -> str:
    readable_category = category.replace("_", " ")
    return (
        f"To,\nThe Officer in Charge,\n{department}\n\n"
        f"Subject: Request for assistance with {readable_category}\n\n"
        "Dear Sir/Madam,\n\n"
        "I am writing to bring the following public grievance to your attention:\n\n"
        f"{complaint_text}\n\n"
        "I request that the matter be reviewed and appropriate action be taken. "
        "Please provide an update on its resolution.\n\n"
        "Yours faithfully,\nThe complainant"
    )
