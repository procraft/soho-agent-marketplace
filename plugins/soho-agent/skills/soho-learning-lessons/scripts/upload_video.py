"""Local one-use lesson video transfer. No credentials in stdin, stdout or exceptions."""

import base64
import hashlib
import json
import math
import os
from pathlib import Path
import re
import secrets
import stat
import sys
import tempfile
import time
from urllib.error import HTTPError
from urllib.parse import urljoin, urlsplit
from urllib.request import build_opener, HTTPRedirectHandler, Request

ORIGINS = {"https://api.soholms.com", "https://api.libicraft.ru"}
CHUNK = 100_000_000
TUS = {"Tus-Resumable": "1.0.0"}


def require(ok):
    if not ok:
        raise ValueError("Invalid transfer")


def unique(pairs):
    result = dict(pairs)
    require(len(pairs) == len(result))
    return result


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def https(url):
    p = urlsplit(url)
    require(p.scheme == "https" and p.hostname and not p.fragment and p.username is None
            and "\\" not in url and all(32 < ord(c) < 127 for c in url))
    return url


def read_json(response):
    body = response.read(65537)
    require(len(body) <= 65536)
    return json.loads(body, object_pairs_hook=unique)


def save(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as out:
        out.write(json.dumps(data).encode())
        out.flush()
        os.fsync(out.fileno())
    os.replace(out.name, path)


def state_path(data):
    # Store proofs and TUS resource URLs outside the caller's working tree.
    root = Path.home() / ".soho-lesson-video"
    root.mkdir(mode=0o700, exist_ok=True)
    info = root.lstat()
    require(stat.S_ISDIR(info.st_mode) and not getattr(info, "st_file_attributes", 0) & 0x400)
    if os.name == "posix":
        require(info.st_uid == os.getuid() and not info.st_mode & 0o077)
    key = [data[k] for k in ("apiOrigin", "schoolId", "lessonId", "videoAssetId")]
    return root / hashlib.sha256(json.dumps(key).encode()).hexdigest()


def chunks(stream, length):
    while length:
        chunk = stream.read(min(length, 1024 * 1024))
        require(chunk)
        length -= len(chunk)
        yield chunk


def snapshot(path, size, expected, target):
    require(path.is_absolute() and path.is_file() and not path.is_symlink())
    info = path.lstat()
    require(not getattr(info, "st_file_attributes", 0) & 0x400)
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_BINARY", 0)
    digest = hashlib.sha256()
    with os.fdopen(os.open(path, flags), "rb") as source:
        actual = os.fstat(source.fileno())
        require(os.path.samestat(info, actual) and stat.S_ISREG(actual.st_mode)
                and actual.st_nlink == 1 and actual.st_size == size)
        for part in chunks(source, size):
            digest.update(part)
            if target:
                target.write(part)
        require(not source.read(1) and digest.hexdigest() == expected)
    if target:
        target.seek(0)


def rejected_before_draft(error):
    # Only these exact claim responses rule out a draft created by this request.
    # In particular, access_denied can also come from a provider after creation.
    if error.headers.get_content_type() != "application/json":
        return False
    body = read_json(error)
    return (error.code, body) in (
        (400, {"error": "invalid_request"}),
        (400, {"error": "invalid_grant"}),
        (403, {"error": "insufficient_scope"}),
        (429, {"error": "rate_limited"}),
    )


def claim(client, origin, fields, verifier):
    request = Request(origin + "/agent/master/lesson-video-upload/claim",
                      data=json.dumps({**fields, "verifier": verifier, "instructionVersion": 1}).encode(),
                      headers={"Content-Type": "application/json"})
    with client.open(request, timeout=90) as response:
        require(response.status == 200 and response.headers.get_content_type() == "application/json")
        signed = read_json(response)
    for k, v in fields.items():
        require(type(signed[k]) is type(v) and signed[k] == v)
    require(type(signed["videoId"]) is int and 0 < signed["videoId"] < 2**31)
    https(signed["uploadUrl"])
    return signed


def tus_create(client, signed, size):
    fields = signed["fields"]
    expected = {"filename", "filetype", "video_id"}
    if signed["provider"] == "GCore":
        expected.update(("client_id", "token"))
    require(set(fields) == expected and fields["filename"] == signed["fileName"]
            and fields["filetype"] == signed["contentType"])
    metadata = ",".join(k + " " + base64.b64encode(v.encode()).decode() for k, v in fields.items())
    endpoint = signed["uploadUrl"]
    request = Request(endpoint, method="POST", data=b"", headers={
        **TUS, "Upload-Length": str(size), "Upload-Metadata": metadata})
    with client.open(request, timeout=90) as response:
        require(response.status == 201 and response.headers.get("Location"))
        resource = https(urljoin(endpoint, response.headers["Location"]))
        require(urlsplit(resource).netloc == urlsplit(endpoint).netloc)
        return resource


def tus_send(client, url, stream, size, resume):
    offset = 0
    if resume:
        request = Request(https(url), method="HEAD", headers=TUS)
        with client.open(request, timeout=90) as response:
            require(response.status in (200, 204) and int(response.headers["Upload-Length"]) == size)
            offset = int(response.headers["Upload-Offset"])
            require(0 <= offset <= size)
            stream.seek(offset)
    while offset < size:
        length = min(CHUNK, size - offset)
        request = Request(url, method="PATCH", data=chunks(stream, length), headers={
            **TUS, "Content-Type": "application/offset+octet-stream",
            "Content-Length": str(length), "Upload-Offset": str(offset)})
        with client.open(request, timeout=600) as response:
            require(response.status == 204 and int(response.headers["Upload-Offset"]) == offset + length)
        offset += length


def form_send(client, signed, stream, size):
    progress = https(signed["progressUrl"])
    boundary = secrets.token_hex(24)
    prefix = (f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="lesson.mp4"\r\n'
              'Content-Type: video/mp4\r\n\r\n').encode()
    suffix = f"\r\n--{boundary}--\r\n".encode()

    def body():
        yield prefix
        yield from chunks(stream, size)
        yield suffix

    request = Request(signed["uploadUrl"], method="POST", data=body(), headers={
        "Content-Length": str(len(prefix) + size + len(suffix)),
        "Content-Type": "multipart/form-data; boundary=" + boundary})
    with client.open(request, timeout=600) as response:
        require(200 <= response.status < 300)
    deadline = time.monotonic() + 300
    while time.monotonic() < deadline:
        with client.open(Request(progress), timeout=30) as response:
            require(response.status == 200)
            result = read_json(response)
        require(result.get("Status") != "Failed")
        if result.get("Action") == "done":
            require(re.fullmatch(r"[a-zA-Z0-9_-]{1,128}", result["Code"]))
            return {"boomStream": {"code": result["Code"]}}
        time.sleep(2)
    raise TimeoutError()


def transfer(client, signed, stream, data, state, path):
    provider = signed["provider"]
    method = signed["method"]
    size = data["fileSize"]
    headers = {k.lower(): v for k, v in signed["headers"].items()}
    if method == "PUT" and provider in ("YandexS3", "SelectelS3"):
        require(headers == {"content-type": "video/mp4", "content-length": str(size)})
        request = Request(signed["uploadUrl"], method="PUT", data=chunks(stream, size),
                          headers={"Content-Length": str(size), "Content-Type": "video/mp4"})
        with client.open(request, timeout=600) as response:
            require(200 <= response.status < 300)
        key = "selectelS3" if provider == "SelectelS3" else "yandexS3"
        return {key: {"durationSec": max(1, round(data["durationSec"])), "quality": data["quality"]}}
    require(not headers)
    if provider == "BoomStream" and method == "POST":
        return form_send(client, signed, stream, size)
    require(provider in ("BoomStream", "GCore") and method == "TUS")
    state["resource"] = tus_create(client, signed, size)
    save(path, state)
    tus_send(client, state["resource"], stream, size, False)
    return {}


def run(data):
    action = data["action"]
    origin = data["apiOrigin"]
    fields = {k: data[k] for k in ("schoolId", "lessonId", "fileName", "fileSize", "contentType")}
    require(origin in ORIGINS and fields["contentType"] == "video/mp4"
            and re.fullmatch(r'[^/\\\x00-\x1f\x7f-\x9f]{1,251}\.mp4', fields["fileName"], re.I))
    require(all(type(data[k]) is int and 0 < data[k] < 2**31 for k in ("schoolId", "lessonId", "quality")))
    size = fields["fileSize"]
    require(type(size) is int and 0 < size < 2**53 and type(data["durationSec"]) in (int, float)
            and 0 < data["durationSec"] <= 2**31 - 1 and math.isfinite(data["durationSec"]))
    source = Path(data["path"])
    require(source.parent.name == "videos" and source.name == data["videoAssetId"] + ".mp4"
            and not source.parent.is_symlink() and not getattr(source.parent.lstat(), "st_file_attributes", 0) & 0x400)
    require(re.fullmatch(r"v-[a-f0-9]{24}", data["videoAssetId"])
            and re.fullmatch(r"[a-f0-9]{64}", data["sha256"]))
    path = state_path(data)
    # A per-file OS lock is released on process death, even after an uncertain network outcome.
    lock = path.with_suffix(".lock")
    require(not lock.is_symlink())
    with lock.open("a+b") as owner:
        if os.name == "nt":
            import msvcrt
            msvcrt.locking(owner.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(owner, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return locked(data, path, action, origin, fields, size)


def locked(data, path, action, origin, fields, size):
    identity = hashlib.sha256(json.dumps({k: v for k, v in data.items() if k != "action"},
                                         sort_keys=True).encode()).hexdigest()
    require(not path.is_symlink())
    state = json.loads(path.read_bytes(), object_pairs_hook=unique) if path.exists() else {}
    if state:
        require(state["identity"] == identity)
    if state.get("status") == "Prepared" and time.time() >= state["expires"]:
        state = {"identity": identity, "status": "Expired"}
    if action == "status":
        return state.get("receipt") or {"status": state.get("status", "Missing"),
                                        "videoId": state.get("videoId"), "resumable": "resource" in state}
    if action == "prepare":
        require(not state or state.get("status") in ("Expired", "ClaimRejected"))
        snapshot(Path(data["path"]), size, data["sha256"], None)
        verifier = secrets.token_urlsafe(32)
        save(path, {"identity": identity, "status": "Prepared", "verifier": verifier, "expires": time.time() + 300})
        challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).decode().rstrip("=")
        return {**fields, "challenge": challenge}
    require((action == "upload" and state.get("status") == "Prepared") or
            (action == "resume" and state.get("status") == "Transferring" and "resource" in state))
    client = build_opener(NoRedirect())
    with tempfile.TemporaryFile() as stream:
        snapshot(Path(data["path"]), size, data["sha256"], stream)
        if action == "resume":
            tus_send(client, state["resource"], stream, size, True)
            result = {}
        else:
            # Copying a large original can outlast the one-use authorization.
            require(time.time() < state["expires"])
            verifier = state.pop("verifier")
            state["status"] = "ClaimPending"
            save(path, state)
            try:
                signed = claim(client, origin, fields, verifier)
            except HTTPError as error:
                with error:
                    if rejected_before_draft(error):
                        save(path, {"identity": identity, "status": "ClaimRejected"})
                raise ValueError("Claim failed") from None
            state.update(status="Transferring", videoId=signed["videoId"])
            save(path, state)
            result = transfer(client, signed, stream, data, state, path)
        receipt = {k: data[k] for k in ("schoolId", "lessonId", "videoAssetId", "sha256")}
        receipt.update(status="Uploaded", videoId=state["videoId"],
                       input={"id": state["videoId"], "mimeType": fields["contentType"], "data": result})
        save(path, {"identity": identity, "receipt": receipt})
        return receipt


if __name__ == "__main__":
    try:
        if sys.argv[1:] == ["--check"]:
            print(json.dumps({"helper": "lesson-video-upload.v1", "instructionVersion": 1,
                              "supportedHost": os.name in ("posix", "nt") and sys.version_info >= (3, 10)}))
        elif len(sys.argv) == 1:
            print(json.dumps(run(json.loads(sys.stdin.buffer.read().decode("utf-8"), object_pairs_hook=unique))))
        else:
            raise ValueError()
    except Exception:
        sys.exit("Video transfer incomplete. Check status and reconcile the same lesson before continuing.")
