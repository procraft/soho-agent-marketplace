"""Private, offline batch journal. See ../references/batches.md. No LMS calls."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import stat
import sys
import uuid
from contextlib import closing


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def unique_fields(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "Duplicate plan field.")
    return result


def read_plan():
    data = sys.stdin.buffer.read(2_000_001)
    require(len(data) <= 2_000_000, "Plan too large.")
    plan = json.loads(data, object_pairs_hook=unique_fields)
    require(isinstance(plan, dict) and set(plan) == {"revision", "school", "steps"}
            and type(plan["school"]) is int and plan["school"] > 0
            and isinstance(plan["revision"], str) and re.fullmatch("[a-f0-9]{64}", plan["revision"])
            and isinstance(plan["steps"], list) and 0 < len(plan["steps"]) <= 20000,
            "Expected source revision, numeric school and nonempty steps.")
    keys, targets = [], set()
    for step in plan["steps"]:
        require(isinstance(step, list) and len(step) == 2 and isinstance(step[0], str)
                and re.fullmatch("r[1-9][0-9]{0,5}", step[0]) and isinstance(step[1], list)
                and all(isinstance(t, str) and re.fullmatch("t[1-9][0-9]{0,5}", t) for t in step[1]),
                "Expected a row alias and target/action candidate aliases.")
        key, candidates = step
        require(len(candidates) == 1, f"{key}: resolve missing or ambiguous target before dispatch.")
        require(candidates[0] not in targets, f"{key}: duplicate target/action. Reconcile shared rows.")
        targets.add(candidates[0])
        keys.append(key)
    require(len(set(keys)) == len(keys), "Duplicate source step. Resolve the mapping first.")
    digest = hashlib.sha256(json.dumps(plan, sort_keys=True).encode()).hexdigest()
    return digest, keys


def journal(args):
    digest, keys = read_plan()
    path = args.file.absolute()
    parent = path.parent.lstat()
    require(os.name == "posix" and stat.S_ISDIR(parent.st_mode) and parent.st_uid == os.getuid()
            and not parent.st_mode & 0o077, "Use a private local directory (0700).")
    if args.command == "init":
        os.close(os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600))
    info = path.lstat()
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and info.st_uid == os.getuid()
            and not info.st_mode & 0o077, "Expected a private checkpoint file.")
    with closing(sqlite3.connect(path.as_uri() + "?mode=rw", uri=True)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        if args.command == "init":
            db.execute("CREATE TABLE plan (digest TEXT NOT NULL)")
            db.execute("INSERT INTO plan VALUES (?)", (digest,))
            db.execute("CREATE TABLE steps (key TEXT PRIMARY KEY, state TEXT NOT NULL)")
            db.executemany("INSERT INTO steps VALUES (?, 'ready')", [(key,) for key in keys])
        require(db.execute("SELECT digest FROM plan").fetchall() == [(digest,)],
                "School, source revision or mapping changed. Stop and reconcile.")
        states = dict(db.execute("SELECT key, state FROM steps ORDER BY rowid"))
        require(list(states) == keys and set(states.values()) <= {"ready", "pending", "saved", "verified"},
                "Invalid checkpoint. Reconcile the entire plan.")
        db.execute("CREATE TABLE IF NOT EXISTS attempts (key TEXT NOT NULL, id TEXT UNIQUE NOT NULL)")
        attempts = {}
        if args.command != "pending":

            # Keep previous attempts for diagnosis. Expose only the latest unresolved ones.
            attempts = dict(db.execute("SELECT a.key, a.id FROM attempts a JOIN steps s ON a.key=s.key "
                                       "WHERE s.state IN ('pending', 'saved') ORDER BY a.rowid"))
        if args.command in ("init", "status"):
            require(not args.keys, "No step keys expected.")
        else:
            if args.command != "pending":
                receipts = [item.partition("=") for item in args.keys]
                require(all(value and attempts.get(key) == value for key, _, value in receipts),
                        "Supply key=UUID from the matching current attempt. Stop and reconcile.")
                args.keys = [key for key, _, _ in receipts]
            require(args.keys and len(set(args.keys)) == len(args.keys), "Supply distinct step keys.")
            if args.command == "pending":
                require(not {"pending", "saved"}.intersection(states.values()),
                        "Outstanding steps require reconciliation before dispatch.")
            allowed = {"pending": {"ready"}, "saved": {"pending"},
                       "verified": {"pending", "saved"}, "not-started": {"pending"}}
            require(all(states.get(key) in allowed[args.command] for key in args.keys),
                    "Unexpected step or state. Stop and reconcile.")
            if args.command == "pending":
                attempts = {key: str(uuid.uuid4()) for key in args.keys}
                db.executemany("INSERT INTO attempts VALUES (?, ?)", attempts.items())
            state = "ready" if args.command == "not-started" else args.command
            db.executemany("UPDATE steps SET state=? WHERE key=?", [(state, key) for key in args.keys])
            states.update(dict.fromkeys(args.keys, state))
    # Never signal permission to dispatch until the transaction has committed.
    if args.command == "status":
        output = {state: [key for key in keys if states[key] == state]
                  for state in ("pending", "saved", "ready", "verified")}
    else:
        output = {"recorded": args.command, "steps": len(args.keys) or len(keys)}
    if args.command in ("pending", "status"):
        output["attemptIds"] = attempts
    print(json.dumps(output))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("command", choices=["init", "status", "pending", "saved", "verified", "not-started"])
    parser.add_argument("keys", nargs="*")
    try:
        journal(parser.parse_args())
    except (OSError, sqlite3.Error, ValueError, RecursionError):
        sys.exit("Invalid plan or unavailable checkpoint. Stop and reconcile. Never overwrite or replay.")
