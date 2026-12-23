# Audiences and messages

## Choose the object and check membership

Use `MasterClient` for a person, `Order` for one order or payment link, `Transaction` for one installment and `ChatMessage` for one incoming event. Confirm the editor supports the intended trigger and action for that model. For example, after a task closes on an unpaid installment, recheck that same installment before emailing. Payment of another installment must not cancel the reminder.

Bind related predicates to the same record. Test “paid for A” with unpaid A and paid B. Distinguish `NOT (A OR B)` from `NOT A OR NOT B`. For a day use local midnight to the next local midnight with the operator's actual endpoint rules. Execution date and payment date can differ.

For client segments compare `viewer.clientStat(expression:, orgScope:) { total }` with the same scope and full expressions. Check both set differences, intersections and uncovered clients. Equal counts can hide different people. Check the filter catalog for the editor's model and purpose (client filters can use `Client` with `Workflow` or `Sending` while the condition model is `MasterClient`).

For two offers use common constraints AND (A OR B). If both must arrive in order, send A to A, then test B after A's `Sent`. Give B-only clients a separate `B AND NOT A` path to B. Test A only, B only, both, neither and A failing to send. Independent channel roots can send multiple messages. For fallback define the priority and the precise failure or timeout that opens each next channel.

## Order reminders and standalone campaigns

For a course URL resolve `Course.tariffs(withArchived: true)` and the applicable tariffs' `catalogItem.uid` for `positionId`. Check active and archived scope. Keep order status and payment status separate. After each wait, check payment again when payment should cancel the reminder. Verify channel eligibility, payment URL availability, target and supported placeholders through `viewer.sendingBodySuggestions`. `Sms` and `Phone` are distinct. A message offering an extension cannot itself extend a deadline.

For a separate mailing draft combine entry AND branch filters, exclusions and channel rules. A prior action result or a delay may be impossible to reproduce with a static segment. Resolve that difference before using `addSending`. Check `clientGroup.condition`, the resolved filter and audience, plus the draft's own subject, body, editor JSON, attachments and buttons alongside its template. Verify `status: Created`, no `activeFrom` or `nextRun` and no started sends in `stat`. Do not schedule or dispatch a draft.

## Telegram

Check the bot, target, recipient, transport, frequency, minimum interval, body format and ordered buttons. Distinguish a URL from a reply (`url: null`). Preserve styles and check `buttonStylesProvided` when editing styles. For `ChatMessage` combine `toTelegramBot` with the command or with both `sendingTemplateId` and exact `text`. For client history check the corresponding `chatMessages.*` fields. For example, the reply expression joins `{atom:{field:"sendingTemplateId",args:[templateUid]}}` and `{atom:{field:"text",args:[label,0]}}` under `And` with `childs`. Use the parent template UID and preserve the exact label including case and alphabet. History may contain earlier replies. Check waiting settings (`waitAnswerMinute`, `isKeepWaiting`), result filter and subject from a compatible parent. With `isKeepWaiting` a late answer may still run after the timeout branch. Guard against both paths taking effect. Test the same label from a different template and a stale reply.

- **Quiz.** Map each label to a weight. Initialize score and progress only on first entry. Check question, progress and completion before awarding points. Advance even for zero points. Resume unfinished attempts and preserve finished results. Check maximum, rounding and gap-free ranges. Sequential steps alone cannot guarantee atomic handling of concurrent clicks.
- **Registration.** Map label → event time and zone → group → confirmation. Check actual event time separately from access dates. Distinguish first registration, same slot and a move. For a move verify the precise removal scope, enrollment and confirmation in sequence. `RemoveFromGroup` also removes enrollments in descendants. Select the exact old group. Preserve historical groups needed for eligibility. Update shared handlers, branch labels and confirmation dates together. On partial failure reconcile membership before continuing.
