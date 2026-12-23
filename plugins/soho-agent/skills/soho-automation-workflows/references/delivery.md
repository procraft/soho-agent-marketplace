# Diagnose delivery and bot transitions

Use [Master access and recovery](../../soho-graphql/SKILL.md). Prefer scoped API reads. Respect limits on browser use and window switching. If evidence is unavailable, state the gap. A screenshot or a previous chat is evidence only.

## Side effects

“Check”, “preview”, “why” and scenario design default to existing records and offline examples. Do not click Test, Run, duplicate, save, activate, create a filter, rerun a step or send to yourself for diagnosis. Inspect the effect of UI controls and GraphQL operations first. A local trace of hypothetical events cannot establish actual delivery.

For an explicitly requested live test, establish the exact recipient, channel(s), content, sender/bot, school and trigger context. Verify the final audience resolves only to the intended test identity including supervisor routing, fallback and additional channels. Stop on unresolved scope or an unverified filter. A requested send does not imply template duplication. For an authorized copy, inventory existing IDs, show the proposed name and source, then record the new ID before proceeding. After interruption or uncertain execution reconcile first. On a stop request halt immediately, disclose known sends and copies, and leave cleanup to a separate instruction.

## No messages or missing variables

For lesson sendings inspect Lesson.sendings, template, recipient role (Student, Supervisor or Teacher) and the configured triggerEvent, triggerExactDate or triggerCondition. Distinguish HomeworkPublished from InteractiveLessonFinished, which is an action in a different enum. Do not change the trigger type of an existing sending or apply changes to future lessons during inspection.

1. Read the original sending, source object, status, audience and statistics using [audience checks](messages.md). Compare trigger activation and completion timestamps in the school timezone, or the scheduled run window for one-time sends. Earlier completion alone cannot prove a replay or explain a different scheduled send. Current membership may differ from membership at execution.
2. Separate no run, a run with zero generated messages, exclusions, queued messages, channel failures and confirmed deliveries. Check run evidence, filters and per-channel records before assigning a cause. Missing address, device or bot chat may explain a specific failure. Do not extrapolate it to a zero-message run. Report counts by channel and snapshot time, separating unique people from attempts.
3. For lesson variables verify the exact lesson, participant, grade availability, student versus supervisor and supported placeholders for that sending context. A standalone draft can lose lesson context. Check substitutions and salutation with a verified side-effect-free preview when available. Otherwise flag unverified tokens and show only a redacted offline example. Never send just to render a preview.
4. For an authorized dispatch reconcile by sending ID, linked message, time, channel, recipient and rendered variable status. Keep contacts and message bodies out of diagnostics. One successful chat with a failed email is partial delivery. A successful test leaves the original automation unverified.

## MAX and conversational workflows

Trace one run from the intended bot through the incoming event, waiting node, parent template, condition, action and outgoing message. Distinguish menu navigation, opening a deep link, a start command, a button callback, plain inbound text and a linked answer. Use only observed event types. Compare the saved button target, exact label and parent association with [reply checks](messages.md). A matching label alone cannot establish a linked answer. Separate manual runs (including forceRerun) from automatic transitions. Never add counters from successive editor snapshots.

For outgoing lesson messages resolve the active, send-capable entry in viewer.user.master.sendingTransport.mahTransports. Check transports [Mah] and mahTransportId against the transport uid, not a bot account ID. An unset lesson override inherits the template choice. Recheck after a school copy. Do not add CRM fallback flags to LearningSending.Patch.

Verify the trigger can select the intended bot independently of the outgoing sender. Do not transplant Telegram predicates to MAX. If several bots share a channel and isolation cannot be verified, keep new drafts inactive and leave existing activation unchanged. For registration distinguish creating or linking a client, collecting verified contact details and granting account access. Check an existing identity and duplicate risk before any requested change. Never infer identity from display name or merge cards during diagnosis.

## Offline reply simulation

Use [simulate_replies.py](../scripts/simulate_replies.py) from the installed workflow skill with `python3 -I -B scripts/simulate_replies.py`. Supply a synthetic JSON scenario on stdin. The helper has no network or school access. Use distinct numeric aliases for actions, templates and transport slots. Preserve label equality with synthetic labels. Never include contact data, actual messages or secrets.

```json
{"waiting":1,"steps":[{"action":1,"template":10,"transport":5,"replies":[{"label":"A","next":2}]},{"action":2,"template":20,"transport":5,"replies":[{"label":"B","next":null}]}],"events":[{"kind":"linked","action":1,"template":10,"transport":6,"label":"A"},{"kind":"linked","action":1,"template":10,"transport":5,"label":"A"}]}
```

Project only a single waiting conversation with exact-label answers. Each step represents one waiting action and its outgoing template. Set next to null for completion. In the example the first event is from a different bot, then the second advances to action 2. A linked event assumes a known waiting parent and linked reply. Never turn plain text or a callback into a linked reply just because the label matches. Use kind text, callback, timeout, manual, start or url for other events. The trace stops on ambiguity, unknown routing or a restart. Inspect remaining before interpreting it. This models the intended branches only. It cannot verify server bot isolation, expressions, delays, arbitrary graph execution or actual delivery.

For an existing MAX chat, a forwarded contact does not prove identity. Verify the current card before and after registration. Use a supported personal connection link for intentional binding. Do not copy the link into diagnostics or infer that sending a phone number updates the bound card.

Offline examples
- One observed linked reply on the intended bot followed by an automatic action supports that transition only.
- An intentional URL button opens a page. An absent reply can be expected.
- Two bots accept the same command and the only successful run was manual. Report ambiguous routing and unverified automation. Do not launch a live test.
