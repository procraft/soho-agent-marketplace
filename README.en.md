# SOHO Agent

[Русский](README.md) · [Қазақша](README.kk.md) · English

SOHO Agent connects Codex and local Claude Code sessions to your SOHO.LMS school. You can look up data and make changes within the permissions of your staff account and connection.

## Skills

| Skill | What it does |
| --- | --- |
| [soho-daily](plugins/soho-agent/skills/soho-daily/SKILL.md) | Type **SOHO morning** to check for and install plugin updates. **SOHO evening** returns one ZIP with a summary and diagnostics from available chats. Where available, it includes sanitized copies of personal skills used and synthetic examples of external imports. |
| [soho-connect](plugins/soho-agent/skills/soho-connect/SKILL.md) | Selects a school for this chat and shows which staff account the agent uses. Lists your SOHO connections, permissions and expiration dates. Helps you reconnect. |
| [soho-learning-courses](plugins/soho-agent/skills/soho-learning-courses/SKILL.md) | Sets up courses, cohorts, packages, installments, access periods and automatic group enrollment. |
| [soho-learning-lessons](plugins/soho-agent/skills/soho-learning-lessons/SKILL.md) | Creates lesson drafts with text, linked videos, attachments, inline images and quizzes. Checks interactive series, group access dates and enrollment limits. Checks block order and question counts and reports import warnings. |
| [soho-crm-client-import](plugins/soho-agent/skills/soho-crm-client-import/SKILL.md) | Checks client lists for duplicates and conflicting contacts, creates accounts and links students to supervisors. |
| [soho-crm-bonuses](plugins/soho-agent/skills/soho-crm-bonuses/SKILL.md) | Credits, debits or sets bonus balances, verifies history and helps import opening balances. |
| [soho-automation-workflows](plugins/soho-agent/skills/soho-automation-workflows/SKILL.md) | Builds and transfers workflows and checks triggers, action links and draft state. |
| [soho-graphql](plugins/soho-agent/skills/soho-graphql/SKILL.md) | Looks up school data through GraphQL, validates requests and applies authorized changes. On supported servers it checks mutation status after a connection loss. |

## Quick start

Paste this request into your chat.

```text
Identify my current client first. Use only this client. Do not install another one.
Help me install SOHO Agent from
https://github.com/procraft/soho-agent-marketplace.git
Look for the soho_connect tool in this chat, including deferred tools. If missing,
check the existing soho MCP server, its tools and sign-in. Do not add a duplicate
or repeat restart advice.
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
