from src.config import load_json
from src.supervised import build_graph, validate

app = build_graph()
cases = load_json("incidents/evaluation_cases.json")
total_recall = valid = failed = 0

for case in cases:
    try:
        result = app.invoke({"incident": validate(case["incident_description"])})
    except Exception as error:
        print(f"{case['case_id']} failed: {error}")
        failed += 1
        continue

    report = result["findings"]["advisor"]
    expected = set(case["expected_document_ids"] + case["expected_incident_ids"])
    cited = set(report["evidence_ids"])

    recall = len(cited & expected) / len(expected)
    ids_ok = bool(cited) and not report["invalid_ids"]

    total_recall += recall
    valid += ids_ok
    print(f"{case['case_id']}: recall {recall:.0%}, valid IDs {ids_ok}, cited {sorted(cited)}")

print(f"\nAverage evidence recall: {total_recall / len(cases):.0%}")
print(f"Cases citing only real IDs: {valid}/{len(cases)}")
print(f"Failed runs: {failed}")