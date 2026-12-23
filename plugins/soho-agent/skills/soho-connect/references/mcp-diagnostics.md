# SOHO MCP diagnostics

Identify the active client, surface and profile first. Use its available diagnostics directly. If a necessary control is visible only to the user, give one next step using their UI labels. Ask only for sanitized status or error text, never credentials, full configuration, headers or authentication links.

Report the following independently during troubleshooting. Mark anything unobserved as unknown.

1. **Plugin.** Check installation and enablement in this client and profile. A marketplace entry, downloaded package or successful install in a different CLI profile proves neither. Use the official SOHO Agent marketplace only if installation is needed.
2. **MCP.** Search the current conversation's tools, including deferred tools, for the exact `soho_connect` tool with any host prefix. If missing, inspect the client's MCP servers view for SOHO, enablement, startup errors and tool list. Record the count if shown. A positive count or a skill of the same name does not prove this tool is callable. If the host lists it but this chat cannot discover it, report that distinction.
3. **Native sign-in.** Check the effective server's authentication state. If sign-in is required, guide the user through [native sign-in](../../soho-connection/references/native-reconnect.md) in this client, then check tool discovery again. Login success alone proves neither tool availability nor school selection.
4. **Conversation.** Once available, call `soho_connect` for status using the reliable sessionId from this chat, or `{}` on first use or after new authorization. Follow [SOHO connect](../SKILL.md) for identity and school selection. Without a result, report the blocker and leave the school unverified. Never infer a permissions problem or test readiness with school operations.

## When tools are missing

- In Codex compare the bundled server with any direct `mcp_servers.soho` entry in the active profile. A same-name direct entry can shadow the bundled server even when disabled (observed in CLI 0.167.2). Check the effective source, enabled flag and endpoint against the installed package without exposing secrets. Do not authenticate an unexpected endpoint, create a duplicate, or automatically remove or overwrite settings.
- For a disabled or unloaded server, point to the existing server's enable or load control if available. For a startup error, address the reported cause. If the server is running but lacks the tool, check available package and service versions before concluding that an update is needed.
- Recheck discovery after each change. Only suggest a reload or fresh chat once if the host requires it or the available evidence points to stale discovery. If unsuccessful, report the remaining discrepancy and the next diagnostic step. Never loop through restart, new chat, reinstall or sign-in advice.

In a Codex 0.167.2 app-server test with a loopback fixture after external CLI installation, the host listed the server while the existing thread's tool inventory was still empty immediately after a reload request. A fresh thread connected. For this discrepancy, offer one fresh chat with a short continuation in the user's language, e.g. “Connect this chat to school 101 in support mode without changing school data.” Carry over only the requested school ID, mode and no-change constraint. Never transfer session or context IDs, revisions or links.

## Synthetic checks

- A deferred tool is found and returns the requested support identity, school 101, employee and permissions. Report verified status without another switch.
- OAuth succeeded and the server lists tools, but this chat cannot discover `soho_connect`. Report the two observations separately and inspect active profile and tool availability before suggesting reload.
- A disabled direct entry masks the bundled server. Explain the conflict and preserve both settings. After recovery, if school 101 remains selected instead of requested 202, report the mismatch and stop school work without replaying the switch.
