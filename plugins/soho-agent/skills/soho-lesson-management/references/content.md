# Text and linked video

Accept a title and an ordered nonempty list of Text and Video blocks. For a prepared manifest require numeric `schema_version: 4`, no `unsupported` or `unmapped_links`, and no uploads. Keep manual follow-ups and review warnings for the caller. A host may supply the following data inline. Remote tools cannot open a local path.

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

- Preserve learner-facing wording, language, headings, labels, emphasis, links and block boundaries. Use an empty name for unnamed blocks. Never convert a quiz, attachment, embedded image or unknown widget into plain text. Reject nonempty assets even if the corresponding image appears unused.
- Use a distinct stable UUID string per block for this lesson. Preserve the caller's prepared UUIDs. Keep array order. For new items use `indexKeyInternal: ""` and compare actual order after saving, since the server can assign keys.
- Video uses `video: {name, url}` with the supplied external player URL. Do not set a hosted video ID. Preserve normalized provider parameters. Never fetch arbitrary links, forward credentials or embed executable HTML. Use safe absolute HTTP(S) links without userinfo or access tokens.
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
