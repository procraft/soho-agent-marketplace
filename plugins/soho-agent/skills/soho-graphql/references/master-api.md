# Delegated native Master GraphQL

Use only with explicit MASTER consent and live master-graphql.v1/masterTools. The selected school establishes native Master context, not a one-org data perimeter. Source/package availability is not backend readiness. Each call checks current profile/capability; native employee ACL and delegation identity/global/credential boundaries remain authoritative. This is not a separate certified read-only permission engine.

## Connection and permission

Native owner OAuth remains soho.connections.manage. With master-query.v1, soho.master.read enables schema, validation and all permitted Queries. Mutation also requires soho.master.write. Queries can create records or start work even without Mutation access. Older backends require both scopes for Master data operations. Use grantedScopes and masterTools from soho_context. Metadata credentials may be downscoped.

For explicit school selection use soho_connect with current session/revision, action connect/switch and accessProfile MASTER. Follow [School permissions](../../soho-connect/SKILL.md#school-permissions-and-write-consent) for capability checks and the explicit requiredWriteAccess value, including replacement links. Verify school, profile and required scopes. If requestedAccessSatisfied is false, follow [Browser decision](../../soho-connect/SKILL.md#browser-decision) to show controlUrl and controlExpiresAt before waiting once. Never repeatedly select an insufficient grant.

Authenticated school/actor/grant/context/endpoint wrapper overrides are unavailable. Native GraphQL BUSINESS arguments such as orgId/orgScope and related-school IDs are allowed when the schema and current employee rights permit. Stock network/shared wallets, branches, configured role propagation, catalog/learning/background jobs and shared Human/MasterProfile operations retain native business semantics, including authorized effects in other schools. An orgId mismatch alone is not a reason to refuse them. This does not switch the authenticated chat context: use connect/switch for that. Global account/auth management, transferable login credentials and AgentAccess control-plane operations remain unavailable. Live support identity/deadline/revocation and real domain ACL still apply.

## Discovery and documents

- soho_master_graphql_schema view catalog with first/after: bounded root catalog/policy/pagination.
- view types with typeNames (when advertised): 1–20 distinct names, one ordered data.schema.types array under one fingerprint. Prefer this to a sequence of single-type calls. Split oversized batches. Stop on RATE_LIMITED and respect retryAfter in seconds.
- view type with typeName: current type, arguments, input fields/enums and recursive type references.
- Use the catalog's actual root coordinates. A query may start at `Root`. Do not assume a type named `Query`. Follow returned type references after unwrapping lists and non-null wrappers. Select scalars and enums as leaves, objects with subfields and unions through appropriate fragments. A name ending in Label does not establish a scalar.
- If a type batch fails validation because a name is unknown, inspect the nearest known parent with view type. Rebuild the batch from confirmed names only. For a costly group tree, page through IDs and parent links first, then fetch settings in small ID batches. Check for missing IDs before writing.
- view sdl/introspection: full projection within caps; use catalog/type on size error.
- soho_master_graphql_validate: contextId, document, variables, operationName, expectedSchemaSha256 and executionChannel query/mutate. It runs no domain resolvers and reserves no ACL.
- soho_master_graphql_query: exactly one named AST Query. Native side effects may occur. Never replay automatically.
- soho_master_graphql_mutate: exactly one named AST Mutation with one expanded root. Full delegated scopes required; no automatic replay.

OperationName matches the sole named operation; subscriptions are unavailable. Backend validates/coerces real variables and expanded aliases/fragments/directives with native depth15 and bounded cost. Query can contain several roots within limits; several calls do not form a transaction. Use variables for business data.

Valid backend envelopes carry extensions.masterContractVersion (1.0.0), schemaSha256 and request ID. Hash represents canonical complete projected schema, actual restrictions and limits, consistent across views; it is not a purity proof or ACL/revision lock. Validate/query/mutate require it as expectedSchemaSha256. Mismatch is pre-execution rejection: refresh discovery/validation but never automatically repeat an operation that might already have begun.

Policy reports allDataRequiresWriteConsent:false with master-query.v1 and true on older backends. Both policies require queryMayHaveSideEffects:true and singleMutationRoot:true. authorityPolicy native-master-context-1 identifies native-context semantics and is part of schema identity when returned. Optional knownSideEffect:true only marks confirmed effects; absence does not prove pure. Optional delegationDenied (global_account, agent_control_plane, global_effect) records a known restriction; absence is not employee permission. corpApiToken and equivalent credential paths are excluded through any tool. There is no per-field requiredExecutionChannel rule: tool follows the AST type.

## Construct useful support operations

Start from the requested outcome, discover a suitable root and inspect actual input/output types. Resolve entity identity before acting. Inspect actual list pagination/cursors; null, permission error and empty list differ. Relay IDs, numeric UIDs and string content-item UIDs are not interchangeable. Keep data selections and verification small; an arbitrary native Query is not guaranteed effect-free.

For content/settings use complete current data and supported input conversion. Output-only/computed/union fields are not automatically inputs. Nullable/omitted values do not imply PATCH semantics; omission can clear/replace state. Preserve unrelated fields/order/settings/assessment variants. Use existing revision/optimistic-lock inputs where present: read-back alone does not prevent concurrent overwrite.

Validation diagnostics retain safe schema identifiers, suggestions, locations and codes without reflecting private variable/exception values. valid:true means structural/coercion/bounds checks passed without domain resolvers, not that subsequent execution must succeed. Respect runtime limits; do not bypass them with unbounded parallel calls. Full consent is not permission to invent unrelated effects beyond the user's request.

### Repair rejected documents before execution

Use optional diagnostics when present. On older deployments inspect the smallest relevant schema types and narrow the validation document. Keep private values out of reports.

- GRAPHQL_PARSE_FAILED: check locations and repair syntax.
- GRAPHQL_VALIDATION_FAILED: inspect the indicated typeName, fieldName and argument definitions. Use suggestions only after confirming the named type. For selection=subfields inspect expectedType and select the needed nested fields. For selection=leaf remove the nested selection. Check variable types.
- GRAPHQL_COERCION_FAILED: follow the path including list indices (a `*` can mean an unknown index), compare expectedType and reason with the input schema. Correct the mapping before validating more rows. Never use a mutation to probe input types.
- GRAPHQL_BOUNDS_EXCEEDED: compare limit, actual and maximum. For cost, remove unrelated selections and reduce nested lists by resolving a narrower node. Smaller result sets alone may leave static cost unchanged. For depth, shorten the path. For size, reduce the document or variable batch. Split reads only where they can be correlated safely. Preserve required replacement inputs and one mutation root.
- MASTER_OUTCOME_UNKNOWN: a reason can guide investigation but cannot prove that nothing ran. Follow recovery below.

## Outcomes and recovery

HTTP200 is insufficient. BOTH Master data channels report extensions.executionOutcome:

- completed: full GraphQL response without errors; no guarantee of general atomicity, exactly-once or completed background/provider work.
- not_started: confirmed pre-execution rejection; no domain resolver started.
- unknown: execution may have started; errors/partial/timeout/cancellation/malformed/oversized response cannot prove no changes.

No automatic retry of Query OR Mutation after unknown, auth refresh, schema refresh or transport failure. Keep the outer MCP requestId separate from extensions.requestId on a backend envelope or backendRequestId on an incomplete reply and each recorded dataCalls entry. Missing transport responses may lack a backend ID. Neither ID authorizes another dispatch. Preserve minimal nonsecret intent, target IDs, hash, request ID and necessary document/variables in a user-approved safe checkpoint. Reconcile with the smallest suitable check in the original school, acknowledging that readback itself may have native effects. Ambiguous recovery requires a new explicit decision with possible duplicate/partial-effect consequences. Partial data cannot support replacing writes.

### Tracked mutations

When masterTools advertises `soho_master_graphql_outcome`, record a fresh lowercase UUID v4 **before** each dispatch. Supply it as top-level `attemptId` to `soho_master_graphql_mutate` or `tools.soho.mutate`. Omit it from validate, GraphQL variables and Query. For batches use the [local journal](batches.md#local-journal). Without a supplied ID the new service assigns one, which can be lost with the whole reply.

After interruption call `soho_master_graphql_outcome({contextId, requestId: attemptId})` in the same live binding with write access. For a received response use its backendRequestId or extensions.requestId, never the outer MCP trace ID. Check promptly, within 24 hours and the grant lifetime.

- completed → verify the requested business effects. Late completion may follow a timeout.
- not_started → the tracked attempt did not start. Correct the cause before planning any new action.
- pending, unknown, unavailable, failed lookup or unsupported tool → keep the step unresolved and reconcile actual state. Do not poll in a loop or replay.
- attemptConflict → the ID was already used. Never attribute a prior result to a different payload. Compare the original plan and the actual target before any new decision.

For lesson files use the separate [upload workflow](../../soho-learning-lessons/references/files.md). A file row/URL or content update alone does not establish uploaded bytes, processing, editor compatibility or a finished course transfer.
