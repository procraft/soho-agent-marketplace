"""Offline placement preview. No network, file operations or mutation payload."""
import json
import sys
from copy import deepcopy


def require(condition):
    if not condition:
        raise ValueError("Incomplete or conflicting placement")


def positive(value):
    return type(value) is int and value > 0


def unique_ids(values):
    require(isinstance(values, list) and all(isinstance(v, str) and v.strip() for v in values))
    require(len(set(values)) == len(values))
    return values


def preview(content, quiz):
    items = content["items"]
    order = unique_ids([item["uid"] for item in items])
    require(quiz in order)
    item = items[order.index(quiz)]
    require(item["kind"] == "HomeworkQuiz")
    homework = item["homework"]["academicHomeworkId"]
    require(positive(homework))
    require(sum((i.get("homework") or {}).get("academicHomeworkId") == homework for i in items) == 1)
    for block in items:
        require(isinstance(block["kind"], str) and block["kind"])
        if block["kind"] == "Scorm":
            package = block["scorm"]["scorm"]
            require(positive(package["uid"]) and package["status"] == "Ready")

    layout = deepcopy(content["interactiveLessonLayout"])
    require(type(layout["version"]) is int and layout["version"] == 1)
    zones = layout["zones"]
    unique_ids([z["uid"] for z in zones])
    targets = []
    for zone in zones:
        require(type(zone["isVisible"]) is bool and positive(zone["lessonZoneId"]))
        unique_ids(zone["contentItemIds"])
        role = zone["lessonZone"]["systemRole"]
        if role == "HomeAssignment":
            targets.append(zone)
    require(len(targets) == 1)
    target = targets[0]
    require(sum(z["lessonZoneId"] == target["lessonZoneId"] for z in zones) == 1)

    def flatten():
        return [uid for z in zones for uid in z["contentItemIds"]]

    require(flatten() == order)
    hidden = unique_ids(layout["hiddenContentItemIds"])
    require(set(hidden).issubset(order))
    source = next(z for z in zones if quiz in z["contentItemIds"])
    changed = source is not target
    if changed:
        source["contentItemIds"].remove(quiz)
        target["contentItemIds"].append(quiz)
    return {
        "action": "move" if changed else "unchanged",
        "quiz": quiz, "academicHomeworkId": homework,
        "from": source["uid"], "to": target["uid"],
        "visibilityChanged": quiz not in hidden and source["isVisible"] != target["isVisible"],
        "order": flatten(),
        "zones": [{"uid": z["uid"], "contentItemIds": z["contentItemIds"]} for z in zones],
        "hiddenContentItemIds": hidden,
    }


if __name__ == "__main__":
    try:
        request = json.load(sys.stdin)
        print(json.dumps(preview(request["content"], request["quiz"])))
    except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
        sys.exit("Cannot establish a safe placement. Inspect the complete lesson and zone data.")
