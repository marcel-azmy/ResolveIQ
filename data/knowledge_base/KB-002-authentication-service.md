---
document_id: KB-002
title: Authentication Service Login Failures
service: authentication-service
error_codes: [AUTH-401, AUTH-503]
tags: [authentication, login, identity, access]
---

# Authentication Service Login Failures

## Symptoms
Users may be unable to sign in because of invalid credentials, token validation problems, or authentication-service availability issues.

## Initial checks
1. Determine whether one user or many users are affected.
2. Distinguish `AUTH-401` authentication failures from `AUTH-503` service availability errors.
3. Check authentication-service health.
4. Review recent identity configuration changes and relevant error logs.

## Escalation
Escalate widespread failures or an unavailable authentication service to the identity support team.

## Caution
Never ask users to share passwords or authentication tokens.
