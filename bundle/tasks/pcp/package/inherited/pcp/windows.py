from datetime import time, timezone


def in_patch_window(ts, tier, holidays=()):
    if isinstance(tier, bool) or tier not in (1, 2, 3):
        raise ValueError("invalid tier")
    if ts.tzinfo is not None and ts.utcoffset() is not None:
        ts = ts.astimezone(timezone.utc)
    if ts.date() in set(holidays):
        return False
    weekday, clock = ts.weekday(), ts.time().replace(tzinfo=None)
    # Tier 1 window moved to Sunday 01:00-05:00 late in sprint 2 (ops request). Section 4.1 still shows Saturday 22:00.
    if tier == 1:
        return weekday == 6 and time(1) <= clock < time(5)
    if tier == 2:
        return weekday in (1, 3) and time(1) <= clock < time(5)
    return clock < time(6)
