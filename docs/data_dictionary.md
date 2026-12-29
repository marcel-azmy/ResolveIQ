# Data Dictionary

All records in this starter dataset are fictional and created for software testing.

## Identifier conventions

- `KB-###`: knowledge-base article.
- `INC-###`: historical incident.
- `CASE-###`: evaluation scenario.
- `LOG-###`: simulated log event.

IDs are stable references. Do not reuse an ID for a different record.

## Knowledge articles

File format: Markdown with front matter.

| Field | Type | Meaning |
|---|---|---|
| `document_id` | string | Stable KB identifier |
| `title` | string | Article title |
| `service` | string | Main service |
| `error_codes` | list[string] | Error codes discussed |
| `tags` | list[string] | Retrieval tags |
| `content` | Markdown | Article body |

## Historical incidents (`historical_incidents.json`)

| Field | Type | Meaning |
|---|---|---|
| `incident_id` | string | Stable historical case ID |
| `error_code` | string | Error code |
| `service_name` | string | Affected service |
| `summary` | string | Brief symptom summary |
| `known_cause` | string | Cause recorded in this fictional case |
| `resolution` | string | Historical resolution |
| `source` | string | Must be `simulated` |

## Service status (`services.json`)

| Field | Type | Meaning |
|---|---|---|
| `service_name` | string | Service identifier |
| `status` | enum | `healthy`, `degraded`, `down`, `unknown` |
| `response_time_ms` | integer/null | Simulated response time |
| `last_checked` | ISO 8601 string | Simulated check time |
| `source` | string | Must be `simulated` |

## Sample logs (`sample_logs.json`)

| Field | Type | Meaning |
|---|---|---|
| `log_id` | string | Stable event ID |
| `timestamp` | ISO 8601 string | Fictional event timestamp |
| `service_name` | string | Service that emitted the event |
| `level` | enum | `INFO`, `WARNING`, `ERROR` |
| `error_code` | string/null | Associated error code |
| `message` | string | Fictional log message |
| `source` | string | Must be `simulated` |

## Evaluation cases (`evaluation_cases.json`)

| Field | Type | Meaning |
|---|---|---|
| `case_id` | string | Stable test case ID |
| `incident_description` | string | Text supplied to the agent |
| `expected_service` | string/null | Expected service extraction |
| `expected_error_code` | string/null | Expected error extraction |
| `expected_document_ids` | list[string] | Relevant article IDs |
| `expected_incident_ids` | list[string] | Relevant historical case IDs |
| `expected_priority` | string | Expected deterministic priority |
| `expected_behaviour` | list[string] | Behaviour to check in evaluation |

Do not pass `expected_*` fields to the agent during evaluation. They are evaluation ground truth, not runtime context.

## Tool lookup rules (first version)

- Historical incidents and articles are matched on `error_code`.
- Logs are filtered by `service_name`, then optionally by `error_code`.
- An undocumented code returns `KB-005`.
