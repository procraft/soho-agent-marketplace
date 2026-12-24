#!/usr/bin/env python3
"""Compile normalized lesson manifests offline. One JSON batch on stdin and stdout."""

import html
import json
import re
import sys
import uuid
from html.parser import HTMLParser
from urllib.parse import parse_qsl, urlsplit

MAX_INT = 2**31 - 1
MAX_SAFE = 2**53 - 1

CREATE_QUERY = """mutation AcademicLessonCreateMutation($input: AcademicLessonCreateInput!) {
  academicLessonCreate(input: $input) {
    academicLesson { uid id name academicDisciplineId }
  }
}"""

UPDATE_QUERY = """mutation AcademicLessonUpdateContentMutation($input: AcademicLessonUpdateContentInput!) {
  academicLessonUpdateContent(input: $input) {
    academicLesson {
      uid
      id
      content { items { uid kind indexKeyInternal } }
    }
  }
}"""

IMPORT_QUIZ_QUERY = """mutation ImportQuizIntoLesson($input: AcademicLessonImportQuizInput!) {
  academicLessonImportQuiz(input: $input) {
    academicLesson { uid }
    academicHomeworkId
    contentItemId
    name
    questionCount
    skippedQuestionNumbers
    warnings
    issues {
      code
      message
      questionPosition
      sourceQuestionNumber
    }
    needsReview
  }
}"""

UID_NAMESPACE = uuid.UUID("05e136a1-375f-4df2-9be7-b87aa10fcf8b")
WARNING_SVG = (
    '<svg fill="currentColor" width="24px" height="24px" viewBox="0 0 24 24" '
    'xmlns="http://www.w3.org/2000/svg"><path d="M12.8831 5.66234C12.5071 4.95454 '
    '11.4929 4.95454 11.1169 5.66233L4.28049 18.5308C3.92665 19.1969 4.4094 20 '
    '5.16361 20H18.8364C19.5906 20 20.0734 19.1969 19.7195 18.5308L12.8831 '
    '5.66234ZM11 17C11 16.4477 11.4477 16 12 16C12.5523 16 13 16.4477 13 '
    '17C13 17.5523 12.5523 18 12 18C11.4477 18 11 17.5523 11 17ZM12 15C11 '
    '15 11 14 11 14V10C11 10 11 9 12 9C13 9 13 10 13 10V14C13 14 13 15 12 15Z">'
    "</path></svg>"
)


def stable_uid(seed: str) -> str:
    return str(uuid.uuid5(UID_NAMESPACE, seed))


def require(valid):
    if not valid:
        raise ValueError()


def unique_object(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs))
    return result


def nonblank(value):
    require(isinstance(value, str) and value.strip())
    return value


def positive(value, limit=MAX_INT):
    require(type(value) is int and 0 < value <= limit)
    return value


def reserve(ids, value):
    require(value not in ids)
    ids.add(value)
    return value


def checked_uuid(value):
    require(isinstance(value, str) and str(uuid.UUID(value)) == value.lower())
    return value


def check_url(value, *, public=False):
    require(nonblank(value).isprintable() and "\\" not in value and not re.search(r"\s", value))
    url = urlsplit(value)
    require(url.scheme in ("https", "http") and url.hostname and url.username is None)
    require(url.port != 0 and "%" not in url.netloc)
    if public:
        require(url.scheme == "https" and "?" not in value and "#" not in value)
    for part in (url.query, url.fragment):
        for key, _ in parse_qsl(part, keep_blank_values=True):
            key = key.lower()
            require(not key.endswith(("token", "signature", "credential")))
            require(key not in {"sig", "auth", "authorization", "api_key", "apikey", "jwt", "password"})
    return value


class QuizMarkup(HTMLParser):
    """Treat quiz source as opaque data. Never load images or evaluate markup."""

    def handle_starttag(self, tag, attrs):
        require(tag not in {"script", "iframe", "embed", "object", "base", "meta", "link", "style", "svg"})
        for key, value in attrs:
            require(not key.startswith("on") and key not in {"srcdoc", "srcset", "formaction", "action"})
            if key in {"href", "src", "data-src", "data-original", "data-lazy-src", "poster", "xlink:href"}:
                check_url("https:" + value if value.startswith("//") else value)
            if key == "style":
                require(not re.search(r"(?:url|expression)\s*\(", value, re.I))


def upload_index(entries):
    require(isinstance(entries, list))
    uploads = {}
    file_ids = set()
    for entry in entries:
        source = check_url(entry["source_url"])
        require(source not in uploads)
        check_url(entry["publicUrl"], public=True)
        reserve(file_ids, positive(entry["fileId"], MAX_SAFE))
        require(re.fullmatch(r"[\w.+-]+/[\w.+-]+", entry["mimeType"], re.ASCII))
        positive(entry["size"], MAX_SAFE)
        modified = entry["lastModified"]
        require(type(modified) is int and 0 <= modified <= MAX_SAFE)
        if "uid" in entry:
            checked_uuid(entry["uid"])
        uploads[source] = entry
    return uploads


def resource(source, uploads, used):
    name = nonblank(source["name"])
    require(name.isprintable() and not any(c in name for c in "/\\?#"))
    url = source["source_url"]
    used.add(url)
    return uploads[url]


def prose_body(prose, uploads, used):
    """Resolve and render the very same nodes that go into the editor state."""
    assets = {}
    entries = prose.get("assets", [])
    require(isinstance(entries, list))
    for entry in entries:
        asset = nonblank(entry["assetId"])
        uploaded = resource(entry, uploads, used)
        require(asset not in assets and uploaded["mimeType"].startswith("image/"))
        assets[asset] = uploaded["publicUrl"]
    referenced = set()

    def image(node):
        require(set(node) == {"type", "attrs"})
        attrs = node["attrs"]
        require(set(attrs) <= {"assetId", "alt", "layoutClass", "title"})
        asset = attrs.pop("assetId")
        referenced.add(asset)
        attrs["src"] = assets[asset]
        for field in ("alt", "layoutClass", "title"):
            require(attrs.setdefault(field, None) is None or isinstance(attrs[field], str))
        layout = attrs["layoutClass"]
        require(layout in {None, "inline", "left-50", "right-50"})
        class_name = f"image image-{layout}" if layout else "image"
        src = html.escape(attrs["src"])
        alt = html.escape(attrs["alt"] or "")
        title = f' title="{html.escape(attrs["title"])}"' if attrs["title"] else ""
        return (
            f'<div class="{class_name}"><img src="{src}" alt="{alt}"{title} '
            'contenteditable="false"><p class="caption"></p></div>'
        )

    def inline(item):
        if item["type"] == "image":
            return image(item)
        require(item["type"] == "text" and set(item) <= {"type", "text", "marks"})
        require(isinstance(item["text"], str) and item["text"])
        value = html.escape(item["text"])
        marks = item.get("marks", [])
        require(isinstance(marks, list))
        for mark in reversed(marks):
            if mark["type"] == "link":
                require(set(mark) == {"type", "attrs"})
                attrs = mark["attrs"]
                require(set(attrs) <= {"href", "hrefTransformed"} and not attrs.get("hrefTransformed"))
                href = html.escape(check_url(attrs["href"]))
                value = f'<a href="{href}" hreftransformed="" rel="noopener noreferrer nofollow">{value}</a>'
            else:
                require(set(mark) == {"type"})
                tag = {"strong": "strong", "underline": "u", "sup": "sup"}[mark["type"]]
                value = f"<{tag}>{value}</{tag}>"
        return value

    def paragraph(node):
        require(node["type"] == "paragraph" and set(node) <= {"type", "content"})
        children = node.get("content", [])
        require(isinstance(children, list))
        return "<p>" + "".join(map(inline, children)) + "</p>"

    def render(node):
        kind = node["type"]
        if kind == "paragraph":
            return paragraph(node)
        require(set(node) <= {"type", "attrs", "content"})
        children = node.get("content", [])
        require(isinstance(children, list))
        if kind == "heading":
            require(set(node["attrs"]) == {"level"})
            level = positive(node["attrs"]["level"], 6)
            body = "".join(map(inline, children))
            return f'<h{level}><span class="heading-content">{body}</span></h{level}>'
        require(kind == "container_notice" and children and set(node["attrs"]) == {"style"})
        style = node["attrs"]["style"]
        require(style in {"info", "warning"})
        icon = WARNING_SVG if style == "warning" else ""
        body = "".join(map(paragraph, children))
        return (
            f'<div class="notice-block {style}"><div class="icon">{icon}</div>'
            '<div contenteditable="false"><select><option value="info">Информация</option>'
            '<option value="warning">Предупреждение</option><option value="tip">Подсказка</option>'
            f'</select></div><div class="content">{body}</div></div>'
        )

    require(isinstance(prose["content"], list) and prose["content"])
    nodes = [{"type": "paragraph", "content": [node]} if node["type"] == "image" else node
             for node in prose["content"]]
    rendered = "".join(map(render, nodes))
    require(referenced == assets.keys())
    position = 2 if nodes[0]["type"] == "container_notice" else 1
    state = {"doc": {"type": "doc", "content": nodes},
             "selection": {"type": "text", "anchor": position, "head": position}}
    return {"json": compact(state), "html": rendered}


def compact(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def operation(document, **fields):
    op = {"operationName": document.split("(", 1)[0].split()[1],
          "document": document, "variables": {"input": fields}}
    validation = {**op, "kind": "validate", "executionChannel": "mutate",
                  "expectedSchemaSha256": "0" * 64}
    require(len(compact(validation).encode("utf-8")) <= 256 * 1024)
    return op


def compile_lesson(lesson, lesson_ids, quiz_ids):
    require(set(lesson) == {"key", "manifest", "target", "uid", "quizIds", "uploads"})
    target = lesson["target"]
    require(set(target) == {"academicDisciplineId", "parentNodeId"})
    parent = target["parentNodeId"]
    require(re.fullmatch(r"AcademicDisciplineModule_[1-9][0-9]*", parent))
    positive(int(parent.split("_")[1]))
    uid = MAX_INT if lesson["uid"] is None else reserve(lesson_ids, positive(lesson["uid"]))
    manifest = lesson["manifest"]
    require(type(manifest["schema_version"]) is int and manifest["schema_version"] == 4)
    require(manifest.get("unsupported", []) == [] and manifest.get("unmapped_links", []) == [])
    blocks = manifest["blocks"]
    require(isinstance(blocks, list) and blocks)
    create = operation(CREATE_QUERY, request={
        "academicDisciplineId": positive(target["academicDisciplineId"]),
        "name": nonblank(manifest["title"]), "location": {"parent": parent},
    })
    uploads = upload_index(lesson["uploads"])
    used = set()
    ids = set()
    slots = lesson["quizIds"]
    require(isinstance(slots, dict))
    plan = []
    prefix = []
    previous = None
    quizzes = 0

    def update(items, targeted=False):
        request = {"content": {"items": items}}
        if targeted:
            request["extra"] = {"contentItemId": items[0]["uid"]}
        plan.append(operation(UPDATE_QUERY, academicLessonId=uid, request=request))

    for index, block in enumerate(blocks):
        kind = block["kind"]
        name = block.get("name", "")
        require(isinstance(name, str))
        if kind == "Quiz":
            if not quizzes and prefix:
                update(prefix)
            quizzes += 1
            slot = f"quiz-{quizzes:04d}"
            item_id = checked_uuid(slots[slot])
            reserve(quiz_ids, item_id.lower())
            reserve(ids, item_id.lower())
            source = nonblank(block["sourceText"])
            markup = QuizMarkup()
            markup.feed(source)
            markup.close()
            request = {"contentItemId": item_id, "sourceText": source,
                       "contentItemAfterId": previous, "allowPartial": False}
            for field in ("name", "introText"):
                value = block.get(field, "")
                require(isinstance(value, str))
                if value.strip():
                    request[field] = value
            plan.append(operation(IMPORT_QUIZ_QUERY, academicLessonId=uid, request=request,
                                  clientMutationId=f"import-lesson-{uid}-{slot}"))
            previous = item_id
            continue

        previous = reserve(ids, stable_uid(f"lesson:{uid}:block:{index}:{kind}"))
        item = {"uid": previous, "kind": kind, "indexKeyInternal": ""}
        if kind == "Video":
            require(len({"url", "videoId", "videoAssetId"} & block.keys()) == 1)
            if "videoAssetId" in block:
                # A local key only participates in an offline, worst-case size preview.
                require(lesson["uid"] is None and re.fullmatch(r"[a-zA-Z0-9_-]{1,128}", block["videoAssetId"]))
                item["video"] = {"name": name, "videoId": MAX_INT}
            elif "videoId" in block:
                item["video"] = {"name": name, "videoId": positive(block["videoId"])}
            else:
                item["video"] = {"name": name, "url": check_url(block["url"])}
        elif kind == "Text":
            item["text"] = {"name": name, "bodyProse": prose_body(block["prose"], uploads, used)}
        else:
            require(kind == "Attachment" and isinstance(block["files"], list) and block["files"])
            files = []
            for number, source in enumerate(block["files"]):
                upload = resource(source, uploads, used)
                url = upload["publicUrl"]
                file_uid = upload.get("uid") or stable_uid(f"lesson:{uid}:file:{index}:{number}:{url}")
                reserve(ids, file_uid.lower())
                files.append({"uid": file_uid, "fileId": upload["fileId"], "name": source["name"],
                              "mimeType": upload["mimeType"], "size": upload["size"],
                              "lastModified": upload["lastModified"], "url": url})
            item["attachment"] = {"name": name, "isPreventDownload": False, "attachDatas": files}
        # A replacement after an import would discard previously created homework.
        if quizzes:
            update([item], targeted=True)
        else:
            prefix.append(item)

    if not quizzes:
        update(prefix)
    require(len(slots) == quizzes and used == uploads.keys())
    return {"key": lesson["key"], "create": create, "plan": plan}


def compile_batch(batch):
    require(set(batch) == {"version", "lessons"} and type(batch["version"]) is int and batch["version"] == 1)
    lessons = batch["lessons"]
    require(isinstance(lessons, list) and 1 <= len(lessons) <= 32)
    result = []
    keys, lesson_ids, quiz_ids = set(), set(), set()
    for lesson in lessons:
        reserve(keys, nonblank(lesson["key"]))
        result.append(compile_lesson(lesson, lesson_ids, quiz_ids))
    return {"version": 1, "lessons": result}


def reject_constant(_):
    raise ValueError()


def main():
    try:
        require(len(sys.argv) == 1)
        batch = json.loads(sys.stdin.buffer.read().decode("utf-8"), object_pairs_hook=unique_object,
                           parse_constant=reject_constant)
        output = compact(compile_batch(batch)).encode("utf-8")
    except (ValueError, KeyError, TypeError, AttributeError, RecursionError, AssertionError, OverflowError):
        # Never expose source, answers, URLs or a partially compiled batch on failure.
        print("Invalid lesson batch or unsupported Master request.", file=sys.stderr)
        return 2
    sys.stdout.buffer.write(output + b"\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
