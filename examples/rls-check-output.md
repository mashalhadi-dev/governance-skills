# Example: rls-check output

| Table | RLS | Policy | Cross-user test |
|---|---|---|---|
| profiles | on | `auth.uid() = id` | 0 rows leaked — pass |
| orders | on | `auth.uid() = user_id` | 0 rows leaked — pass |
| leadbot | **off** | none | **all rows readable — FAIL** |

Fix: enable RLS on `leadbot`, add owner policy, re-run cross-user test.
