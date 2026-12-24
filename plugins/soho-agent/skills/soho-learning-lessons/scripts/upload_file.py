"""Prepare one lesson file, then redeem the local proof after MCP approval."""

import base64
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import stat
import sys
import tempfile
from urllib.parse import urlsplit
from urllib.request import build_opener, HTTPRedirectHandler, Request


TRUSTED_ORIGINS = ("https://api.soholms.com", "https://api.libicraft.ru")


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


MAX_FILE_BYTES = 100 * 1024 * 1024


def require(condition):
    if not condition:
        raise ValueError("Invalid upload")


def https(value, signed=False):
    parsed = urlsplit(value)
    require(parsed.scheme == "https" and parsed.hostname and parsed.username is None
            and "#" not in value and "\\" not in value and (signed or "?" not in value)
            and not any(c.isspace() or ord(c) < 32 for c in value))
    return value


def unique_object(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs))
    return result


def upload_request(instruction, fields, stream):
    url = https(instruction["uploadUrl"], signed=True)
    method = instruction.get("method")
    headers = instruction.get("headers")
    require(url != instruction["publicUrl"] and method in ("PUT", "POST") and isinstance(headers, dict))
    # Keep HTTP routing, credentials and message framing out of custom upload headers.
    blocked = {"host", "authorization", "cookie", "proxy-authorization", "connection",
               "proxy-connection", "transfer-encoding", "upgrade", "expect", "trailer", "te", "keep-alive"}
    normalized = {}
    for name, value in headers.items():
        require(re.fullmatch(r"[!#$%&'*+.^_`|~0-9A-Za-z-]+", name))
        key = name.lower()
        require(key not in blocked and key not in normalized)
        require(isinstance(value, str) and value.isascii() and value.isprintable())
        normalized[key] = value
    require(normalized.get("content-type") == fields["contentType"]
            and normalized.get("content-length") == str(fields["fileSize"]))
    return Request(url, method=method, data=stream, headers=headers)


def claim(origin, fields, stream, modified):
    require(origin in TRUSTED_ORIGINS)
    client = build_opener(NoRedirect())
    request = Request(origin + "/agent/master/lesson-upload/claim",
                      data=json.dumps({**fields, "instructionVersion": 1}).encode(),
                      headers={"Content-Type": "application/json"})
    with client.open(request, timeout=60) as response:
        require(response.status == 200 and response.headers.get_content_type() == "application/json")
        body = response.read(65537)
        require(len(body) <= 65536)
        signed = json.loads(body, object_pairs_hook=unique_object)
    uid = signed["uid"]
    require(type(uid) is int and 0 < uid < 2**53)
    for key, source in [("schoolId", "schoolId"), ("name", "fileName"),
                        ("size", "fileSize"), ("mimeType", "contentType")]:
        require(type(signed[key]) is type(fields[source]) and signed[key] == fields[source])
    public = https(signed["publicUrl"])
    upload = upload_request(signed, fields, stream)
    with client.open(upload, timeout=300) as response:
        require(200 <= response.status < 300)
    return {"fileId": uid, "publicUrl": public, "lastModified": modified}


def run(data):
    origin = data["apiOrigin"]
    require(origin in TRUSTED_ORIGINS)
    fields = {k: data[k] for k in ("schoolId", "fileName", "fileSize", "contentType")}
    require(type(fields["schoolId"]) is int and fields["schoolId"] > 0
            and type(fields["fileSize"]) is int and 0 < fields["fileSize"] <= MAX_FILE_BYTES)
    path = Path(data["path"])
    require(path.is_absolute() and path.parent.name == "source-files" and not path.parent.is_symlink()
            and re.fullmatch("[a-f0-9]{64}", path.name) and path.is_file())
    before = path.lstat()
    require(not path.is_symlink() and not any(getattr(meta, "st_file_attributes", 0) & 0x400
                                              for meta in (before, path.parent.lstat())))
    flags = os.O_RDONLY | (os.O_BINARY if os.name == "nt" else os.O_NOFOLLOW | os.O_NONBLOCK)
    with tempfile.TemporaryFile() as snapshot, os.fdopen(os.open(path, flags), "rb") as stream:
        info = os.fstat(stream.fileno())
        require(os.path.samestat(before, info) and stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and info.st_size == fields["fileSize"])
        digest = hashlib.sha256()
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            if snapshot.tell() + len(chunk) > info.st_size:
                raise ValueError
            snapshot.write(chunk)
            digest.update(chunk)
        require(snapshot.tell() == info.st_size and digest.hexdigest() == data["sha256"])
        snapshot.seek(0)
        # Keep the one-use proof outside the lesson, including when a reader owns its files.
        root = (Path.home() / ".soho-lesson-files" if os.name == "nt" else
                Path(tempfile.gettempdir()) / ("soho-lesson-" + str(os.getuid())))
        root.mkdir(mode=0o700, exist_ok=True)
        meta = root.lstat()
        require(stat.S_ISDIR(meta.st_mode) and not getattr(meta, "st_file_attributes", 0) & 0x400)
        if os.name != "nt":
            require(meta.st_uid == os.getuid() and meta.st_mode & 0o077 == 0)
        action = data.pop("action")
        key = hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()
        proof = root / key
        if action == "prepare":
            verifier = secrets.token_urlsafe(32)
            with tempfile.NamedTemporaryFile(dir=root, delete=False) as out:
                out.write(verifier.encode())
            os.replace(out.name, proof)
            challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).decode().rstrip("=")
            return {**fields, "challenge": challenge}
        require(action == "upload" and not proof.is_symlink())
        verifier = proof.read_text("ascii")
        proof.unlink()
        return claim(origin, {**fields, "verifier": verifier}, snapshot, info.st_mtime_ns // 1_000_000)


if __name__ == "__main__":
    try:
        if sys.argv[1:] == ["--check"]:
            print(json.dumps({"helper": "lesson-upload.v1", "instructionVersion": 1,
                              "supportedHost": os.name in ("posix", "nt") and sys.version_info >= (3, 10),
                              "maxFileBytes": MAX_FILE_BYTES, "createsHostedVideo": False}))
        elif len(sys.argv) == 1:
            print(json.dumps(run(json.loads(sys.stdin.buffer.read().decode("utf-8")))))
        else:
            sys.exit("Use --check for offline inspection or pass one JSON request on stdin.")
    except Exception:
        # Transport errors can contain the signed storage URL.
        sys.exit("Upload incomplete. Reconcile the file before preparing a new attempt.")
