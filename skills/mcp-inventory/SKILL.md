---
name: mcp-inventory
description: Use when a team connects MCP servers or any tool plugins to agents.
---

# Inventory MCP servers and their risk

Use when a team connects MCP servers or any tool plugins to agents.

## Steps

1. List every server: name, owner, transport, tools exposed.
2. Rate each tool: read, write, destructive, network, secrets.
3. Remove servers nobody owns or nobody uses.
4. Pin versions; review updates like code, not like content.
5. Re-inventory monthly. Shadow servers are the risk.

## Output

MCP inventory table with risk rating per server and owner.

## Rules

- Evidence over opinion: quote the config, log, or test result.
- Never print secrets. Mask them.
- If a check cannot run, say so. Unverified is not passed.
