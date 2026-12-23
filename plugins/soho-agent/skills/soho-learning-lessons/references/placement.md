# Existing interactive lesson placement and SCORM transfers

Use [Master access, validation and outcome recovery](../../soho-graphql/SKILL.md) for every call. An incident report never authorizes a retry. Identify the school, numeric Lesson UID, owner and effective content first. Stop for unresolved inheritance, template scope or concurrent edits.

## Inspect the current placement

Identify the requested block by uid and kind. Preserve the existing package when moving a Scorm block. Do not move a live stream out of the video zone. For quizzes distinguish moving a visible block to the homework zone from changing an existing homework's classification. A layout move alone can leave homeworks.lessonZoneId unchanged. Resolve which effect is needed before writing. A separate classification edit requires the complete supported homework patch including existing quiz details. Never submit only an ID and lessonZoneId. Do not reimport the quiz or create another homework.

Inspect placement and linked resources without fetching unrelated lesson bodies. Use this minimal projection for the initial check and read-back. The server move requires an independent lesson with an explicit layout. Stop for templates or inherited content. Also check homework identity, question count and order, visibility, related publishing triggers and other block settings separately.

```graphql
query Placement($id: Int!) {
  viewer {
    lesson(lessonId: $id) {
      uid
      homeworks { uid lessonZoneId }
      content {
        items {
          uid kind indexKeyInternal
          homework { academicHomeworkId }
          scorm { scorm { uid status processError } }
        }
        interactiveLessonLayout {
          version hiddenContentItemIds
          zones { uid title isVisible lessonZoneId lessonZone { systemRole } contentItemIds }
        }
      }
    }
  }
}
```

For a quiz moving to HomeAssignment, an optional offline cross-check is available. From the installed lesson skill run `python3 -I -B scripts/quiz_move.py` with stdin JSON containing `quiz` (existing block UID) and `content` (the returned content object). The [offline helper](../scripts/quiz_move.py) previews appending to the sole HomeAssignment zone of a complete explicit v1 layout. It checks structure only. It cannot confer write permission, detect concurrent changes or simulate notifications. For missing layouts or incomplete data stop and inspect the editor's effective zones. Never synthesize empty zones from missing data.

- For Content [quiz, package] and HomeAssignment [text], expect [package, text, quiz]. Keep every hidden ID and zone, including invisible zones. Report visibility changes. Resolve publication, participant refresh and possible automatic sends before proceeding.
- If already placed, skip the write even when the quiz is first in the target zone. A hidden quiz stays hidden.
- If the expected package is missing or the order disagrees with the layout, stop. Keep old failed packages intact. For an unrelated pre-existing failure use the server preview and verify its original package ID and state separately.

## Apply an authorized placement

For any existing interactive lesson block use only lessonMoveContentItem. If the live Master schema lacks it, stop after inspection. Never fall back to lessonUpdateContent, an items snapshot, a delete and insert, or a fresh upload. No block contents, package IDs or attachment data belong in the mutation input.

```graphql
mutation MoveLessonBlock($input: LessonMoveContentItemInput!) {
  lessonMoveContentItem(input: $input) {
    lessonId contentItemId sourceZoneUid targetZoneUid revision
    changed applied visibleBefore visibleAfter
    homeworkPublished homeworkDrafted contentItemIds
  }
}
```

1. Resolve the source and destination from the same lesson. Use zone instance uid values, never lessonZoneId, titles or system roles as IDs. Validate the document against the current fingerprint. Use the mutation channel and write consent even for preview. Example variables with synthetic IDs follow.

```json
{"input":{"lessonId":17,"contentItemId":"q","expectedSourceZoneUid":"c","targetZoneUid":"h","dryRun":true}}
```

2. Check the preview is unapplied and identifies the intended lesson, item and zones. Compare contentItemIds with the original order after removing just the requested UID and appending it in the target zone. Require unchanged membership and no duplicate IDs. If already there, verify placement and finish without writing. Explain visibleBefore and visibleAfter separately from homeworkPublished and homeworkDrafted. Publishing can trigger notifications. Moving the last visible homework out can cancel pending sends. A preview never confirms actual delivery. Stop for unexpected effects or unresolved notification scope.
3. For an authorized move require a fresh successful preview with changed true and a nonempty revision. Keep exactly the same identifiers, set dryRun false and pass the preview revision verbatim as expectedRevision. Validate again. Record a separate attempt ID before each dispatch. Never combine preview and apply into one unattended batch. On conflict read the current layout and review a new preview before any new decision.
4. Check applied, changed and the returned order against the preview. Re-read the same lesson. Compare the exact zone membership and order, visibility, hidden IDs, original homework link, question sequence and count, SCORM UID/status and unaffected blocks. Report homework classification separately. After a lost reply check the [attempt outcome](../../soho-graphql/references/master-api.md#tracked-mutations) and reconcile the same fields. A failed transport, unchanged immediate read or stale editor does not establish non-execution. Never retry automatically.

## SCORM blocks and transfers between SOHO schools

Work with existing SOHO blocks or a prepared package supplied for a supported SOHO operation. Inspect package status and attachments in SOHO. Never extract or convert source packages here.

- For a transfer between schools resolve both school contexts independently. Verify source read and destination write access, destination lesson identity and current blocks. Preserve the source. Never replay a copy after a lost response or assume a source ID works in the destination. Match existing blocks first. On partial transfer reconcile each component before planning missing work.
- A file upload alone does not create a SCORM package. A new Scorm block requires a supported target-school ZIP attachment via scorm.attachData and name. Never pass a foreign scormId, which can lose the block. Stop if the transfer path is unavailable. Track the returned package separately from the mutation attempt, poll status with bounded reads, and check processError without exposing private URLs. Ready confirms processing only. Verify native questions and keys independently without printing answers. Report playback and scoring as untested unless observed.
