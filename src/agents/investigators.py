from src.state import IncidentState
from src.tools.status import check_service_status
from src.tools.history import search_incident_history
from src.tools.logs import analyze_error_logs
from src.tools.knowledge import search_knowledge_base

def knowledge_investigator(state: IncidentState) -> dict:
    """call search_knowledge_base."""
    code = state.get("error_code") or "UNKNOWN"
    return {"knowledge": search_knowledge_base(code) if code else None}

def system_analyst(state: IncidentState) -> dict:
    """call status, history and log tools.
    Handle a missing service_name or error_code."""
    service = state.get("service_name")
    code = state.get("error_code")
    return {
        "analysis": {
            "status": check_service_status(service) if service else None,
            "history": search_incident_history(code) if code else [],
            "logs": analyze_error_logs(service, code) if service else None,
        }
    }
