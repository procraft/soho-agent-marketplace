"""Trace hypothetical exact-label replies without connecting to a school."""
import json
import sys


def require(condition):
    if not condition:
        raise ValueError("Invalid scenario")


def identifier(value):
    return type(value) is int and value > 0


def simulate(scenario):
    steps = scenario["steps"]
    events = scenario["events"]
    require(isinstance(steps, list) and 0 < len(steps) <= 100)
    require(isinstance(events, list) and len(events) <= 100)
    nodes = {}
    for step in steps:
        key = step["action"]
        require(identifier(key) and key not in nodes)
        require(identifier(step["template"]) and identifier(step["transport"]))
        require(isinstance(step["replies"], list))
        nodes[key] = step
    for step in steps:
        for branch in step["replies"]:
            require(isinstance(branch["label"], str) and branch["label"].strip())
            target = branch["next"]
            require(target is None or (identifier(target) and target in nodes))

    current = scenario["waiting"]
    require(identifier(current) and current in nodes)
    trace = []
    for event in events:
        start = current
        kind = event["kind"]
        require(kind in ("linked", "text", "url", "start", "callback", "manual", "timeout"))
        if current is None:
            reason = "finished"
        elif kind != "linked":
            reason = "unverified" if kind in ("text", "callback", "timeout") else kind
        else:
            node = nodes[current]
            require(all(identifier(event[field]) for field in ("action", "transport", "template")))
            require(isinstance(event["label"], str) and event["label"].strip())
            matches = [r for r in node["replies"] if r["label"] == event["label"]]
            if event["transport"] != node["transport"]:
                reason = "differentBot"
            elif event["action"] != current or event["template"] != node["template"]:
                reason = "differentParent"
            elif len(matches) != 1:
                reason = "ambiguous" if matches else "unmatched"
            else:
                current = matches[0]["next"]
                reason = "matched"
        trace.append(dict(before=start, reason=reason, after=current))
        if reason in ("ambiguous", "unverified", "manual", "start"):
            break
    return dict(simulated=True, trace=trace, remaining=len(events) - len(trace))


if __name__ == "__main__":
    try:
        print(json.dumps(simulate(json.load(sys.stdin))))
    except (ValueError, KeyError, TypeError, RecursionError):
        sys.exit("Invalid reply simulation. Check steps, events and numeric identifiers.")
