from src.config import load_json
from src.graph import build_graph

if __name__ == "__main__":
    app = build_graph()
    for case in load_json("incidents/evaluation_cases.json"):
        # Only the description goes in: expected_* fields are ground truth.
        result = app.invoke({"description": case["incident_description"]})
        print(f"\n=== {case['case_id']} | priority {result['priority']} "
              f"(expected {case['expected_priority']})\n{result['report']}")
