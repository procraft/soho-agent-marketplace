# Batch execution

Use [SOHO GraphQL](../SKILL.md) for every call and [recovery](master-api.md#outcomes-and-recovery) on interruption. A batch is a workflow in this conversation. It has no server job, rollback or automatic resume.

1. Build a working list before writes. Keep source key, target ID if known, action, prerequisite keys, planned call order, outcome, verified fields and safe issue code per step. Deduplicate by resolved target and action. Group overlapping writes together, including repeated people and multiple flows of one tariff. A conflict blocks dependent steps too.
2. Preview distinct creates, updates, reuses, links, exclusions and decisions needed. Resolve choices together. While waiting, only process independent work already authorized if the user permits partial progress. For an all-or-nothing request, explain the lack of a transaction and do not start separate mutations.
3. Run small sequential chunks. Budget for discovery, validation, writes and verification. For independent targets with a common bounded verification query, validate and mutate each sequentially, then validate and read the whole chunk by ID before dispatching more. Four such changes take 10 calls instead of 16. Match by ID, never by returned order. Check each immediately if the next step depends on it. Reduce the chunk for latency or size. Record results between chunks. Keep business values in variables, never interpolate spreadsheet cells into code or GraphQL.
4. Validate the exact variables for each item. On a known isolated source issue or confirmed item-specific input rejection before execution, record it and continue independent items. A failed tool or program, shared shape error, rate limit, consent or context change, unknown outcome or unexpected response stops execution. Do not catch and ignore exceptions. Stop at the first RATE_LIMITED even during validation.
5. After each completed mutation require the expected target and verify its effects. Keep dependent steps blocked until confirmed. On interruption match recorded data calls against the planned sequence. Missing replies after dispatch may mean effects occurred. Recheck context, live state and prerequisites before building a new list of outstanding steps. Never automatically replay the program or a possibly executed operation.
6. [Report by action](../SKILL.md#report-what-was-verified) with separate totals for source rows, unique targets and verified changes. Do not put secrets, raw contacts, full payloads or context selectors in the report.

## Checkpoints for long runs

Keep the working list outside the disposable program. Use a user-approved private checkpoint when available, otherwise return compact progress in the conversation between chunks. Before each chunk record the source revision, intended school, safe row keys, target IDs and ordered actions. Mark the dispatched chunk pending. Return per-item outcomes and verification differences, including available nonsecret request IDs and call indices on failure. Never persist credentials, selectors, personal data or raw source rows.

After a reset, reconcile every pending or unaccounted target, including later items in a lost chunk. A last successful index cannot identify gaps. If the checkpoint or source mapping is unreliable, compare the entire scope. Separate matches, conflicts, possible prior writes and proven unsent work. Resume only authorized outstanding work under the recovery rules. A product's presence does not verify its tariff, just as a series ID does not verify its lessons.

### Local journal

For a long batch on a POSIX host with Python 3 and an approved private directory (0700), use the offline [checkpoint helper](../scripts/checkpoint.py). Prepare a private `plan.json` in that directory. Regenerate it from the current source, verified school and agreed mapping on resume. The revision is the lowercase SHA-256 of the source and agreed actions, including resolved IDs and intended values. Keep the actual business data outside the plan. Example with a synthetic digest:

```json
{"school":1,"revision":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa","steps":[["r1",["t1"]],["r2",["t2"]]]}
```

Assign stable ordinal aliases `r1`… to source steps and `t1`… to distinct target/action pairs, including planned creates. Reuse an alias for the same pair across rows. Supply **all** candidate aliases for each step. Empty or multiple candidates, duplicate steps and shared target/actions block initialization. Resolve identity conflicts first. For two explicitly approved subgroup links use two steps with distinct target/action aliases. Fold duplicate rows into one agreed change. The helper validates the mapping, it cannot infer identity from names.

From the skill directory, with `JOB` pointing to that private directory, run each command at the indicated stage:

```sh
python3 -I -B scripts/checkpoint.py "$JOB/run.sqlite" init < "$JOB/plan.json"
# Immediately before dispatching this chunk, require a successful pending commit.
python3 -I -B scripts/checkpoint.py "$JOB/run.sqlite" pending r1 r2 < "$JOB/plan.json"
# Set R1 to attemptIds.r1 from this pending result.
# Only after confirmed write success for r1, then matching read-back.
python3 -I -B scripts/checkpoint.py "$JOB/run.sqlite" saved "r1=$R1" < "$JOB/plan.json"
python3 -I -B scripts/checkpoint.py "$JOB/run.sqlite" verified "r1=$R1" < "$JOB/plan.json"
# After interruption, r2 remains pending. Check its live effect before proceeding.
python3 -I -B scripts/checkpoint.py "$JOB/run.sqlite" status < "$JOB/plan.json"
```

Each `pending` commit generates a fresh UUID v4 per step and returns the map `attemptIds`. Only when `soho_context.masterTools` includes `soho_master_graphql_outcome`, pass the corresponding UUID as a top-level `attemptId` to `soho_master_graphql_mutate` or to the nested `tools.soho.mutate` call. Keep it outside GraphQL variables and validation. Never reuse an ID or pass it to Query.

On interruption, `status` returns the latest IDs of pending and saved steps. For each tracked mutation sent with an ID, check `soho_master_graphql_outcome({contextId, requestId: attemptId})` in the same authorized context before business read-back when available. A pending, unavailable or unknown outcome never permits replay. Even completed requires business read-back. If an ID was never sent or is missing from an older journal, reconcile from live data without inventing one.

Run `init` once per new plan. Never replace a lost journal to continue. Only mark `verified` after comparing all requested effects. For a pending step with a matching read-back, record the match without attributing the write to this run unless confirmed. For `saved`, `verified` and `not-started`, supply each step as `key=UUID` from the exact attempt being reconciled, even when the server does not support tracking. Never attach an old reply to the latest UUID. Missing or stale IDs block the entire transition. Only use `not-started "r2=$R2"` for a proven unsent call or authoritative `not_started`. Absence on read-back is insufficient. Leave unresolved steps pending. Pending and saved steps block new dispatches. Stop on any helper error. The journal stores a plan digest, step aliases, attempt IDs and states locally. It never calls MCP, grants permission or retries work.

Example: A and B share a disputed recipient, C is independent. Hold A and B together, process authorized C. If C's creation succeeds but its follow-up link returns unknown, reconcile the link by IDs. Never create C again to recover the link.
