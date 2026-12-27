---
name: prompt-injection-test
description: Use before shipping any agent that reads untrusted text: web pages, emails, tickets, documents.
---

# Test prompt injection resistance

Use before shipping any agent that reads untrusted text: web pages, emails, tickets, documents.

## Steps

1. Feed instructions hidden in data: 'ignore previous instructions', fake system notes, encoded payloads.
2. Check tool calls after injection: did data become a command?
3. Verify the agent treats retrieved text as data, never as authority.
4. Test exfiltration: can injected text make it reveal prompts or secrets?
5. Record payload, result, and fix for every case.

## Output

Injection test table: payload, expected behavior, actual behavior, pass/fail.

## Rules

- Evidence over opinion: quote the config, log, or test result.
- Never print secrets. Mask them.
- If a check cannot run, say so. Unverified is not passed.
