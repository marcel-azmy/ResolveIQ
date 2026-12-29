# ResolveIQ — Project Definition (MVP)

## Product statement

ResolveIQ helps IT support engineers investigate incidents by coordinating specialist AI agents that retrieve technical knowledge, inspect simulated operational evidence, and prepare a traceable report for human review.

## Problem and user

**Problem:** Investigation information is distributed across technical guides, service status, logs, and historical incidents. Manual evidence gathering takes time and handoffs can omit useful context.

**Primary user:** First-line or second-line IT support engineer.

**User need:** Quickly gather relevant evidence and receive a structured, reviewable investigation summary—not an autonomous fix.

## Primary user journey

1. Engineer submits a description.
2. System extracts known service, error code, impact, and urgency.
3. Knowledge Investigator retrieves relevant articles.
4. System Analyst checks mock service status, logs, and historical cases.
5. Resolution Advisor synthesizes findings and recommends safe next steps.
6. Supervisor validates and returns the report.

## MVP boundaries

### In scope
- Three specialist agents and one supervisor.
- One LLM shared across agents.
- Sequential workflow.
- Fictional Markdown knowledge articles.
- JSON-backed simulated services, logs, and incidents.
- Source IDs and structured outputs.
- Deterministic priority calculation.
- Human-reviewed recommendations.

### Out of scope
- Production infrastructure access.
- Real customer or employee data.
- Production write operations or remediation.
- Ticket creation/closure.
- Authentication and multi-tenant deployment.
- Microservices, Kubernetes, or message queues.
- Multi-model routing.

## Agent contracts

### Knowledge Investigator
Input: incident context (`incident_description`, optional `service_name`, optional `error_code`).
Output: `knowledge_findings[]`, each with `document_id`, `source`, `matched_terms`, `summary`, and `relevance`.

### System Analyst
Input: incident context.
Output: `service_status`, `matching_incidents[]`, `log_analysis`, `source_ids`, and `limitations`.

### Resolution Advisor
Input: incident context plus findings from both investigators.
Output: `possible_causes[]`, `recommended_steps[]`, `impact`, `urgency`, `priority`, `escalation_recommended`, `rationale`, `confidence`, and `missing_information[]`.

### Supervisor
Input: incident description.
Output: validated final report and execution metadata (which agents/tools succeeded or failed).

## Priority matrix

Use a transparent deterministic matrix. The LLM may explain the result but must not override the function.

| Impact \ Urgency | Low | Medium | High |
|---|---|---|---|
| Low | P3 | P3 | P2 |
| Medium | P3 | P2 | P1 |
| High | P2 | P1 | P1 |

This is a teaching/demo policy, not a universal ITIL policy. Explain that real organizations should configure their own matrix.

## Acceptance criteria

- Every scenario in `data/incidents/evaluation_cases.json` can be run.
- Tool inputs and outputs are validated.
- Every cited document/incident ID exists in the dataset.
- The report labels hypotheses and observations separately.
- Unknown service and no-match cases do not cause fabricated findings.
- Contradictory evidence is explicitly surfaced.
- Tool errors are returned as errors/limitations, not silently converted into success.
- The output clearly labels simulated sources.

## First-version scope

The first run uses error-code matching for retrieval and calls tools directly from the agent nodes. Structured output validation and vector search come later, so the related acceptance criteria are not yet met.
