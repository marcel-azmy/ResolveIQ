# ResolveIQ — M1 Working Session

Use this checklist before starting implementation. The starter dataset is intentionally small; edit it as you validate the project definition.

## A. Confirm the product boundary

- [ ] Primary user: IT support engineer.
- [ ] Main job: collect and reconcile evidence for an incident.
- [ ] Output: structured, traceable investigation report.
- [ ] Human remains responsible for decisions and remediation.
- [ ] All current data is fictional/simulated.

## B. Confirm the first five scenarios

| Case | Scenario | What this tests |
|---|---|---|
| CASE-001 | TXN-504 transaction timeouts | Normal evidence path |
| CASE-002 | AUTH-503 login failures | Conflicting current vs historical evidence |
| CASE-003 | APP-408 portal slowness | Medium impact/urgency |
| CASE-004 | SVC-503 reporting unavailable | High impact and escalation |
| CASE-005 | Unknown ZXQ-777 code | Missing context and no fabricated diagnosis |

## C. Data consistency checks

- [ ] Every `expected_document_ids` value exists as a Markdown article.
- [ ] Every `expected_incident_ids` value exists in `historical_incidents.json`.
- [ ] Every service referenced by a case exists in `services.json`, unless the case intentionally omits the service.
- [ ] Log service names match the service dataset.
- [ ] All simulated records have `"source": "simulated"`.
- [ ] Evaluation-only `expected_*` fields are not passed to the agent at runtime.
- [ ] No real company, customer, employee, credential, or personal data is present.

## D. Priority policy

For this demo only:

| Impact \ Urgency | Low | Medium | High |
|---|---|---|---|
| Low | P3 | P3 | P2 |
| Medium | P3 | P2 | P1 |
| High | P2 | P1 | P1 |

If impact or urgency is unknown, return `unknown` and ask for the missing information. Do not guess.

## E. Git workflow for M1

From the repository root:

```bash
git status
git add README.md docs data .gitignore .env.example requirements.txt
git commit -m "docs: define ResolveIQ MVP and add starter dataset"
git push
```

If you have not connected the GitHub remote yet, create an empty GitHub repository, then run:

```bash
git remote add origin https://github.com/<YOUR_USERNAME>/ResolveIQ.git
git push -u origin main
```

## M1 definition of done

M1 is complete when you can explain:
1. who the system helps;
2. what problem it solves;
3. what each of the three specialist agents contributes;
4. what the system deliberately does not do;
5. how the five test scenarios exercise normal, conflicting, unavailable, and unknown-evidence cases.

Do not start building agents until these points and the dataset references are reviewed.
