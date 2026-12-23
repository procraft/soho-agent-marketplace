# Hosted lesson video

Use [SOHO GraphQL](../../soho-graphql/SKILL.md) and [batch execution](../../soho-graphql/references/batches.md). Separate an inventory, a filename match, an upload and a lesson edit. A request to find missing videos authorizes no upload or edit.

## Inventory and matching

1. Confirm the discipline, lesson type and scope. Read all tree pages for lesson IDs and titles. Fetch only the relevant content fields in bounded ID groups. Compare returned IDs with the requested set. Missing or inaccessible content stays unknown.
2. Count each lesson once. Inspect every Video block. Distinguish a hosted reference (`video.videoId` or nested `video.video.uid` where exposed), external link only, neither and unknown. Report processing or unavailable videos separately. A hosted video can also expose a fallback URL. Check `video { video { uid status } }` where available before classifying a link. A reference does not prove playback. An attachment with a video MIME type is not a Video block.
3. Prefer a trusted source lesson ID and a stable file key. Group ambiguous candidates before asking. Preserve lecture versus summary, part number, edition and recording date. Use duration and authorized content inspection as supporting evidence when needed. A unique filename match alone is a candidate. Never assign one file to multiple lessons or replace a recording without an agreed mapping.
4. Preview the intended placement, existing links and files already hosted. Confirm whether an existing linked video must remain. Keep unresolved lessons out of the write list.

## Original files

The [ordinary upload helper](files.md#find-the-helper) issues a file receipt. **No file size qualifies it to create a hosted video.** Its 100 MiB limit is unrelated to the school's video hosting limits. Never substitute fileId for videoId, request provider credentials through GraphQL, expose signed URLs or split, compress or publish originals to bypass a limit.

Use an existing authorized school-library video when the exact original is already hosted. Otherwise the supported transfer is through the school's native Master video uploader. It selects the school's provider, transfers the original and completes processing. The current plugin has no native video transfer helper. Report that specific boundary before attempting a write. If the user needs to upload in Master, identify only the missing files and their destinations. Resume by resolving the resulting video IDs in the correct school. Never infer upload success from a draft video record.

## Prepend a verified library video

For an explicit edit, process one lesson at a time. Verify the numeric LearningVideo UID, access and Ready state. Re-read the destination and preserve all current item IDs, ordering, settings, homework links, timecodes and layout. Stop on concurrent changes, unclear inheritance effects, incompatible layout or an existing matching block. A matching first block needs no write.

Use the actual target's `academicLessonUpdateContent` with academicLessonId or `lessonUpdateContent` with lessonId after inspecting the live input. Choose a fresh block UID and checkpoint it. Set `request.extra.contentItemId` to that UID. Include the same new block with that `uid`, `kind: Video`, `indexKeyInternal: ""`, `video: {name, videoId}` and no external URL **first** in `request.content.items`, followed by the original items converted to valid inputs in order. The original first UID anchors the insertion. Sending only the new item can append it. Preserve explicit zone layout with the new UID first in the intended zone and an aligned item order. Never invent Streaming blocks or drop unrepresentable fields. Do not send a replacement without extra.

Read back the first block UID, hosted video UID, exact count, all previous blocks and layout before continuing. On a lost response follow [tracked recovery](../../soho-graphql/references/master-api.md#tracked-mutations). Never upload again to fix a placement error.

## Checks

- A lecture and a summary share a title. Keep both candidates unresolved until the lesson mapping is clear.
- A small local MP4 and a large original both need native hosting. Never prepare either as an ordinary attachment for this task.
- A verified library video belongs before a quiz. Confirm the quiz keeps its UID and homework link. If the video is already second, report the placement conflict instead of duplicating it.
