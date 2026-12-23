"""Application ranking rules, section 5."""

from datetime import date


def rank_applications(applications):
    """Return application ids in assessment order."""
    if not isinstance(applications, list):
        raise ValueError("applications must be a list")
    seen = set()
    items = []
    for item in applications:
        if not isinstance(item, dict):
            raise ValueError("each application must be a dict")
        for key in ("id", "points", "date", "reference"):
            if key not in item:
                raise ValueError("application is missing a key")
        ident = item["id"]
        points = item["points"]
        when = item["date"]
        reference = item["reference"]
        if not isinstance(ident, str) or not ident:
            raise ValueError("id must be a non-empty string")
        if isinstance(points, bool) or not isinstance(points, int):
            raise ValueError("points must be an integer")
        if not isinstance(when, date):
            raise ValueError("date must be a datetime.date")
        if not isinstance(reference, str):
            raise ValueError("reference must be a string")
        if ident in seen:
            raise ValueError("duplicate id")
        seen.add(ident)
        items.append((ident, points, when, reference))
    # Sort by points descending, then date ascending (earlier first), then reference
    # string order, then id string order.
    items.sort(key=lambda row: (-row[1], row[2].toordinal(), row[3], row[0]))
    return [row[0] for row in items]
