"""Route recognized grievance categories to the responsible department."""

from __future__ import annotations

DEPARTMENT_BY_CATEGORY = {
    "water_supply": "Water Supply Department",
    "sanitation": "Sanitation and Public Health Department",
    "roads": "Public Works Department",
    "electricity": "Electricity Department",
    "public_services": "Public Services Department",
    "other": "Grievance Redressal Cell",
}


def department_for_category(category: str) -> str:
    return DEPARTMENT_BY_CATEGORY.get(category, DEPARTMENT_BY_CATEGORY["other"])
