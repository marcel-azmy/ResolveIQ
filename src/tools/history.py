from src.config import load_json

def search_incident_history(error_code: str) -> list[dict]:
    """Return historical incidents with this error code, or []."""
    incidents = load_json("incidents/historical_incidents.json")
    return [i for i in incidents if i["error_code"] == error_code]
