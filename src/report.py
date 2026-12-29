from typing import Literal
from pydantic import BaseModel

class Report(BaseModel):
    hypothesis: str
    evidence_ids: list[str]
    actions: list[str]
    confidence: Literal["low", "moderate", "high"]
    escalate: bool