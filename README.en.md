# SOHO Agent

[Русский](README.md) · [Қазақша](README.kk.md) · English

## Install and connect with your agent

Copy the whole prompt into Codex or Claude. If the agent can manage the client’s settings, it will handle the steps it can. It will guide you through the remaining steps using your screen.

```text
Help me install SOHO Agent (soho-agent) and connect this chat to SOHO.
If the connection mode is unclear, ask whether I came from the school
workspace or Admin. In Admin, I need support mode.

Identify my client, mode, and available tools. If it matters for the
next step, ask for my version or a screenshot without personal data.
Use the visible interface or current official OpenAI or Anthropic
documentation. Reply in the language of my message and name controls
as they appear on my screen.

Check whether soho-agent is installed. Use the official marketplace
https://github.com/procraft/soho-agent-marketplace. If Codex asks for
a Git URL, use https://github.com/procraft/soho-agent-marketplace.git.
If it shows Git ref and Sparse paths fields, use master and leave the
paths blank. To connect a school in Claude, use a local Claude Code
session. This package supports PDF analysis in Claude Chat and Cowork,
and school sign-in is available through local Code.

Complete the steps you can using the client's built-in tools. If only
I can act, give me one next step with the exact value to paste. Use
soho-connect to select the intended school. If I'm connecting from Admin
and need new access, give me the connection link and ask me to select
an owner or employee in Admin. I'll sign in and approve access on the
SOHO page. Keep secrets out of the chat.

After sign-in, check the status with soho-connect. Tell me whether
installation and connection to the intended school are confirmed. In
support mode, also check the employee and support administrator. If
something fails, give me the next step. Leave school data untouched.
```

## Shared GraphQL workflow

Use **soho-graphql** in Codex or `/soho-agent:soho-graphql` in local Claude Code. With MASTER consent and live `master-graphql.v1`, it discovers current Master types, builds Query/Mutation and performs tasks under native employee rights. School selects the working context; permitted network wallets, branches and shared business operations remain available. With `master-query.v1`, read access permits Query. Selecting write access adds Mutation. Queries may have side effects even without write access. Older versions require both scopes. Unknown outcomes never repeat automatically; reconcile actual state first. `corpApiToken`, portable login credentials and global account/authentication or agent-connection controls are unavailable through this Master API; ordinary business-role operations still follow native employee rights.

Legacy LEARNING and `soho_graphql_*` retain a separate small Agent schema: summary reads and two keyed creates. Old grants never expand automatically. Binary upload and complete PDF transfer are not added. Compatible backend/consent/MCP rollout, package publication and live login/editor acceptance are separate; a local package alone does not establish server readiness.

## Your SOHO connections

Select **soho-connection** in the Codex skill picker, or `/soho-agent:soho-connection` in local Claude Code. It shows one page of your own connections: current marker, client, school, employee/support administrator, expiry/revocation and last registered request. Support mode lists only the initiator’s support connections; direct mode lists only the effective employee’s direct connections. The modes are not combined. Ask for more to load the next page. These are OAuth connections, not chats or online status; request history is approximate to a minute, and missing history is unknown. Requires backend `connections.v1` rollout; otherwise use Master/Admin connections. Listing does not disconnect anything.

## Disconnect or reconnect SOHO

In Codex, select **soho-connection** in the `/`/`$` skill picker; in local Claude Code use `/soho-agent:soho-connection`. Ask to list connections, disconnect the current connection, or reconnect.

**Disconnect** calls `soho_disconnect` for the current connection only: every chat sharing its grant loses access. Other connections, LMS data and chat history are unchanged. An error means the outcome is unconfirmed, with no automatic retry; inspect [your Master connections](https://master.soholms.com/profile/agent-connections) or Admin → `/settings/agent-connections`. On an older server without the tool, the helper gives UI guidance and explicitly reports that it has not disconnected anything.

**Reconnect** guides the available native SOHO sign-in controls, then checks the school with `soho_context`. It preserves the old grant while starting a new OAuth flow and cannot launch host login automatically. After successful login, start a new Codex Desktop chat; local Claude Code also supports native `/clear`. The skill cannot clear the chat itself; a new chat does not revoke OAuth. The Chat/Cowork limitation above remains. The new tool requires a package update and remote service 0.1.1 rollout; live acceptance remains unverified.


## Support employee access

Sign in directly with your platform staff account. Check the numeric ID and Support mode before confirming consent. No prior Intrude session is needed.

If **soho-connect** flags an earlier ordinary login, ordinary permissions remain available. In Codex, open the plugin’s SOHO connection and select sign in. In local Claude Code use `/mcp` → `plugin:soho-agent:soho` → Authenticate. Authorize the same ID again and check Support mode before confirming. Run **soho-connect** in a new session and obtain a fresh link to select the school and employee. The old link cannot grant support access.

The agent displays the connection expiry separately from the original Intrude deadline. If an older backend does not supply the connection expiry, no exact date is claimed.

School access through Intrude lasts at most 30 days and never outlives the original Intrude session. Disconnect one or all of your connections in Admin → `/settings/agent-connections` or [Master → Agent connections](https://master.soholms.com/profile/agent-connections). Browser logout alone does not disconnect MCP. This scenario does not add SOHO OAuth for Chat/Cowork; deployment and live login verification remain separate steps.

## Current availability

This project is a work in progress (WIP). Installation adds PDF analysis skills and the MCP configuration for `https://api.soholms.com/mcp`. File upload and full import are unavailable. Available changes depend on the connection profile, consent and employee permissions.

After installation, open the bundled SOHO connection in the installed Codex plugin and choose sign in. In Claude Code, open `/mcp`, select `plugin:soho-agent:soho` and authenticate. Verify the ID and mode in your browser and approve the plugin login, then select a school through **soho-connect**. Do not add a duplicate manual MCP server to test the plugin.

The package includes separate pre-registered OAuth client settings for Codex and Claude Code. **Live login remains unverified:** a SOHO operator must deploy the compatible service and enable Agent Access for your school. If connection fails, send the error text without tokens to the operator. Cursor is currently unsupported.

GitHub distributes the package. SOHO login and school consent are a separate browser OAuth process. A GitHub account grants no SOHO access. Never paste passwords, cookies or tokens into the agent.

## Updates

**In Codex Desktop:** refresh the **SOHO Agent** marketplace in Plugins, then update the installed plugin and start a new chat. To add it again, use Source `https://github.com/procraft/soho-agent-marketplace.git`, Git ref `master` and leave Sparse paths empty.

<details>
<summary>CLI updates</summary>

```sh
codex plugin marketplace upgrade soho-agent
```

Then update the installed plugin in the Codex UI and start a new session.

```sh
claude plugin marketplace update soho-agent
claude plugin update soho-agent@soho-agent
```

Restart Claude Code. To add the marketplace again, use `https://github.com/procraft/soho-agent-marketplace.git`.

</details>

Read the [changelog](plugins/soho-agent/CHANGELOG.md) and [version metadata](plugins/soho-agent/release-metadata.json). Package and service releases are independent; no background self-update is implemented.

## Maintenance

This generated repository contains Codex and Claude client catalogs, manifests, preregistered public OAuth configuration, one skills tree, version metadata and an integrity verifier. It excludes service source, dependencies, deployment configuration, private plans, credentials and tenant data. The source repository owns workflow behavior.

With Node24, run `node scripts/verify-marketplace.mjs`. Inventory hashes check consistency, not publisher authenticity. Trust the Git source/ref. `.soho-marketplace.json` records the source commit when available and an export fingerprint without developer machine paths.

From the source repository, preview with `node scripts/refresh-marketplace.mjs --out ../soho-agent-marketplace`, then repeat with `--apply`. The updater preserves Git metadata and refuses edited, unmanaged or symlinked targets, including a checkout with `.idea`. Preserve local work; generate and verify a pristine staging tree and apply only reviewed generated changes rather than deleting local files or weakening the verifier. An interrupted refresh leaves detectable inventory mismatches. Restore only reviewed generated files after preserving local work.

The included GitLab CI verifier is available to GitLab mirrors; it needs no private source fetch. No publication, commit, push, deployment or live client acceptance is performed by generation. Resolve distribution rights/license before public release; no license is assumed. Actual installation, discovery, OAuth login/refresh/revoke and updates remain acceptance checks.

Codex uses the supported compatibility layout (`.codex-plugin/plugin.json`, `.mcp.json`) because portable Agent Plugins 1.0.0 does not support OAuth fields. Claude's manifest loads `mcp-claude.json` after `.mcp.json`, replacing the same `soho` server entry rather than adding another server. Both share one skills tree. Codex uses `soho-agent-codex` and `http://127.0.0.1/callback` with a dynamic port; this requires issuer-bound callbacks in the AS metadata. Claude uses `soho-agent-claude-code` and `http://localhost:8766/callback`; that local port must be available. Current native packages request only `soho.connections.manage`, without a client secret; legacy school-bound packages use learning scopes. Portable source releases remain available for generic skills/configuration and do not establish this login flow.

Compatibility inspection: Codex CLI 0.159.2 and Claude Code 2.1.278; this is not live acceptance. Pinned [Codex plugin parser](https://github.com/openai/codex/blob/rust-v0.159.2/codex-rs/codex-mcp/src/plugin_config.rs) and [portable loader](https://github.com/openai/codex/blob/rust-v0.159.2/codex-rs/core-plugins/src/agent_plugin_manifest.rs).

Client documentation: [OpenAI packaging](https://developers.openai.com/plugins/build/plugins), [Claude Code installation](https://code.claude.com/docs/en/discover-plugins). [Codex MCP OAuth](https://learn.chatgpt.com/docs/extend/mcp), [Claude MCP OAuth](https://code.claude.com/docs/en/mcp), [Claude manifest loading](https://code.claude.com/docs/en/plugins-reference). Cursor catalogs are omitted until preregistration compatibility is established.

Claude Desktop references: [account plugins in Chat/Cowork and repository marketplaces](https://support.claude.com/en/articles/13837440-use-plugins-in-claude), [local Code tab installation](https://code.claude.com/docs/en/discover-plugins), [Desktop/CLI shared configuration](https://code.claude.com/docs/en/desktop), [remote account connectors](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp). Chat/Cowork remote connectors use Anthropic's cloud; the local `localhost:8766/callback` client registration is not their approved OAuth configuration. Supporting that connection requires a separate registration/compatibility decision, not a README change.

## Conversation school connections

With package 0.1.12 and service 0.1.8, **soho-connect** first shows the plugin account name, numeric ID and mode (support or regular user), even before school selection. Older backends provide only the verified ID. Compare it with the account opening the link.

The native resource is /mcp with soho.connections.manage. Use **soho-connect** (local Claude Code: /soho-agent:soho-connect) to show the current school; showing status never selects one. An explicit school ID reuses uniquely eligible existing authorization without a browser step when backend session-direct.v1 is available. Explicit conversation disconnect also applies directly. Both use the current expectedRevision; a conflict requires status refresh and a new user choice, never automatic replay. New or ambiguous authorization and older backends retain browser controls. With package 0.1.14, service 0.1.10 and session-wait.v1, the assistant shows the link and waits up to 40 seconds, subject to the client timeout. After a slow approval or interrupted wait, it checks the same session on your next message. Keep using the original link while valid. No special reply is needed.

Conversation disconnect preserves other sessions and school authorization. Legacy grant revocation is separate. Session/revision/context selectors stay only in the conversation; forks are not automatically detected. Requires backend session.v1/context-exchange.v1 and session-direct.v1 for direct actions, frontend consent controls and service 0.1.4. Installed 0.1.5, owner-mode rollout and live client acceptance remain separate steps.
