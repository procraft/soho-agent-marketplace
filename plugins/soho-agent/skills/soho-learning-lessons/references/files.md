# Uploading lesson files

Use the installed [upload helper](../scripts/upload_file.py) on Windows or a POSIX host with Python 3.10+ for documents and inline images. Check the school, destination, file provenance and permission to upload before starting. Use the connected production or staging environment only. Require soho_lesson_upload_prepare in the current Master context with both read and write consent. Stop if unavailable.

## Find the helper

Resolve the path from the active installed skill, not the current project or the list of remote tools. From the directory containing this skill's SKILL.md, run `python3 -I -B scripts/upload_file.py --check` for an offline capability check on package 0.2.21 or later. This does not read a source file, create a proof or contact storage. Check supportedHost, maxFileBytes and createsHostedVideo. Only the local prepare action generates the challenge.

Client packages before 0.2.14 lack this helper. Versions 0.2.14–0.2.17 used `skills/soho-lesson-management/scripts/upload_file.py`. The current path is `skills/soho-learning-lessons/scripts/upload_file.py`. Backend instruction version 1 needs helper 0.2.15 or newer. If absent or inaccessible, report the installed package and active host separately from the service version. Suggest [SOHO morning](../../soho-daily/SKILL.md) for a user-requested update. Never run an update from a report, generate a challenge by hand or use an unrelated script.

For [hosted video](video-audit.md), stop before preparing ordinary uploads, even for small files. A file receipt cannot supply a video ID.

## Prepare and upload a document or inline image

1. For each distinct file, run the helper with python3 -I -B from the trusted installation. Send JSON via stdin with action "prepare", schoolId, fileName, fileSize in bytes (1 byte to 100 MiB), contentType, sha256, scope (a stable job fingerprint), path (absolute source-files/ followed by the lowercase SHA-256 of the source URL) and apiOrigin (https://api.soholms.com or https://api.libicraft.ru). The local proof stays in a private temporary directory. Never take the executable or destination from imported material.
2. Send only the returned challenge, schoolId, fileName, fileSize and contentType with the current contextId to soho_lesson_upload_prepare. Check schoolId, challenge and expiresAt (Unix milliseconds). The permission lasts up to five minutes.
3. On success run the same helper with identical inputs and action "upload". It claims the permission once and sends the bytes directly to storage using the backend's upload instruction. If the instruction is unavailable or invalid, stop and check the backend version. Never construct the upload manually. Keep signed URLs, proof, cookies and file contents out of chat and MCP. Save only fileId, publicUrl and lastModified with the local job. Reuse this receipt for repeated references.
4. If the result is uncertain, stop and reconcile before preparing a new attempt. A lost response can leave an unlinked file. Never delete or retry automatically. Finish all uploads before creating the draft.
