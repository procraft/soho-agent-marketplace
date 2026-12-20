# SOHO Agent

[Русский](README.md) · [Қазақша](README.kk.md) · English

SOHO Agent connects Codex and local Claude Code sessions to your SOHO.LMS school. You can look up data and make changes within the permissions of your staff account and connection.

## Quick start

Paste this request into your chat.

```text
Help me install SOHO Agent from
https://github.com/procraft/soho-agent-marketplace.git
Ask whether I’m connecting from the school dashboard or Admin.
For Admin, use support mode. After sign-in, use soho-connect
to check the selected school and staff account. Don’t change any data.
```

## Manual setup

- **Codex** — in Plugins, add the marketplace using the URL above. If prompted, set Git ref to `master` and leave Sparse paths blank. Install **SOHO Agent** and sign in to SOHO in the plugin settings.
- **Claude Code** — in a local session, open `/plugin`, add the `procraft/soho-agent-marketplace` marketplace and install **SOHO Agent**. Open `/mcp` → `plugin:soho-agent:soho` to sign in.

Approve access on the SOHO page. Keep passwords and tokens out of the chat. Then ask the agent to select your school using **soho-connect**.

## Try asking

- “Which school and staff account am I using?”
- “Find a course by name and list its lessons.”
- “Show my SOHO connections.”

[Changelog](plugins/soho-agent/CHANGELOG.md)
