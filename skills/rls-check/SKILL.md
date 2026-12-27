---
name: rls-check
description: Use when an app or agent touches a multi-user database, especially Supabase/Postgres.
---

# Check database row-level security

Use when an app or agent touches a multi-user database, especially Supabase/Postgres.

## Steps

1. Every table with user data has row-level security enabled.
2. Policies filter by the authenticated user, not by a client-supplied id.
3. Test as user A trying to read user B rows. Expect zero.
4. Service-role keys never reach the browser or the agent prompt.
5. Public tables are a decision, written down, not an accident.

## Output

RLS report: table, RLS on/off, policy, cross-user test result.

## Rules

- Evidence over opinion: quote the config, log, or test result.
- Never print secrets. Mask them.
- If a check cannot run, say so. Unverified is not passed.
