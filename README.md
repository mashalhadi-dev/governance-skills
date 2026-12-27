# governance-skills

**Six copy-paste skills that teach your coding agent AI governance and security — audit, tool permissions, prompt-injection tests, RLS checks, agent offboarding, MCP inventory.**

Skills collections are the fastest-growing repos on GitHub. Governance is the empty shelf. This fills it.

## Use it in one minute

```bash
git clone https://github.com/mashalhadi-dev/governance-skills
cp -r governance-skills/skills/* your-project/.agents/skills/
```

Then ask your agent: *"Run the agent-audit skill on this repo."*

No install, no API key, no lock-in. Plain Markdown you own.

## The skills

| Skill | What it catches | Output |
|---|---|---|
| [agent-audit](skills/agent-audit/SKILL.md) | Silent tool failures, secrets in logs, unlogged actions | Pass/fail audit with evidence |
| [tool-permission](skills/tool-permission/SKILL.md) | Agents inheriting human permissions | Permission matrix |
| [prompt-injection-test](skills/prompt-injection-test/SKILL.md) | Data turning into commands | Injection test table |
| [rls-check](skills/rls-check/SKILL.md) | Public tables, cross-user data leaks | RLS report |
| [agent-offboarding](skills/agent-offboarding/SKILL.md) | Access nobody revoked | Revocation checklist |
| [mcp-inventory](skills/mcp-inventory/SKILL.md) | Shadow MCP servers | Risk-rated inventory |

## Demo

```bash
python3 scripts/validate_skills.py
# OK: 6 skills, all frontmatter valid, all sections present
```

Example output from `rls-check` on a real-shaped project: [examples/rls-check-output.md](examples/rls-check-output.md)

## Why bookmark this

- **One minute to use.** Copy a folder, ask your agent.
- **Evidence rule built in.** Every skill demands proof, not vibes: quote the config, log, or test.
- **The gap nobody covers.** Thousands of skills teach agents to code faster. Almost none teach them to act safely.
- **Grows by PR.** One skill per PR, same format, validator included.

## Format

Each skill is one `SKILL.md` with `name` + `description` frontmatter, steps, output shape, and rules. Works with any agent that reads Markdown skills.

## Contributing

Add a skill folder under `skills/`, run the validator, open a PR. Governance, security, evals, audit — if it stops an agent from doing quiet damage, it belongs here.

## License

MIT
