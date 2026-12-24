# SOHO Agent 0.2.26

Generated client skills and remote MCP configuration. This local artifact does not publish, deploy or install anything.

MCP resource: https://api.soholms.com/mcp. The service supports Codex initialize (2025-06-18) and server/discover (2026-07-28). Codex and Claude Code use separate public OAuth client settings. Native owner OAuth remains soho.connections.manage. Choose a conversation school context with soho-connect; new or insufficient consent uses browser controls.

## Native Master GraphQL

Master tools require live master-graphql.v1 and MASTER consent. With master-query.v1, read enables Query and write adds Mutation. Older backends require both scopes. Queries may have native effects: neither data tool promises read-only/idempotent execution, and unknown executionOutcome never retries automatically. The school is native Master context, not one-org isolation: stock network/shared business operations and business orgId/orgScope args follow current employee ACL. Authenticated binding overrides, corpApiToken/portable credentials, global account/auth and AgentAccess control-plane operations remain forbidden through this API. Source/backend integration, deployment and live login/editor acceptance remain separate.

## Server Code Mode

Use soho_execute for bounded TypeScript programs with the same Master GraphQL permissions. A failed program can leave changes. Never replay it automatically. See the soho-graphql skill for usage and limits.

## Connection controls

Reconnect the school if existing consent lacks Master access. Explicit revision-checked soho-connect selection reuses sufficient consent, while disconnect clears only that conversation binding. Grant revocation is separate and can affect chats sharing a grant. Skills cannot clear host history or launch host OAuth. Lesson file uploads require both Master scopes, lesson-upload.v1 and the local lesson helper. Hosted video requires lesson-video-upload.v1 and the local video helper.

See [changes](CHANGELOG.md), [version metadata](release-metadata.json), and skills: [soho-automation-workflows](skills/soho-automation-workflows/SKILL.md), [soho-connect](skills/soho-connect/SKILL.md), [soho-crm-bonuses](skills/soho-crm-bonuses/SKILL.md), [soho-crm-client-import](skills/soho-crm-client-import/SKILL.md), [soho-daily](skills/soho-daily/SKILL.md), [soho-graphql](skills/soho-graphql/SKILL.md), [soho-learning-courses](skills/soho-learning-courses/SKILL.md), [soho-learning-lessons](skills/soho-learning-lessons/SKILL.md).

Remote service rollout and installed package updates are independent. Refresh/reload the plugin through the actual client; a generated local package is not proof of live server readiness.
