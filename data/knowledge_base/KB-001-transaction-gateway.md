---
document_id: KB-001
title: Transaction Gateway Timeout Troubleshooting
service: transaction-gateway
error_codes: [TXN-504]
tags: [transactions, timeout, gateway, latency]
---

# Transaction Gateway Timeout Troubleshooting

## Symptoms
The application may report `TXN-504` when a transaction request does not receive a response from the transaction gateway within the configured request window.

## Initial checks
1. Confirm whether the issue affects one user or multiple users.
2. Check the transaction-gateway service status using the approved monitoring source.
3. Review gateway timeout and upstream connectivity logs.
4. Compare the start time of the errors with any recent deployment or configuration change.

## Escalation
Escalate to the payment-platform support team when multiple users are affected, the gateway is degraded or unavailable, or the issue persists after the approved checks.

## Caution
Do not retry or replay financial transactions blindly. Follow the organization's transaction reconciliation procedure. This fictional article is guidance for the ResolveIQ demo only.
