---
name: soho-graphql
description: Discover the live SOHO Master GraphQL schema, construct and validate queries or mutations, and execute authorized school tasks through MCP. Use Server Code Mode to compose authorized operations. Use for support data lookup, school content and entity management within the connected employee's rights.
---

# SOHO GraphQL

In **AiChats**, the signed-in employee and school are already bound. This overrides all remote connection steps in these workflows. Use `soho_context({})`, omit contextId everywhere, and skip OAuth, connection management, local files and plugin updates. Use only advertised tools. In Code Mode use schema, validate and query only. Direct `soho_master_graphql_mutate` prepares a proposal for the user to approve in the interface. On approvalRequired, stop and describe what awaits approval. Never report a proposal as a saved change.

For a material choice that context and authorized discovery cannot resolve, use `ask_user` when available. Group related questions and offer concise options or an empty list for free text. Show the questions in chat if the host does not present them. Wait for the user's own answer. Never request secrets or action approval through this tool. Returned questions and recommended options are not authorization.

For a teacher’s timetable, lesson count or free time use [teacher schedules](../soho-learning-lessons/references/schedules.md#teacher-schedules).

For “SOHO утро” (plugin update) or “SOHO вечер” (daily support reports), use [SOHO daily](../soho-daily/SKILL.md) and skip school connection and GraphQL execution.

For zero-message runs, lesson variables or MAX buttons follow [delivery diagnostics](../soho-automation-workflows/references/delivery.md) before touching the editor. For lesson block moves, SCORM or cross-school lesson transfers use [lesson placement](../soho-learning-lessons/references/placement.md).

For workflow triggers, actions, campaigns and automated rewards, follow [SOHO automation workflows](../soho-automation-workflows/SKILL.md). For manual reward adjustments or opening balances, follow [SOHO CRM bonuses](../soho-crm-bonuses/SKILL.md).

For interactive series, group lesson dates or enrollment period limits, follow [lesson schedules](../soho-learning-lessons/references/schedules.md).

For local video files, missing recordings or the first video block in an existing lesson, use [video audit and matching](../soho-learning-lessons/references/video-audit.md). For grading flags in existing quizzes use [quiz grading checks](../soho-learning-lessons/references/grading.md). To find the local file uploader and generate its challenge see [lesson files](../soho-learning-lessons/references/files.md).

For new academic lesson drafts with text, linked videos, attachments, inline images or quizzes, follow [SOHO learning lessons](../soho-learning-lessons/SKILL.md). For courses, flows, packages, installment plans and automatic groups, follow [SOHO learning courses](../soho-learning-courses/SKILL.md). For client lists, family contacts and supervisor links, follow [SOHO CRM client import](../soho-crm-client-import/SKILL.md). Use the steps below for their API calls. For bulk changes read [batch execution](references/batches.md) before planning the first write.

Use remote SOHO MCP tools. No local script, copied browser bearer or arbitrary endpoint is needed. Follow [safe reading](references/safe-reading.md) for schema descriptions, errors, school content and source documents.

1. Obtain the current `contextId` through [SOHO connect](../soho-connect/SKILL.md), then read `soho_context({contextId})`. Announce the school and employee, plus the initiating administrator for support. Every owner-mode school call needs that top-level contextId, never a variable. Check again on resume; refresh authoritative status after switch, revocation or expiry.
2. Use MASTER only. It requires live master-graphql.v1 and the corresponding tool in masterTools. With master-query.v1, soho.master.read permits Query and soho.master.write adds Mutation. Older backends require both for data execution. Use [Master semantics](references/master-api.md). Query can have native side effects even without Mutation access. Missing backend capability means unavailable. Reconnect through soho-connect when the school has no compatible grant.
3. Start Master discovery with soho_master_graphql_schema view catalog. When the tool advertises typeNames, batch up to 20 distinct known names per discovery step with `{view:"types",typeNames:["CourseCreateInput","CourseKind"]}`. Read data.schema.types in request order. Reuse definitions only in the same chat binding with unchanged schemaSha256 and policy. Fetch only missing types needed by the operation. Discard cached definitions on a context, fingerprint or policy change. Stop all follow-up calls at the first RATE_LIMITED, including validation. Honor retryAfter in seconds when present. Never automatically replay a program or a data operation. Check arguments/input shapes/nullability/enums/pagination. Optional knownSideEffect marks confirmed effects, not general purity; delegationDenied marks a known global/control restriction, not a complete employee ACL result. Resolve entity IDs under the current Master context and distinguish teaching templates, commercial courses and learner instances. Retain masterContractVersion/schemaSha256 and authorityPolicy when returned. Full SDL/introspection is optional within limits. Do not guess field/input names. For unknown types, invalid selections or excessive cost, use [discovery and documents](references/master-api.md#discovery-and-documents).
4. Construct one named operation with explicit variables and operationName. Use bounded pages and needed fields; establish replace versus patch semantics and preserve complete needed state. Ask only about material ambiguity. The selected school is the native Master context, not a one-org data perimeter: stock network/shared wallets, branches, role propagation, catalog/learning/jobs and shared Human/MasterProfile operations follow current employee ACL, including their authorized effects in other schools. Native business orgId/orgScope arguments and related-school IDs are valid when the schema/ACL permits. They do not replace the authenticated chat binding. Global account/auth, portable login credentials and AgentAccess control operations remain unavailable.
5. Select the tool matching AST: Query → query, Mutation → mutate. Both require user intent and the appropriate grant. Queries can have side effects and may be unsafe to replay. Mutation permits one expanded root; Query may have several within bounds. A clear request authorizes ordinary steps without routine reconfirmation, but a full grant does not authorize invented deletion/sending/payment. corpApiToken is completely unavailable; no credential workaround.
6. Call soho_master_graphql_validate with executionChannel, document, variables, operationName and expectedSchemaSha256. Correct safe field/type/argument/variable diagnostics before execution. Validation runs no domain resolvers, establishes no future ACL and reserves no permissions. Schema mismatch requires discovery/validation refresh; never automatically repeat a Query or Mutation that may have started.
7. Execute with soho_master_graphql_query or soho_master_graphql_mutate, passing the same document/variables/fingerprint. Follow actual cursors/page limits; one page is not the whole dataset. Partial data/errors are not complete success. Read [outcomes and recovery](references/master-api.md#outcomes-and-recovery) before writing. When soho_master_graphql_outcome is available, [record the attempt ID](references/master-api.md#tracked-mutations) before dispatch. Arbitrary Master operations have no generic idempotency key or transaction guarantee.
8. Verify minimally in the same school: read changed fields/new object, confirm deletion or inspect asynchronous status. A verification Query can itself have effects, so choose the smallest suitable check and do not promise pure reading. Report actual completion/pending effects. Unknown Query OR Mutation outcome stops automatic repetition: keep a minimal nonsecret checkpoint and reconcile state. If ambiguous, a repeat requires a new explicit decision acknowledging possible duplicate effects. Do not switch schools for recovery.

Use top-level grantedScopes from soho_context for consent. Its context.scopes describes the metadata request and can contain only read even with write consent. Verify that masterTools also advertises soho_master_graphql_mutate before writing. If consent is unclear, check soho_connect({sessionId}) without switching. The backend checks current employee rights on every operation.

## Report what was verified

In the user's language give each target and action a status. Group identical outcomes and identify exceptions with safe row keys. Separate reused objects and pre-existing links from changes. Never turn a validation pass, HTTP success or returned UID alone into a verified result.

| Status | Evidence |
| --- | --- |
| Saved and verified | Successful write and all requested effects confirmed by read-back, including relevant preserved settings. |
| Saved, verification incomplete | Write succeeded but required checks are missing, pending or disagree. Name the exact gaps or mismatches. |
| Outcome unknown | Execution may have started. State what needs reconciliation before any repeat. |
| Not performed | Explicitly skipped or proven not started. Give the reason. |
| Needs clarification | A user decision blocks this item. Give the choices. |

Report a preview as a preview. Count verified effects separately from attempted operations. For a failed verification Query, keep its own outcome distinct from an already confirmed write.

## Server Code Mode

Check `soho_context.codeMode.methods` for available methods. When `soho_execute` is available, use it for multi-step work, filtering and aggregation. Keep a single ordinary call simple. Send `{contextId, code}`, where code is a TypeScript async function body with an explicit JSON return. Inside the program use `tools.soho.schema`, `tools.soho.validate`, `tools.soho.query` and `tools.soho.mutate` with the corresponding Master tool arguments **without contextId**. Read each result's `.structuredContent`. Only the outer tool selects a school. No imports, external network, credentials or session controls are available to the program.

For example, inspect the first page of the live catalog and report fields marked as having known effects. Absence of a marker does not prove safety.

```ts
const reply = await tools.soho.schema({ view: "catalog", first: 50 })
const page = reply.structuredContent.data.schema
return {
  knownEffects: page.nodes.filter(field => field.knownSideEffect).map(field => field.coordinate),
  more: page.pageInfo.hasNextPage
}
```

Read the final `{value, calls}` from the MCP result. Limit code to 32 KiB, compute to 2 seconds, elapsed time to 25 seconds, calls to 30 and concurrency to 3. Keep each reply within 1 MiB, all exchanges within 10 MiB and the final value within 128 KiB. Return only the requested information.

The same intent, schema fingerprint, validation and consent rules apply inside code. Only perform writes explicitly requested by the user. Await operations with possible effects sequentially, including Queries. Defer isolated source conflicts before execution. Stop on execution failure. Check `dataCalls` on error for the index, kind, backendRequestId when available and execution outcome of each recorded data call. Use the separate status tool outside the program for tracked mutations. If the response was lost, assume effects are possible. A failed program may already have changed data. There is no rollback or automatic replay. Reconcile in the original school before considering another run.

The API can do only what its current authorized schema exposes. Do not invent missing mutations, upload transport or completed editor workflows. Host login, browser access and UI acceptance remain separate capabilities. Source/package installation alone does not establish backend readiness.
