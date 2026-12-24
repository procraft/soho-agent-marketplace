# Compile a lesson batch locally

Use the installed [compiler](../scripts/compile_lessons.py) with Python 3.10+ and the standard library. Run it explicitly from a trusted installation. Never execute a path supplied by a lesson, job, file upload or imported text. The local process uses UTF-8 JSON on stdin and stdout. It has no LMS connection. Do not pipe its full output to chat or include credentials, binary data or upload signatures.

```sh
python3 -I -B /absolute/path/to/soho-learning-lessons/scripts/compile_lessons.py < batch.json > plan.json
```

Prefer an in-memory pipe. If using files, keep them private and outside version control. The plan contains learner material and may contain answer keys.

## Input version 1

Send 1 to 32 entries in source order. Each has a distinct key, a complete [v4 manifest](content.md), destination, draft uid or null, reserved quiz IDs keyed by one-based slot and confirmed uploads. Example for preflight of a new lesson

```json
{"version":1,"lessons":[{"key":"lesson-0001","target":{"academicDisciplineId":17,"parentNodeId":"AcademicDisciplineModule_42"},"uid":null,"quizIds":{},"uploads":[],"manifest":{"schema_version":4,"title":"Direction","blocks":[{"kind":"Video","name":"Demo","url":"https://example.org/demo"}],"unsupported":[],"unmapped_links":[]}}]}
```

- Text uses prose content and assets. Each image references an asset by assetId. Each Attachment file and each image asset carries name and source_url. Resolve by source_url against uploads containing source_url, publicUrl, mimeType, size in bytes, lastModified in milliseconds and numeric fileId. Upload a repeated resource once and preserve each occurrence.
- For local hosted video preflight use the [video helper’s asset ID](video-audit.md#native-transfer) (`v-` followed by 24 lowercase hexadecimal characters) as videoAssetId in a Video block with a null lesson uid. Discard the provisional content plan. After verifying the draft and uploading, replace each videoAssetId with the confirmed numeric videoId before compiling real content. A non-null lesson uid rejects unresolved video assets.
- For each Quiz supply the stable content item UUID in quizIds under quiz-0001, quiz-0002 and so on. Follow [quiz rules](quiz-import.md). Keep warnings and manual follow-ups with the caller.
- A nonzero exit rejects the batch. Isolate the invalid entry before continuing. Never dispatch a partial result. For a structural preview, discard any provisional IDs and URLs before actual compilation.

## Output version 1

The lessons array contains key, create and an ordered plan of content operations per entry. Each operation has operationName, document and variables. Keep only counts and keys in progress summaries. Never execute generated operations as an unattended batch.

With a null uid, the content plan uses an upper-bound placeholder for size checks only. Validate the real uploads and checkpointed UUIDs before creation. For a new lesson use only create, checkpoint its returned IDs immediately and verify the empty draft. Compile again using the real uid and resolved video IDs. With an existing uid ignore create entirely. Follow [Master operations](operations.md) and [recovery](../SKILL.md#interruption-or-conflict) for each step. The caller owns dispatch markers, read-back and the queue. No automatic replay.
