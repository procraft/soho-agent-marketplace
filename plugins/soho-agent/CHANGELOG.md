# Changelog

## 0.2.27

- Share the current Markdown skills and their references with AiChats through a versioned internal catalog. Tool execution and permissions stay with the existing services.

## 0.2.26

- Prepare structured clarification questions with ask_user. The host can present choices or show them as text.
- Use the same Master discovery, validation and queries in AiChats and the remote plugin. AiChats uses the signed-in employee and prepares changes for separate approval. Count scheduled lessons once per lesson ID.

## 0.2.25

- Upload a prepared MP4 directly to the school's video provider with a lesson-specific authorization when the backend supports it. Verify the hosted video before linking it. Ordinary file upload limits stay unchanged.

## 0.2.24

- SOHO evening now packages the daily summary and diagnostics in one ZIP. It records personal skills used on SOHO tasks and includes sanitized skill files and synthetic examples from observed imports when available.

## 0.2.23

- Simulate exact-label bot reply branches offline with synthetic events. Flag wrong bots, stale parents and ambiguous transitions without sending messages.
- Preview and apply an interactive lesson block move by ID with lessonMoveContentItem when the server supports it. Check the revision and the saved layout. Stop on older servers without replacing lesson content.

## 0.2.22

- Diagnose lesson deliveries and MAX routing without sending messages or copying templates during inspection.
- Check quiz placement and preserved SCORM blocks before and after a zone move. Reconcile cross-school transfers separately from new draft imports.

## 0.2.21

- Find the installed lesson upload helper and inspect it offline with --check. Distinguish ordinary files from hosted videos before preparing a transfer.
- Audit lesson video coverage and quiz grading flags in bounded groups. Keep unresolved matches and interrupted checks separate from verified results.

## 0.2.20

- With master-outcome.v1, check a mutation attempt by UUID after a lost reply using soho_master_graphql_outcome. Read back business effects before continuing. Requires the matching backend and MCP service 0.2.12.
- Keep the backend request ID for incomplete Master responses and individual Code Mode calls. Check tariff details before resuming.
- Reuse previously discovered types within a program. Use the optional offline batch journal to detect ambiguous mappings and recover pending steps.

## 0.2.19

- Check interactive series for conflicts before and after date changes. Verify group access schedules and enrollment periods separately.
- Resume interrupted batches by target and improve schema discovery after validation failures.

## 0.2.18

- Use soho-connect for school selection, connection history, permissions and reconnect. It replaces soho-connection.
- Update explicit skill invocations to the new names. Courses and lessons use soho-learning-courses and soho-learning-lessons. Client import and bonuses use soho-crm-client-import and soho-crm-bonuses. Processes use soho-automation-workflows.

## 0.2.17

- Add soho-processes for workflow design, transfer and verification and soho-bonus for manual adjustments and opening balance imports. Both use the existing Master tools.

## 0.2.16

- Diagnose missing MCP tools in the current client and chat before suggesting a restart. Check for conflicting Codex server settings and verify the selected school separately from sign-in. The remote service is unchanged.

## 0.2.15

- Upload lesson files using the method and headers supplied by the backend. The local helper requires upload instruction version 1. Update the backend first. The remote MCP service is unchanged.

## 0.2.14

- Prepare individual lesson uploads with Master write consent and the live lesson-upload.v1 capability. The local helper sends bytes directly to storage. The new offline quiz evaluator returns compact review results.

## 0.2.13

- Compile batches of up to 32 complete v4 lesson manifests locally with the packaged Python helper. The host can inspect counts without copying source material or generated plans into chat. Writes still use the authorized Master tools one step at a time.

- Import quizzes into new academic drafts through soho-lesson-management. Preserve order with text, video, attachments and inline images, check each saved homework and surface import warnings. Requires the existing academicLessonImportQuiz operation on the connected Master schema. Files are prepared outside MCP and represented by permanent public HTTPS URLs only.

## 0.2.12

- Add soho-lesson-management for new academic lesson drafts with formatted text and linked videos. Check the target and read back all blocks through the existing Master tools. No server update is required.

## 0.2.11

- Add soho-daily for morning plugin updates and evening support reports with a separate sanitized Markdown diagnostics file. No server update is required.

## 0.2.10

- Surface bounded Master diagnostics and distinguish unknown execution outcomes without automatic retries.
- Guide installment schedules in the school time zone, client imports with conflict handling, and per-item verification for batches.

## 0.2.9

- Run public MCP and internal Code Mode on separate ports in one process, with one bounded worker queue and backend-only network access to the internal port.

## 0.2.8

- Authenticate private Code Mode calls and callbacks over internal HTTP with a dedicated service token. Public MCP access and the embedded.v1 tool contract are unchanged.

## 0.2.7

- Add a private read-only schedule integration and shared rules for handling school data. Public MCP tools remain unchanged.

## 0.2.6

- Add soho-course-management for course and package creation. Select the wizard's grouping mode and verify enrollment groups per package and flow.

## 0.2.5

- Expose quota usage and capacity. Allow 300 requests per principal per minute and four concurrent programs per pod with 24 waiting slots.
- Batch up to 20 Master types per schema call. Report retryAfter in seconds for timed throttling without replaying data operations.
- Add internal MCP request metrics and structured diagnostics for tool errors and rate limits.

## 0.2.4

- The MCP service now negotiates the protocol version when Codex requests `2025-06-18` during initial connection or reconnection.

## 0.2.3

- Keep a sufficient current school connection on repeat selection. SOHO Agent now distinguishes granted write access from the read-only credential used to inspect school metadata.

## 0.2.2

- Code Mode now supports bounded parallel execution and a configurable per-replica queue. Cancelled or expired queued programs never run.

## 0.2.1

- Service 0.2.1 adds Server Code Mode through `soho_execute`. Programs can combine Master GraphQL operations within the current school connection and employee permissions. Writes require consent. A failed program may already have applied changes. Never retry it automatically.
- The public plugin now supports Master connections only. Reconnect the school if the existing grant lacks Master access. Existing permissions do not expand automatically.

## 0.2.0

- Service 0.2.0 uses MCP SDK 2.6.0 and requires MCP 2026-07-28 over HTTP. Upgrade the host client before rollout. Clients limited to older revisions cannot connect.
- Removed Soho Course PDF Transfer and its references from the universal plugin.

## 0.1.14

- Service 0.1.10 waits up to 40 seconds for browser consent and reports HTTP 429 on `/agent/graphql` reads as `RATE_LIMITED`. After an interrupted or pending wait, soho-connect checks the same session on the next message and keeps the original link while valid.

## 0.1.13

- With service 0.1.9, ordinary school connections and replacement links request reading within the selected employee’s permissions. The user can enable writing in the browser. If the server lacks support, the skill reports the need to update. Connection summaries describe granted permissions in plain language.

## 0.1.12

- With service 0.1.8, soho-connect shows the plugin OAuth account name, numeric ID and support mode before the school status or browser link. Older backends may provide only the verified ID. When the server flags an earlier ordinary login, the skill guides platform staff through new support consent under the same ID.

## 0.1.11

- With service 0.1.7 and `session-wait.v1`, show the browser link before one wait of up to two minutes for its decision. Slow approvals are checked on the next ordinary message. No confirmation message is required.

## 0.1.10

- With service 0.1.6 and live `master-query.v1`, request Master Query access by default for new school connections. Browser consent can add Mutation access. Explicit LEARNING and existing grants retain their scopes.
- Advertise tools according to actual consent. The backend enforces current employee permissions. Queries can have side effects even without Mutation access.

## 0.1.9

- Show the expiration date, time and time zone alongside browser links for school connection, switching, permission upgrades and disconnection. The connection itself has a separate deadline.

## 0.1.8

- Add native Master discovery/validation/Query/Mutation tools under explicit full MASTER read+write consent and live master-graphql.v1. Query may have native effects; both data tools are non-readonly/non-idempotent and unknown executionOutcome never repeats automatically. Integration/deployment remain separate gates.
- Discover types/policy/fingerprint and preserve native employee ACL. The selected school is Master context, not a single-org data perimeter: stock permitted network/shared business operations remain available. Immutable identity and credential/global-account/control-plane boundaries remain; corpApiToken is excluded. No generic idempotency guarantee is added.
- Support explicit profile/read-to-write consent upgrades; preserve learning grants, native owner OAuth, profile-neutral metadata and legacy create receipts.
- Refresh shared GraphQL skills for support/entity/content tasks. Binary upload and live client/editor acceptance are not established by source changes.

## 0.1.7

- Keep the native URL /mcp for owner-only access. Old school credentials require a one-time OAuth migration; reusable school grants are preserved. No additional principal ingress routes are required.

- Reuse uniquely eligible existing school consent directly from an explicit chat request; conversation disconnect is direct and revision-checked. Requires backend session-direct.v1 and service 0.1.4. Old backends retain browser controls; new authorization still requires consent.
- Diagnose legacy installed packages without assuming a Codex Desktop /mcp command. Publication, installation and live acceptance remain separate rollout steps.

## 0.1.6

- Add owner OAuth and explicit conversation school contexts, browser connect/switch/disconnect controls, and the soho-connect skill. Legacy school grants remain supported. Requires backend session.v1/context-exchange.v1 and service 0.1.3; live host/consent acceptance is unverified.

Client package authoring history. Package publication and remote service deployment have separate lifecycles.

## 0.1.5

- Consolidate connection inventory, current disconnect and native reconnect into the single soho-connection skill.

- Add shared soho-graphql skill and remote schema/validation/Query/Mutation tools for the dedicated Agent schema.
- Support scoped teaching-template and empty-draft-lesson creation with stable idempotency keys and explicit unknown outcomes.
- Request read+write consent for new client grants; old read grants remain compatible. Package0.1.5/server0.1.2; legacy registered contract1.0.0, document/schema1.1.0. Backend/evolution/consent rollout and live acceptance remain separate.

## 0.1.4

- Add bounded own-connection metadata and the soho-connections skill, including current grant and approximate last request history; requires companion backend connections.v1 rollout.

- Current-grant-only `soho_disconnect` control in remote service0.1.1, with live identity checks, explicit cross-chat effect and non-retryable unconfirmed outcomes.
- Portable disconnect/reconnect skills guide supported client OAuth and new-chat controls without claiming host automation or changing client credentials.
- Reconnect preserves the current connection until a new OAuth flow succeeds; learning operations remain read-only and tool contract1.0.0 is unchanged.

## 0.1.3

- Context preserves and validates the actual connection expiry separately from the access-token lifetime and original Intrude ceiling.
- Skill labels the connection deadline correctly for direct/support access; older backends without that field never receive an invented expiry date.
- Backend context rollout, MCP rollout and installed plugin refresh are separate steps; grant lifetime policies remain unchanged.

## 0.1.2

- Skill checks the live SOHO school/employee context before connected work and shows the initiating administrator and Intrude expiry for support access.
- MCP validates additive support identity against live introspection on every tool call; legacy direct connections remain compatible.
- Support school selection/reconnection and one/all connection management are documented. Runtime rollout and live client acceptance remain separate steps.

## 0.1.1

- Separate preregistered public OAuth settings for Codex and Claude Code marketplace installs; no client secrets.
- Public Git package uses the supported Codex compatibility layout and a Claude MCP override sharing one skills tree.
- Russian installation README plus Kazakh and English translations with concrete GitHub commands.
- Cursor marketplace removed until its preregistration and callback compatibility are established.
- Live client login, deployment and school enablement remain separate acceptance steps.

## 0.1.0

- Companion read-only backend OAuth/grants and Master consent/connections UI implemented in isolated product worktrees; not deployed, migrated or real-client accepted.

### Added

- Read-only Streamable HTTP MCP service using the official TypeScript SDK.
- Registered summary-read catalog, bounded requests/results, live grant verification and separate backend delegation boundary.
- Package validation, client config previews and deterministic local marketplace staging.
- Independent package/server/contract metadata, explicit version checks and clean-checkout update/pin fallback.
- Focused mock/unit/protocol and distribution tests; authoring CI workflow.
- Portable PDF transfer skill and conditional GraphQL/source/rich-text references.
- Cross-repository implementation contract and backend/frontend plans.

### Changed from the supplied draft

- Separated format preferences from API safety; offline analysis needs no LMS connection.
- Removed credential-copying guidance as the primary authentication workflow.
- Corrected block-merge/settings semantics, ID distinctions, upload lifecycle and quiz score/input mapping from code evidence.
- Distinguished native shapes, supplied renderer observations and unverified runtime behavior.

### Limitations

- Service requires configured companion backend Agent Access, not a built-in OAuth provider.
- Summary reads do not include full lesson content; import/apply/upload/repair tools are not enabled.
- No deployment/public release/background notification service or real-client/browser acceptance.
- AiAssistant is not replaced. Guarded writes require concurrency/idempotency/approval/upload gates.
