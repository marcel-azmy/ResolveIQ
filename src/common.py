import re
from functools import lru_cache

from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_ollama import ChatOllama, OllamaEmbeddings

from src.config import DATA, MODEL, load_json
from src.tools.history import search_incident_history
from src.tools.logs import analyze_error_logs
from src.tools.priority import calculate_priority
from src.tools.status import check_service_status

llm = ChatOllama(
        model=MODEL,
        temperature=0)

def service_names() -> list[str]:
    return [s["service_name"] for s in load_json("simulated_system/services.json")]


def full_name(service_name: str) -> str:
    """'reporting' -> 'reporting-service'; other names stay the same."""
    longer = f"{service_name}-service"
    return longer if longer in service_names() else service_name


def unknown_service(service_name: str) -> dict | None:
    """Return an error message if the service doesn't exist, else None."""
    if service_name not in service_names():
        return {"error": f"Unknown service. Use one of: {', '.join(service_names())}"}
    return None

@lru_cache
def vector_store():
    """Embed every knowledge article once."""
    store = InMemoryVectorStore(OllamaEmbeddings(model="nomic-embed-text"))
    paths = list((DATA / "knowledge_base").glob("*.md"))
    store.add_texts([p.read_text(encoding="utf-8") for p in paths], 
                    metadatas=[{"id": p.stem[:6]} for p in paths])

    return store

@tool
def search_knowledge(query: str) -> str:
    """Semantic search of troubleshooting articles."""
    docs = vector_store().similarity_search(query, k=2)
    return "\n\n".join(f"[{d.metadata['id']}]\n{d.page_content}" for d in docs)

@tool
def get_document_details(document_id: str) -> str:
    """Get the full text of a knowledge article by its ID, e.g. KB-001.
    Use this when you already have an ID and need the whole article."""

    matches = list((DATA / "knowledge_base").glob(f"{document_id}-*.md"))

    if not matches:
        return f"No document found with ID {document_id}"

    return matches[0].read_text(encoding="utf-8")

@tool
def service_status(service_name: str) -> dict:
    """Current simulated health of a service, e.g. customer-portal."""
    service_name = full_name(service_name)
    return unknown_service(service_name) or check_service_status(service_name)

@tool
def incident_history(error_code: str) -> list:
    """Past incidents for an error code, e.g. TXN-504."""
    return search_incident_history(error_code)

@tool
def error_logs(service_name: str, error_code: str = "") -> dict:
    """Simulated logs for a service, optionally filtered by error code."""
    service_name = full_name(service_name)
    return unknown_service(service_name) or analyze_error_logs(service_name, error_code or None)

AGENTS = {
    "knowledge": ("You are the Knowledge Investigator. Call search_knowledge, use "
                "get_document_details if you need a full article, then summarise, "
                "citing KB IDs.", [search_knowledge, get_document_details]),
    "analyst": ("You are the System Analyst. Call the status, log and history tools, "
                "then report observations with IDs. Data is simulated.", 
                [service_status, error_logs, incident_history]),
    "advisor": ("You are the Resolution Advisor. Use only the findings. Cite IDs, label findings."
                "causes as hypotheses, state conflicts and missing information. Past "
                "incidents are not this incident.", [])
    }

def priority_of(text: str) -> str:
    """Priority is decided by code, not by the model."""
    found = [re.search(rf"{k} is (low|medium|high)", text, re.I) for k in ("impact", "urgency")]
    return calculate_priority(*[m.group(1).lower() if m else None for m in found])

def run_agent(name: str, task: str, extra_tools=()):
    """Let the model call tools. Returns (answer, trace, handoff target or None)."""
    prompt, tools = AGENTS[name]
    tools = [*tools, *extra_tools]
    by_name = {t.name: t for t in tools}
    model = llm.bind_tools(tools) if tools else llm
    messages, trace, results = [SystemMessage(prompt), HumanMessage(task)], [], []
    for _ in range(4):
        response = model.invoke(messages)
        messages.append(response)
        if not response.tool_calls:
            return response.content, trace, None
        for call in response.tool_calls:
            trace.append(f"{name} -> {call['name']}({call['args']})")
            if call["name"].startswith("transfere_to_"):
                notes = "\n".join([response.content, *results])
                return notes, trace, call["name"].removeprefix("transfere_to_")
            try:
                output = str(by_name[call["name"]].invoke(call["args"]))
            except Exception as e:
                output = f"Tool error: {e}"
            results.append(output)
            messages.append(ToolMessage(output, tool_call_id=call["id"]))
    return "\n".join(results), trace, None
