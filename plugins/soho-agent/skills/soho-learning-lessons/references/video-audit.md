# Hosted lesson video

Use [SOHO GraphQL](../../soho-graphql/SKILL.md) and [batch execution](../../soho-graphql/references/batches.md). Separate an inventory, a filename match, an upload and a lesson edit. A request to find missing videos authorizes no upload or edit.

## Inventory and matching

1. Confirm the discipline, lesson type and scope. Read all tree pages for lesson IDs and titles. Fetch only the relevant content fields in bounded ID groups. Compare returned IDs with the requested set. Missing or inaccessible content stays unknown.
2. Count each lesson once. Inspect every Video block. Distinguish a hosted reference (`video.videoId` or nested `video.video.uid` where exposed), external link only, neither and unknown. Report processing or unavailable videos separately. A hosted video can also expose a fallback URL. Check `video { video { uid status } }` where available before classifying a link. A reference does not prove playback. An attachment with a video MIME type is not a Video block.
3. Prefer a trusted source lesson ID and a stable file key. Group ambiguous candidates before asking. Preserve lecture versus summary, part number, edition and recording date. Use duration and authorized content inspection as supporting evidence when needed. A unique filename match alone is a candidate. Never assign one file to multiple lessons or replace a recording without an agreed mapping.
4. Preview the intended placement, existing links and files already hosted. Confirm whether an existing linked video must remain. Keep unresolved lessons out of the write list.

## Original files

The [ordinary upload helper](files.md#find-the-helper) issues a file receipt. **No file size qualifies it to create a hosted video.** Its 100 MiB limit is unrelated to the school's video hosting limits. Never substitute fileId for videoId, request provider credentials through GraphQL, expose signed URLs or split, compress or publish originals to bypass a limit.

Use an existing authorized school-library video when the exact original is already hosted. Otherwise follow the native transfer below. If unavailable, identify the missing originals and use the native Master video uploader with the user's authorization. Resolve the resulting video IDs in the correct school before continuing.

## Native transfer

Before any create, check the installed [video helper](../scripts/upload_video.py) with Python 3.10+ and `-I -B scripts/upload_video.py --check` from the lesson skill directory. Require supportedHost, lesson-video-upload.v1, instructionVersion 1, an authorized local MP4, space for a private snapshot of that file, and a private Windows user profile or POSIX home. Discover soho_lesson_video_upload_prepare in the current Master context with both scopes. Validate completeUploadLearningVideo and the ability to read LearningVideo status before starting. Never request draft credentials through MCP. Keep helper state outside shared folders, logs and support archives.

1. For a new lesson, checkpoint the verified empty draft UID first. For an existing lesson verify access, placement and identity. Use the same context and one active transfer. Retain the local file through completion.
2. Run the helper without arguments via UTF-8 JSON stdin. Set action to prepare. Include the connected apiOrigin (https://api.soholms.com or https://api.libicraft.ru), numeric schoolId and lessonId, videoAssetId (v- plus 24 lowercase hex characters), absolute path ending in videos/<videoAssetId>.mp4, fileName ending in .mp4, contentType video/mp4, fileSize in bytes, lowercase file sha256, positive durationSec and quality (integer frame height). The helper reads and verifies the file. Send only its resulting challenge, schoolId, lessonId, fileName, fileSize and contentType plus current contextId to soho_lesson_video_upload_prepare. Require matching challenge and IDs and check expiresAt in Unix milliseconds.
3. Within five minutes run the same helper with identical inputs and action upload. The one-time claim creates the video draft and returns transfer instructions directly to the helper. Bytes stream to the native provider. Save the safe Uploaded receipt with the caller. Match schoolId, lessonId, videoAssetId, sha256 and videoId. Never expose the local verifier, upload URL, provider token or binary data.
4. Checkpoint dispatch of the following mutation with variables containing only the helper's input field. Validate against the live schema as for other [Master operations](operations.md).

```graphql
mutation CompleteLessonVideo($input: CompleteUploadLearningVideoInput!) {
  completeUploadLearningVideo(input: $input) { learningVideo { uid orgId status } }
}
```

5. Verify the returned uid equals the receipt videoId and orgId equals the verified schoolId. Use bounded status reads for processing videos, requesting uid, orgId and status on each read and checking both IDs. Require Ready before writing the block. Stop on Failed, a missing video or an exhausted wait budget. Check the saved block UID, nested video UID and status independently from playback.

## Recover a transfer

Recheck the binding, lesson and file before continuing. Use action status with the same inputs for local inspection. Prepared only means the proof exists. Expired means the local proof expired before dispatch, including during the file snapshot. ClaimRejected means the server confirmed this request did not create a draft. In either case reconcile the lesson, address the rejection or rate limit, then explicitly prepare and authorize a fresh challenge. Never repeat the old claim. ClaimPending may already have created a draft, even after the proof expires. Do not replay or prepare another challenge. For Transferring, reconcile the returned videoId. Only if resumable is true and the same transfer is still authorized, explicitly choose resume to check the TUS offset and continue the existing resource. An interrupted PUT or multipart POST requires provider reconciliation. Uploaded recovers the receipt, never authorizes repeating a dispatched completion. Use [tracked recovery](../../soho-graphql/references/master-api.md#tracked-mutations) on unknown completion. Never create another draft to repair placement.

## Prepend a verified library video

For an explicit edit, process one lesson at a time. Verify the numeric LearningVideo UID, access and Ready state. Re-read the destination and preserve all current item IDs, ordering, settings, homework links, timecodes and layout. Stop on concurrent changes, unclear inheritance effects, incompatible layout or an existing matching block. A matching first block needs no write.

Use the actual target's `academicLessonUpdateContent` with academicLessonId or `lessonUpdateContent` with lessonId after inspecting the live input. Choose a fresh block UID and checkpoint it. Set `request.extra.contentItemId` to that UID. Include the same new block with that `uid`, `kind: Video`, `indexKeyInternal: ""`, `video: {name, videoId}` and no external URL **first** in `request.content.items`, followed by the original items converted to valid inputs in order. The original first UID anchors the insertion. Sending only the new item can append it. Preserve explicit zone layout with the new UID first in the intended zone and an aligned item order. Never invent Streaming blocks or drop unrepresentable fields. Do not send a replacement without extra.

Read back the first block UID, hosted video UID, exact count, all previous blocks and layout before continuing. On a lost response follow [tracked recovery](../../soho-graphql/references/master-api.md#tracked-mutations). Never upload again to fix a placement error.

## Checks

- A lecture and a summary share a title. Keep both candidates unresolved until the lesson mapping is clear.
- A small local MP4 and a large original both need native hosting. Never prepare either as an ordinary attachment for this task.
- A verified library video belongs before a quiz. Confirm the quiz keeps its UID and homework link. If the video is already second, report the placement conflict instead of duplicating it.
