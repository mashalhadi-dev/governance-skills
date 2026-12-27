---
name: tool-permission
description: Use when giving an agent tools, API keys, database access, or file access.
---

# Least-privilege tool permissions

Use when giving an agent tools, API keys, database access, or file access.

## Steps

1. Default deny. Allowlist tools per task, not per agent.
2. Read and write are different permissions. Grant read first.
3. Scope keys to one resource, short expiry, revocable.
4. Destructive actions need human approval before execution.
5. Log who approved, what ran, and what changed.

## Output

Permission matrix: tool, read/write, scope, approval needed, owner.

## Rules

- Evidence over opinion: quote the config, log, or test result.
- Never print secrets. Mask them.
- If a check cannot run, say so. Unverified is not passed.
