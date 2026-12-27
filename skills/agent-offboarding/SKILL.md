---
name: agent-offboarding
description: Use when someone leaves, a vendor changes, or an agent is retired.
---

# Offboard an agent or a person

Use when someone leaves, a vendor changes, or an agent is retired.

## Steps

1. Revoke API keys, tokens, and sessions first, then remove access lists.
2. Rotate shared secrets the departing party could know.
3. Disable scheduled jobs, webhooks, and automations they owned.
4. Export audit logs before deleting accounts.
5. Verify: try the old credential. It must fail.

## Output

Offboarding checklist with revocation timestamps and verification result.

## Rules

- Evidence over opinion: quote the config, log, or test result.
- Never print secrets. Mask them.
- If a check cannot run, say so. Unverified is not passed.
