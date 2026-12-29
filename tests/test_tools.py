from src.tools.history import search_incident_history
from src.tools.knowledge import search_knowledge_base
from src.tools.logs import analyze_error_logs
from src.tools.priority import calculate_priority
from src.tools.status import check_service_status

def test_status():
    assert check_service_status("reporting-service")["status"] == "down"
    assert check_service_status("nope")["status"] == "unknown"

def test_history():
    assert [r["incident_id"] for r in search_incident_history("TXN-504")] == ["INC-001"]
    assert search_incident_history("ZXQ-777") == []

def test_logs():
    result = analyze_error_logs("transaction-gateway", "TXN-504")
    assert result["count"] == 2
    assert result["source_ids"] == ["LOG-001", "LOG-003"]

def test_knowledge():
    ids = lambda code: sorted(d["document_id"] for d in search_knowledge_base(code))
    assert ids("TXN-504") == ["KB-001", "KB-003"]
    assert ids("ZXQ-777") == ["KB-005"]

def test_priority():
    assert calculate_priority("high", "medium") == "P1"
    assert calculate_priority("medium", "medium") == "P2"
    assert calculate_priority(None, "high") == "unknown"
