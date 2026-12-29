from typing import TypedDict

class IncidentState(TypedDict, total=False):
    description: str
    service_name: str | None
    error_code: str | None
    impact: str | None
    urgency: str | None
    knowledge: list[dict]
    analysis: dict
    priority: str
    report: str
