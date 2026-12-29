# Architecture (first version)

```mermaid
flowchart LR
    I[intake] --> K[Knowledge Investigator] --> S[System Analyst] --> A[Resolution Advisor]
```

- LangGraph runs the nodes in a fixed order over a shared `IncidentState`.
- Investigators call their tools directly in code. Only the advisor calls the LLM.
- Priority comes from a deterministic function.
- Retrieval matches error codes. Vector search is a later step.

**Trade-off:** this is predictable and quick to test, but the model does not yet choose
tools and there is no dynamic routing. Both are planned extensions.
