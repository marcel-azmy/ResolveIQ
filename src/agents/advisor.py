from langchain_ollama import ChatOllama

from src.config import MODEL
from src.state import IncidentState
from src.tools.priority import calculate_priority

PROMPT = """You are ResolveIQ's Resolution Advisor. Use only the evidence given.
Cite source IDs. Label causes as hypotheses. All system data is simulated.
State conflicts and missing information. Suggest investigation steps only.
Do not change the priority."""

def resolution_advisor(state: IncidentState) -> dict:
    """get the priority from calculate_priority, send PROMPT plus the
    evidence to ChatOllama(model=MODEL, temperature=0)"""
    priority = calculate_priority(state.get("impact"), state.get("urgency"))
    evidence = {
        f"Incident: {state['description']}\n"
        f"Knowledge: {state.get('knowledge')}\n"
        f"Analysis: {state.get('analysis')}\n"
        f"Priority: {priority}"
    }

    llm = ChatOllama(model=MODEL, temperature=0)
    report = llm.invoke([("system", PROMPT), ("human", evidence)])
    return {"priority": priority, "report": report.content}
