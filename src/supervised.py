from typing import TypedDict
import re

from langgraph.graph import END, START, StateGraph

from src.common import AGENTS, llm, priority_of, run_agent
from src.config import load_json
from src.report import Report


class State(TypedDict, total=False):
    incident: str
    findings: dict
    next: str
    trace: list


def supervisor(state: State) -> dict:
    done = state.get("findings", {})
    options = [a for a in ("knowledge", "analyst") if a not in done]
    if not options:  # advisor only after both investigators
        options.append("advisor")
    if "advisor" in done:
        return {"next": END}
    answer = llm.invoke(
        "You supervise an incident investigation. knowledge searches articles, "
        "analyst checks status, logs and history, advisor writes the final report "
        f"once the evidence is enough.\nIncident: {state['incident']}\n"
        f"Findings so far: {done}\nReply with ONE word from: {', '.join(options)}"
    ).content.lower()
    choice = next((o for o in options if o in answer), None)
    note = f"supervisor chose {choice}" if choice else f"supervisor fallback to {options[0]}"
    return {"next": choice or options[0], "trace": state.get("trace", []) + [note]}


def worker(name: str):
    def node(state: State) -> dict:
        found = state.get("findings", {})
        task = f"Incident: {state['incident']}\nFindings: {found}"
        answer, trace, _ = run_agent(name, task)
        return {"findings": {**found, name: answer}, "trace": state["trace"] + trace}
    return node


def invalid_ids(evidence_ids: list[str], findings: dict) -> list[str]:
    """Return cited IDs that are not real IDs found in the findings."""
    real = set(re.findall(r"\b(?:KB|INC|LOG)-\d{3}\b", str(findings)))
    return[i for i in evidence_ids if i not in real]


def advisor(state: State) -> dict:
    prompt, _ = AGENTS["advisor"]
    model = llm.with_structured_output(Report)
    allowed = sorted(set(re.findall(r"\b(?:KB|INC|LOG)-\d{3}\b", str(state["findings"]))))
    report = model.invoke(
        f"{prompt}\nIncident: {state['incident']}\nFindings: {state['findings']}"
        f"\nAllowed evidence_ids: {allowed}"
    )
    result = report.model_dump()
    if priority_of(state["incident"]) == "P1":
        result["escalate"] = True
    result["invalid_ids"] = invalid_ids(result["evidence_ids"], state["findings"])
    if result["invalid_ids"] or not result["evidence_ids"]:
        result["confidence"] = "low"
    return {"findings": {**state["findings"], "advisor": result}}


def validate(text) -> str:
    """Reject empty or too-short incident descriptions."""
    if not isinstance(text, str) or len(text.strip()) < 15:
        raise ValueError("Incident description is missing or too short")
    return text.strip()


def build_graph():
    g = StateGraph(State)
    g.add_node("supervisor", supervisor)
    for name in AGENTS:
        node = advisor if name == "advisor" else worker(name)
        g.add_node(name, node)
        g.add_edge(name, "supervisor")
    g.add_edge(START, "supervisor")
    g.add_conditional_edges("supervisor", lambda s: s["next"], [*AGENTS, END])
    return g.compile()


if __name__ == "__main__":
    app = build_graph()
    for case in load_json("incidents/evaluation_cases.json"):
        try:
            text = validate(case["incident_description"])
            result = app.invoke({"incident": text})
        except Exception as error:
            print(f"{case['case_id']} failed: {error}")
            continue
        print(f"\n=== {case['case_id']} | priority {priority_of(text)}")
        print("\n".join(result["trace"]))
        print(result["findings"].get("advisor", "No report"))