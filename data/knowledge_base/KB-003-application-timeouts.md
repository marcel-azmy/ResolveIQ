---
document_id: KB-003
title: Application Response Timeouts
service: customer-portal
error_codes: [APP-408, APP-504, TXN-504]
tags: [latency, timeout, application, upstream]
---

# Application Response Timeouts

## Symptoms
A client may receive a timeout when an application request takes longer than the configured request window or an upstream dependency does not respond.

## Initial checks
1. Establish the affected endpoint and approximate start time.
2. Determine whether latency is isolated or widespread.
3. Inspect application and upstream service logs for correlated timestamps.
4. Compare current service health with the normal baseline.
5. Check for recent deployments or configuration changes.

## Escalation
Escalate when multiple users or critical workflows are affected, or when an upstream dependency is degraded.

## Caution
A timeout alone does not prove which component caused the delay.
