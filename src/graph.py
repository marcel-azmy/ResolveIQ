from langgraph.graph import END, START, StateGraph

from src.state import IncidentState
from src.agents.supervisor import intake
from src.agents.investigators import knowledge_investigator, system_analyst
from src.agents.advisor import resolution_advisor

def build_graph():
    """add four nodes and connect them in order:
    START -> intake -> knowledge -> analyst -> advisor -> END."""
    graph = StateGraph(IncidentState)
    graph.add_node("intake", intake)
    graph.add_node("knowledge_investigator", knowledge_investigator)
    graph.add_node("system_analyst", system_analyst)
    graph.add_node("resolution_advisor", resolution_advisor)

    graph.add_edge(START, "intake")
    graph.add_edge("intake", "knowledge_investigator")
    graph.add_edge("knowledge_investigator", "system_analyst")
    graph.add_edge("system_analyst", "resolution_advisor")
    graph.add_edge("resolution_advisor", END)

    return graph.compile()

