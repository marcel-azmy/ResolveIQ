"""Worked example: copy this pattern for the other tools."""
from src.config import load_json

def check_service_status(service_name: str) -> dict:
    for row in load_json("simulated_system/services.json"):
        if row["service_name"] == service_name:
            return row
    return {"service_name": service_name, "status": "unknown", "source": "simulated"}
