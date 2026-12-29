from src.config import load_json

def analyze_error_logs(service_name: str, error_code: str | None = None) -> dict:
    """Return {"count": int, "messages": list[str], "source_ids": list[str]}.
    Keep this service's logs; if error_code is given, filter by it too."""
    logs = load_json("simulated_system/sample_logs.json")

    matches = [log for log in logs if log["service_name"] == service_name]
    if error_code:
        matches = [log for log in matches if log["error_code"] == error_code]

    return {
        "count": len(matches),
        "messages": [log["message"] for log in matches],
        "source_ids": [log["log_id"] for log in matches],
    }
