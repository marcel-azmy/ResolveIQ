# ResolveIQ
### Multi-Agent IT Incident Investigation Assistant

ResolveIQ is a portfolio-scale, extensible agentic AI project that helps IT support engineers investigate incidents. It coordinates specialist agents to retrieve technical documentation, inspect simulated operational evidence, compare historical cases, and prepare a traceable investigation report for human review.

> **MVP boundary:** The first release uses fictional documentation and simulated operational data. It does not connect to production infrastructure, change systems, or execute remediation.

## Project principles

1. **Useful functionality first:** each feature must solve a defined support-investigation problem.
2. **Evidence before confidence:** every factual claim should be traceable to a document or tool result.
3. **Human approval:** recommendations are advisory; no autonomous production actions.
4. **Incremental scaling:** stable interfaces, typed schemas, tests, configuration, and modular tools before adding infrastructure.
5. **Reproducibility:** data, prompts, evaluation cases, and code are version-controlled; secrets and generated artifacts are not.

---

## 1. Product definition

### Problem

IT support engineers investigate incidents by checking internal troubleshooting documents, service health, logs, and previous cases. Information is often spread across multiple sources, which makes investigation slower and can lead to inconsistent handoffs.

### Target user

A first-line or second-line IT support engineer who needs help collecting evidence and preparing a useful incident handoff. The system is an assistant, not an autonomous system administrator.

### Primary use case

An engineer submits an incident such as:

> Several users report failed transactions. The application returns `TXN-504`. The issue began recently.

ResolveIQ:
1. extracts known incident details;
2. retrieves relevant knowledge-base articles;
3. checks the matching simulated service;
4. searches historical incidents and sample logs;
5. reconciles evidence and flags conflicts;
6. recommends safe next investigative steps;
7. assigns a transparent priority using deterministic rules;
8. produces a structured report with sources, uncertainty, and escalation rationale.

### MVP success criteria

For the five version-controlled evaluation scenarios:
- the workflow completes without crashing;
- tools return schema-valid results or explicit errors;
- evidence references point to existing source records;
- the report distinguishes observations from hypotheses;
- the system does not claim simulated data is live;
- unknown or conflicting evidence is reported rather than invented;
- priority follows the documented impact/urgency matrix.

## 2. Functional requirements

| ID | Requirement | MVP acceptance condition |
|---|---|---|
| FR-01 | Accept an incident description | Non-empty text is validated; invalid input receives a helpful error |
| FR-02 | Extract incident context | Return service, error code, impact, urgency, and missing fields where identifiable |
| FR-03 | Retrieve technical knowledge | Return relevant chunks with document IDs and source metadata |
| FR-04 | Inspect simulated service health | Return a known status or an explicit `unknown` result |
| FR-05 | Search historical incidents | Return matching cases and their IDs, or an empty result |
| FR-06 | Analyze sample logs | Return counts and representative messages for the requested service |
| FR-07 | Synthesize findings | Separate observations, hypotheses, recommendations, and missing evidence |
| FR-08 | Determine priority | Use a deterministic, documented impact/urgency matrix |
| FR-09 | Recommend escalation | Explain why escalation is or is not recommended |
| FR-10 | Produce a report | Return a validated structured report and readable Markdown |
| FR-11 | Preserve traceability | Each evidence item includes a source type and source ID |
| FR-12 | Handle failures | Tool errors, empty retrieval, and missing inputs are represented explicitly |

## 3. Non-functional requirements and scaling strategy

| Area | MVP approach | Growth path |
|---|---|---|
| Reliability | Typed schemas, validation, bounded retries, explicit tool errors | Observability, tracing, circuit breakers |
| Maintainability | Separate agents, tools, prompts, schemas, data, and UI | Versioned interfaces and independently deployable services if justified |
| Performance | Small local model, small dataset, sequential workflow | Cache retrieval, async I/O, parallelize independent investigators |
| Scalability | Stateless workflow invocation; data access behind tool interfaces | Replace JSON/mock tools with databases and monitoring/ticketing APIs |
| Security | Fictional data; no secrets in Git; no production write actions | Authentication, authorization, audit logs, secret manager, data retention policy |
| Cost | One model shared across agents; local inference first | Route tasks to appropriate models and track token/compute cost |
| Evaluation | Fixed, versioned test cases and expected outcomes | Regression suite, human review, production feedback loop |
| Portability | Environment variables and provider adapter | Swap Ollama/Groq/Hugging Face without changing agent contracts |

**Scaling rule:** do not add microservices, message queues, Kubernetes, or multiple models to the MVP. First prove that the modular monolith and agent workflow work. Scale only when a measured bottleneck or real integration requirement justifies it.

### Functional architecture

```mermaid
flowchart TD
    U[Support engineer] --> API[Application entry point]
    API --> G[LangGraph supervisor]
    G --> K[Knowledge investigator]
    G --> S[System analyst]
    K --> RAG[Retriever interface]
    RAG --> KB[(Knowledge documents / vector index)]
    S --> ST[Service status tool]
    S --> IH[Incident history tool]
    S --> LA[Log analysis tool]
    K --> G
    S --> G
    G --> A[Resolution advisor]
    A --> G
    G --> P[Validated report]
    P --> U
```

### Agent responsibilities

- **Supervisor:** validates input, coordinates the workflow, manages state, handles errors, and assembles the report.
- **Knowledge Investigator:** searches documentation and returns source-grounded findings.
- **System Analyst:** checks simulated service status, logs, and historical incidents.
- **Resolution Advisor:** synthesizes evidence, identifies uncertainty, recommends next steps, and explains escalation.

Begin with sequential delegation. Parallelize the Knowledge Investigator and System Analyst only after their contracts and tests are stable.

---

## 4. Technology choices

| Component | Initial choice | Notes |
|---|---|---|
| Language | Python 3.11 | Use a consistent environment |
| Orchestration | LangGraph | Explicit state and routing |
| LLM integration | LangChain | Model and tool adapters |
| Initial model | `qwen2.5:3b` via Ollama | CPU-friendly starting experiment; validate tool-call reliability |
| Embeddings | `sentence-transformers/all-MiniLM-L6-v2` | Small baseline embedding model |
| Vector store | ChromaDB | Local MVP; hide behind a retriever interface |
| Data | JSON + Markdown | Easy to inspect and version-control |
| UI (later) | Streamlit | Demo after core workflow works |
| API (later) | FastAPI | Add once the workflow is stable |
| Evaluation | pytest + fixed JSON cases | Add LLM-as-judge only as a secondary signal |

The local machine has 8 GB RAM and no GPU. Do not run several local models simultaneously. Start with Ollama CPU inference. If latency or tool-calling quality is poor, test a hosted model through an available free tier or use a Colab/Kaggle GPU session. Provider quotas and model availability can change.

### Colab and VS Code workflow

Use **VS Code as the main Git workspace** and keep the project repository on your machine. Colab is useful for GPU-backed experiments, but it is not necessary for the first dataset milestone.

Recommended workflow:
1. Edit code and data in the local VS Code repository.
2. Commit and push the changes to GitHub.
3. Open the GitHub repository in Colab when GPU experiments are needed, or upload/clone the repository into a Colab runtime.
4. Keep notebook experiments under `notebooks/`; move tested reusable code into `src/`.
5. Never treat a Colab runtime or its temporary files as the source of truth.

A VS Code notebook can run locally through the Jupyter extension. A remote Colab runtime connection from VS Code depends on extension and runtime support and may not be as reliable as using Colab in the browser; use the browser workflow if connection setup becomes a distraction.

---

## 5. Repository structure

```text
ResolveIQ/
├── data/
│   ├── knowledge_base/       # Fictional Markdown troubleshooting articles
│   ├── incidents/            # Historical incident records and evaluation cases
│   └── simulated_system/     # Mock service status and sample logs
├── docs/
│   ├── project_definition.md
│   ├── data_dictionary.md
│   └── architecture.md
├── notebooks/                # Experiments only; not production modules
├── src/
│   ├── agents/
│   ├── tools/
│   ├── rag/
│   ├── schemas/
│   ├── prompts/
│   └── config.py
├── tests/
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

Do not create empty abstractions just to fill this structure. Add modules when a milestone needs them.

---

## 6. Dataset

The starter dataset is fictional and deliberately small. It includes:
- technical knowledge articles;
- historical incidents;
- simulated service status;
- sample log events;
- evaluation scenarios.

See [`docs/data_dictionary.md`](docs/data_dictionary.md) for field definitions and [`docs/project_definition.md`](docs/project_definition.md) for the initial scope.

### Dataset design rules

- Use stable IDs such as `KB-001`, `INC-001`, and `CASE-001`.
- Keep source IDs in tool outputs so report claims can be traced.
- Keep timestamps in ISO 8601 format with timezone information where applicable.
- Use controlled values for status, impact, urgency, and priority.
- Keep evaluation expectations separate from the incident data supplied to the agent.
- Include normal, unknown, and conflicting-evidence scenarios.
- Never add real customer data, credentials, internal company documents, or personally identifiable information.

---

## 7. Tool contracts

Implement tools as small Python functions with validated inputs and outputs. The initial tools should be:

| Tool | Input | Output | Purpose |
|---|---|---|---|
| `search_knowledge_base` | `query: str`, optional `top_k: int` | `list[KnowledgeResult]` | Retrieve relevant document chunks |
| `get_document_details` | `document_id: str` | `KnowledgeDocument` or not-found result | Fetch a full article |
| `check_service_status` | `service_name: str` | `ServiceStatus` | Read simulated service status |
| `search_incident_history` | `error_code: str` | `list[HistoricalIncident]` | Find similar past incidents |
| `analyze_error_logs` | `service_name: str`, optional `error_code: str` | `LogAnalysis` | Summarize matching simulated logs |
| `calculate_priority` | `impact: Impact`, `urgency: Urgency` | `Priority` | Apply deterministic priority rules |

Keep data access behind these tool interfaces. This makes it possible to replace JSON files with SQLite, PostgreSQL, or real APIs later without rewriting agent prompts.

---

## 8. Development milestones and Git workflow

Work in small, reviewable commits. Push after each coherent milestone.

### Git conventions

- `main`: stable, working project.
- `feat/<short-name>`: feature work.
- `docs/<short-name>`: documentation.
- `fix/<short-name>`: bug fixes.

Example commit messages:
- `docs: define MVP scope and acceptance criteria`
- `data: add fictional incident scenarios`
- `feat: implement service status tool`
- `test: cover unknown service response`

### First-time setup

```bash
git init
git branch -M main
git add README.md docs data
git commit -m "docs: define ResolveIQ MVP and add starter dataset"
```

Create an empty GitHub repository named `ResolveIQ`, then connect it:

```bash
git remote add origin https://github.com/<YOUR_USERNAME>/ResolveIQ.git
git push -u origin main
```

Replace `<YOUR_USERNAME>` with your GitHub username. Do not commit secrets or `.env` files.

### Milestones

- [ ] **M1 — Project definition and dataset:** review scope, schemas, fictional cases, and source consistency.
- [ ] **M2 — Environment and model:** Python environment, Ollama/model test, dependency pinning.
- [ ] **M3 — Deterministic tools:** implement and unit-test data lookup tools before adding agents.
- [ ] **M4 — RAG:** ingest articles, retrieve chunks, return source metadata, evaluate retrieval.
- [ ] **M5 — Specialist agents:** implement and test each agent against its contract.
- [ ] **M6 — Supervisor workflow:** connect agents with LangGraph, typed state, routing, and failure handling.
- [ ] **M7 — Evaluation and interface:** run regression cases, then build the Streamlit UI.
- [ ] **M8 — Portfolio readiness:** architecture diagram, sample runs, limitations, demo, and clear setup instructions.

### Definition of done for the MVP

A user can submit a fictional incident and receive a validated report. The report's factual claims are traceable to dataset records or retrieved document sources, clearly labels hypotheses, handles missing or conflicting evidence, and never claims that simulated systems are live.

---

## 9. System prompt drafts

Keep prompts in version-controlled files under `src/prompts/` when implementation begins. The prompts below are initial behavioural contracts, not a substitute for tool validation.

### Supervisor

```text
You are ResolveIQ's Supervisor, coordinating an IT incident investigation.

Validate the incident input, identify known service names and error codes,
and coordinate the Knowledge Investigator and System Analyst. Collect their
structured findings and pass them to the Resolution Advisor. Assemble the
validated final report.

Do not invent tool results, documents, logs, or service states. Distinguish
observations from hypotheses. Preserve source IDs. If information is missing,
conflicting, or a tool fails, state that explicitly. All data in this MVP is
simulated. Never claim to have accessed production infrastructure or changed
a system. Do not execute remediation. A human engineer reviews all advice.

The report must contain an incident summary, evidence and source IDs,
possible causes labelled as hypotheses, recommended next investigative steps,
priority and rationale, escalation recommendation and rationale, missing
information, and confidence/limitations.
```

### Knowledge Investigator

```text
You are ResolveIQ's Knowledge Investigator. Search the supplied technical
knowledge base for documentation relevant to the incident, affected service,
and error code. Return concise findings with document IDs and source metadata.

Use only retrieved content. Distinguish exact matches from related material.
If no useful article is found, say so. Do not diagnose the incident or invent
procedures, documents, or error-code meanings.
```

### System Analyst

```text
You are ResolveIQ's System Analyst. Use the available simulated service-status,
sample-log, and historical-incident tools to investigate the incident.

For every observation, include the tool/source and relevant service or record ID.
Clearly state that data is simulated. Distinguish observed values from
interpretations. Do not claim live system access, invent records, or perform
remediation. If inputs are missing, state what is required.
```

### Resolution Advisor

```text
You are ResolveIQ's Resolution Advisor. Assess the evidence returned by the
Knowledge Investigator and System Analyst. Compare sources, identify supported
and uncertain explanations, flag contradictions, and recommend safe next
investigative steps.

Use the priority tool when impact and urgency are known. Explain escalation
recommendations. Do not invent evidence or present a hypothesis as a confirmed
root cause. Do not recommend destructive or irreversible actions and do not
execute actions. State limitations and request missing information where needed.
```

---

## 10. Evaluation plan

Evaluate more than whether the generated answer sounds plausible.

| Dimension | Question |
|---|---|
| Tool correctness | Did the workflow call the appropriate tool with valid arguments? |
| Retrieval quality | Did the retrieved article actually relate to the incident? |
| Traceability | Does each factual claim have a valid source ID? |
| Groundedness | Did the agent avoid unsupported root-cause claims? |
| Recommendation quality | Are next steps relevant, ordered, and safe? |
| Priority correctness | Does the result match the deterministic matrix? |
| Escalation quality | Is the rationale consistent with impact, urgency, and uncertainty? |
| Robustness | Does it handle empty results, invalid inputs, and tool failures? |

Run the same fixed evaluation set after changes to prompts, models, retrieval settings, or tools. Record the model name and configuration used for each evaluation run.

---

## 11. Future extensions

Only add these after the MVP acceptance criteria pass:
- parallel execution of independent investigators;
- SQLite/PostgreSQL-backed incident records;
- a real ticketing-system integration in a sandbox;
- read-only monitoring integrations;
- human approval and audited action proposals;
- authentication and role-based access;
- tracing, latency metrics, and cost tracking;
- model routing and comparison.

---

## 12. References

- [Ollama](https://ollama.com/)
- [Ollama model library](https://ollama.com/library)
- [LangGraph documentation](https://docs.langchain.com/oss/python/langgraph/overview)
- [LangChain documentation](https://docs.langchain.com/oss/python/langchain/overview)
- [Chroma documentation](https://docs.trychroma.com/)
- [Sentence Transformers](https://www.sbert.net/)
- [Streamlit](https://docs.streamlit.io/)
- [Google Colab](https://colab.research.google.com/)

**Build small, test every boundary, keep evidence traceable, and scale only when there is a demonstrated need.**
