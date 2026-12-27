---
name: agent-audit
description: Use when reviewing an agent, its tools, prompts, logs, or deployment for governance and security gaps.
---

# Audit an agent before it ships

Use when reviewing an agent, its tools, prompts, logs, or deployment for governance and security gaps.

## Steps

1. List every tool the agent can call and what each tool can change.
2. Trace one request end to end: input, tool calls, approvals, output, log.
3. Flag silent failures: empty results, swallowed errors, retries without limits.
4. Check secrets: never in prompts, logs, or tool arguments.
5. Write findings as risk, evidence, fix. No evidence, no claim.

## Output

Audit report with pass/fail per check and the exact log line or config that proves it.

## Rules

- Evidence over opinion: quote the config, log, or test result.
- Never print secrets. Mask them.
- If a check cannot run, say so. Unverified is not passed.
