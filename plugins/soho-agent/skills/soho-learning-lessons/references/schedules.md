# Lesson schedules

Use [SOHO GraphQL](../../soho-graphql/SKILL.md) for connection, authorization, live schema discovery, validation and recovery. Follow [batch execution](../../soho-graphql/references/batches.md) for multiple targets. Identify which outcome the user wants before choosing a mutation. Changing when a group can open a lesson does not move a live class.

## Teacher schedules

- For “Do I teach this week?” use the current employee's numeric ID unless the conversation specifies another teacher. Use the school timezone, the supplied current date and the local Monday through Sunday. For “a week from 24 December” use seven local dates starting on the 24th. Infer the year from context when clear and state the actual range in the answer.
- Discover and validate `viewer.interactiveLessons(startsFrom: $from, startsTo: $to, teacherIds: $ids, withScopedLessons: true) { items { id startsAt finishesAt } }`. Supply String bounds covering the first through last local instant, inclusive by lesson start, and a list of Int teacher IDs. This filter selects the Teacher role. Count unique lesson IDs across groups, teachers and overlapping ranges. Two classes at the same time with different IDs remain two classes. Distinguish no matching lessons from incomplete access.
- For free slots, inspect `Teacher.busyTimes(timeFrom:, timeTo:)`, the teacher's nullable `master { isWorkingSchedule periodSchedule { ... } }` and actual lesson intervals. Check availability rules, exceptions and overlaps including classes starting before the requested period. Master has no `viewer.workSchedule`. Missing hours or incomplete coverage do not establish free time. Report the limits of what was checked.

## Prepare a comparison

- Resolve the school timezone and the source timezone independently of the operator's clock. Expand weekly dates in local calendar time with explicit first and last dates, holidays and exceptions. Compare instants and show the intended local dates. Resolve ambiguous times or end conditions before writing.
- Map stable source keys to discipline, series or lesson and group IDs. Keep teacher, provider and title separate from the time. Reuse an agreed mapping across edits. A blank title does not authorize renaming or matching by position. If order is explicitly the key, freeze the original ID order before moving anything.
- Preview changed, unchanged, missing, unmatched and conflicting entries. A shorter spreadsheet does not authorize moving or deleting the remainder. Preserve past sessions unless specifically targeted.

## Interactive classes and series

Read all pages of the series before editing. Compare the proposed final timetable, including untouched lessons, against the source. Group exact duplicate periods by start and finish and check other overlaps (start before the other end in both directions). Count distinct affected IDs separately from conflicting pairs. Show the IDs, local times and affected groups. Resolve unexpected collisions before writing. Keep intentional parallel groups distinct.

For isolated moves inspect `interactiveLessonUpdatePeriod` and set `shouldRescheduleFutureLessons` to false where exposed. This mutation changes the selected lesson. Do not rely on that flag to move a sequence. For this and following occurrences, discover `lessonCalendarReschedule` and verify the affected range with the user if unclear.

For `interactiveLessonCreate` inspect each schedule input, including its sibling `scheduleTimeLimit`. For recurrence supply both `schedule` and `scheduleTimeLimit.startsAt` with exactly one of `finishesAt` (no earlier than the start) or `repeatsCount` (positive). Set a positive step. For weekly classes use the schema's serialized `dateSchedule.dayDescr`, for example `"{\"weekDay\":1}"` for Monday. A daily rule can omit the descriptor. Check school non-working days and extension rules. For explicit dates use `once.startsAt` and `once.finishesAt` with no recurring schedule. One-off dates do not preserve recurrence behavior. Do not switch to them as an automatic retry.

Read the entire series again. Compare every expected occurrence, its duration, discipline, groups, teacher and provider, then repeat the conflict check including unmatched and unchanged IDs. Report verified edits separately from unresolved timetable conflicts.

Creation may commit in parts. On unknown or missing output stop, record the affected call and reconcile the series, recurrence definitions and actual occurrences. A new recurrence can duplicate the same times. Neither an empty first read nor a shorter date range makes a repeat safe. Follow [recovery](../../soho-graphql/references/master-api.md#outcomes-and-recovery) before any new decision.

## Group access dates for existing lessons

1. Build the expected local date per lesson and group. Compare by ID, including empty lessons if requested. Read `Lesson.educationalProgressAccessRules.bySchedule.learningGroupsSchedule.items` with group IDs, timestamps and any relative rules. Use bounded `nodes` reads with Relay IDs where supported. Account for missing or inaccessible results.
2. Before `lessonUpdateSettings`, read all settings needed for replacement. It disables settings inheritance. If this would break inheritance outside the agreed scope, stop and explain the choice. Preserve conversation mode, other access rules, relative times and unrelated groups. Split a shared entry when only some groups move. Merge approved changes for the same lesson into one request. Stop if current state changed or cannot be represented losslessly.
3. Re-read all affected lessons. Compare each requested group and date, check untouched groups and settings against the baseline and flag missing or duplicate assignments. After a lost reply check the affected lesson itself, even if its predecessor was verified.

## Enrollment period for interactive classes

Collect configuration IDs from the group tree first, then read settings separately in bounded batches. Use `learningConfigurationSyllabusUpdateInteractiveLessonsLimitByPeriodMode` with the configuration UID and mode. Verify both fields for every configuration when exposed. The legacy boolean cannot distinguish the two restricted modes.

| Requested scope | interactiveLessonsLimitByPeriodMode | isInteractiveLessonsLimitByPeriod |
| --- | --- | --- |
| During training («Зачислять в периоде обучения») | InProgress | true |
| Before and during training | PrepareInProgress | true |
| Unrestricted | All | false |

## Synthetic checks

- Four weekly openings for two groups yield eight lesson/group comparisons. Keep a third group's relative rule unchanged.
- Two parallel classes for explicitly separate cohorts at the same time are intentional. Keep both IDs and report the overlap.
- Moving two lessons onto two untouched periods gives two conflicting pairs and four affected IDs. Hold the moves and ask which periods should remain. Do not delete the unmatched lessons.
- A lost create reply leaves three of five intended dates visible. Report three matches and two unresolved dates. Do not send the original five again.
