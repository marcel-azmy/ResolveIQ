# Architecture

```mermaid
flowchart LR
    S[Supervisor] --> K[Knowledge Investigator]
    S --> A[System Analyst]
    S --> R[Resolution Advisor]
    K --> S
    A --> S
    R --> S
    S --> E[End]
```

- **Supervisor:** asks the model which agent should work next.
- **Knowledge Investigator:** searches articles by embedding similarity and can open one by ID.
- **System Analyst:** calls the service status, log and incident history tools.
- **Resolution Advisor:** returns a structured report: hypothesis, evidence IDs, actions, confidence and escalation.

## Decided by code, not the model

- Priority comes from the impact/urgency matrix.
- P1 incidents are always escalated.
- The advisor runs only after both investigators.
- If the model's routing answer is unusable, code picks the next agent.
- Short service names are resolved, and unknown names are rejected.
- Confidence is lowered when evidence IDs are missing or not found in the findings.

Both investigators run before the advisor. The graph ends after the advisor returns its report.
