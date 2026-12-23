"""v1 host score, as shown on the old dashboard. Frozen."""

_W = {"critical": 10, "high": 5, "medium": 2, "low": 1, "none": 0}


def score(rows):
    passed = total = 0
    for row in rows:
        weight = _W[row["severity"]]
        status = row["status"]
        if status in ("pass", "waived"):
            passed += weight
            total += weight
        elif status == "fail":
            total += weight
    if total == 0:
        return 100.0
    return round(100.0 * passed / total, 1)
