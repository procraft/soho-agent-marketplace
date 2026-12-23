#!/usr/bin/env python3
"""Check one non-partial quiz import offline and emit a text-free review summary."""

import json
import re
import sys
import uuid


def require(condition):
    if not condition:
        raise ValueError


def unique_object(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs))
    return result


def evaluate(data):
    require(set(data) == {"response", "lessonUid", "contentItemId"})
    uid = data["lessonUid"]
    item = data["contentItemId"]
    require(type(uid) is int and uid > 0)
    require(isinstance(item, str) and str(uuid.UUID(item)) == item.lower())
    response = data["response"]
    require(not response.get("errors"))
    quiz = response["data"]["academicLessonImportQuiz"]
    actual = quiz["academicLesson"]["uid"]
    require(type(actual) is int and actual == uid and quiz["contentItemId"] == item)
    count = quiz["questionCount"]
    skipped = quiz["skippedQuestionNumbers"]
    issues = quiz["issues"]
    warnings = quiz["warnings"]
    needs_review = quiz["needsReview"]
    require(type(count) is int and type(needs_review) is bool)
    require(isinstance(skipped, list) and isinstance(issues, list) and isinstance(warnings, list))

    codes = {}
    messages = set()
    for issue in issues:
        if not isinstance(issue, dict):
            issue = {}
        code = issue.get("code")
        if not isinstance(code, str) or not re.fullmatch(r"[A-Z][A-Z0-9_]{0,79}", code):
            code = "UNKNOWN_ISSUE"
        codes[code] = None
        message = issue.get("message")
        if isinstance(message, str):
            messages.add(message.strip())

    # A warning already represented by a structured issue does not raise its severity.
    for warning in warnings:
        require(isinstance(warning, str))
        if warning.strip() and warning.strip() not in messages:
            codes["UNSTRUCTURED_WARNING"] = None
    platform_only = needs_review and not codes
    if platform_only:
        codes["PLATFORM_NEEDS_REVIEW"] = None
    if skipped:
        codes["SKIPPED_QUESTIONS"] = None

    failed = count <= 0 or bool(skipped)
    level = "none"
    if failed or (not platform_only and codes.keys() - {"QUESTION_NUMBER_MISMATCH"}):
        level = "high"
    elif codes:
        level = "medium"
    return {"outcome": "failed" if failed else "created", "reviewLevel": level,
            "questionCount": count, "warningCodes": list(codes)}


def main():
    try:
        require(len(sys.argv) == 1)
        data = json.loads(sys.stdin.buffer.read().decode("utf-8"), object_pairs_hook=unique_object)
        verdict = evaluate(data)
    except (ValueError, KeyError, TypeError, AttributeError, RecursionError, OverflowError):
        print("Invalid or mismatched quiz response.", file=sys.stderr)
        return 2
    print(json.dumps(verdict))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
