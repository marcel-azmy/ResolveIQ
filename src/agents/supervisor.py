from src.state import IncidentState
from src.config import load_json
import re

def intake(state: IncidentState) -> dict:
    """Use regex to pull service_name, error_code, impact and urgency
    from state["description"]. Use None for anything not stated."""

    text = state["description"]
    error_code = re.search(r"\b[A-Z]+-\d{3}\b", text)
    impact = re.search(r"impact is (low|medium|high)", text, re.I)
    urgency = re.search(r"urgency is (low|medium|high)", text, re.I)
    normalized = text.lower().replace(" ", "-")
    service_name = None
    for service in load_json("simulated_system/services.json"):
        if service["service_name"] in normalized:
            service_name = service["service_name"]

    return {
        "service_name": service_name,
        "error_code": error_code.group() if error_code else None,
        "impact": impact.group(1) if impact else None,
        "urgency": urgency.group(1) if urgency else None,
    }