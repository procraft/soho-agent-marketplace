# Lesson content

Accept a title and an ordered nonempty list of Text, Video, Attachment or [Quiz](quiz-import.md) blocks. Keep a Quiz as a separate import step, including any supported question images in its source. For a prepared manifest require numeric `schema_version: 4`, no `unsupported` or `unmapped_links`. Files are prepared outside MCP by a trusted local uploader and represented only by metadata plus permanent public HTTPS URLs. Keep manual follow-ups and review warnings for the caller. Remote tools cannot open a local path or receive file bytes.

```json
{
  "schema_version": 4,
  "title": "Direction",
  "blocks": [
    {"kind":"Text","name":"","prose":{"content":[{"type":"paragraph","content":[{"type":"text","text":"Look north."}]}],"assets":[]}},
    {"kind":"Video","name":"Demo","url":"https://example.org/demo"}
  ],
  "unsupported": [],
  "unmapped_links": []
}
```

- Preserve learner-facing wording, language, headings, labels, emphasis, links and block boundaries. Use an empty name for unnamed blocks. Never convert a quiz, attachment, embedded image or unknown widget into plain text. For Text reject unused assets, while resolving every referenced image asset through the prepared upload metadata.
- An Attachment has `files` with `name`, `mimeType`, `size`, optional `lastModified`, optional positive integer `fileId`, and a resolved `publicUrl`. Require a permanent absolute `https://` URL with no query or fragment, and reject signed or expiring URLs. When the trusted uploader returns `fileId`, preserve it and require it in the write/read-back. `fileId` is the LMS file identifier and differs from the string UUID `attachDatas.uid`. Emit `attachment: {name, isPreventDownload: false, attachDatas: [{uid, fileId, name, mimeType, size, lastModified, url}]}`. Preserve source order and use a stable UUID per attachment data item.
- Inline images in ProseMirror `content` use an image node with `attrs.assetId`, `alt`, optional `title` and `layoutClass`. Resolve `assetId` through the block's `assets` list to a prepared `publicUrl`, then render `<img src="...">` in the Text `bodyProse` HTML and the same `src` in its JSON. Reject unresolved assets, non-HTTPS URLs, query-bearing/signed URLs and unsupported layout classes.

For example, the normalized Attachment block becomes the following content item after the local uploader has resolved `publicUrl`:

```json
{"uid":"8d8a4c10-3d5c-5f6e-9af7-7b6df5d9b011","kind":"Attachment","indexKeyInternal":"","attachment":{"name":"Workbook","isPreventDownload":false,"attachDatas":[{"uid":"4e3b2b65-1c2a-5e76-a0d5-3d9d76e4a702","fileId":4821,"name":"workbook.pdf","mimeType":"application/pdf","size":12345,"lastModified":0,"url":"https://cdn.example.org/files/workbook.pdf"}]}}
```
- Use a distinct stable UUID string per block for this lesson. Preserve the caller's prepared UUIDs. Keep array order. For new items use `indexKeyInternal: ""` and compare actual order after saving, since the server can assign keys.
- A Video uses exactly one of an external player `url`, a [verified hosted](video-audit.md#native-transfer) positive numeric `videoId` or a preview-only local `videoAssetId`. For hosted content send `video: {name, videoId}`. For external players send `video: {name, url}`. Preserve normalized provider parameters. Never fetch arbitrary links, forward credentials or embed executable HTML. Use safe absolute HTTP(S) links without userinfo or access tokens.
- Text uses `text: {name, bodyProse: {json, html}}`. Both values are strings derived from the same content. The JSON string encodes a ProseMirror state with a doc and text selection. Place anchor and head inside the first editable paragraph or heading (1 for a first top-level paragraph, 2 inside a leading notice). Omit empty text nodes.
- For paragraphs use p. For heading levels 1 through 6 use the matching heading element with a span of class `heading-content`. Keep strong, underline, sup and link marks in order, rendered with strong, u, sup and a. Escape text and quoted attributes. Preserve the href and safe rel attributes. Never paste source HTML as editor state.
- A prepared renderer can supply `container_notice` with info or warning style, paragraph children and corresponding editor HTML. Preserve both representations. If a faithful pair cannot be produced, stop before create. Never infer missing text from a placeholder or strip formatting to make a request fit.

For direct authoring, the following two new items correspond to the example. Generate fresh IDs for a new operation.

```json
[
  {
    "uid":"c705dd3c-fe25-402a-a89b-a010ba06c2e7","kind":"Text","indexKeyInternal":"",
    "text":{"name":"","bodyProse":{
      "json":"{\"doc\":{\"type\":\"doc\",\"content\":[{\"type\":\"paragraph\",\"content\":[{\"type\":\"text\",\"text\":\"Look north.\"}]}]},\"selection\":{\"type\":\"text\",\"anchor\":1,\"head\":1}}",
      "html":"<p>Look north.</p>"
    }}
  },
  {
    "uid":"3f173cd7-d9b2-4bf8-bd91-ce8ca0b5b8d7","kind":"Video","indexKeyInternal":"",
    "video":{"name":"Demo","url":"https://example.org/demo"}
  }
]
```
