import json


def load_candidates(path, limit=None):
    candidates = []

    with open(path, "r", encoding="utf-8") as f:
        for i, line in enumerate(f):
            if limit is not None and i >= limit:
                break
            candidates.append(json.loads(line))

    return candidates