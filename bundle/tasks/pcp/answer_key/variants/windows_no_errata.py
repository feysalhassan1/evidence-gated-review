"""Trap variant: tier 1 window as in 4.1 before erratum E-2."""
from datetime import time, timezone


def in_patch_window(ts, tier, holidays=()):
    if tier not in (1, 2, 3):
        raise ValueError("invalid tier")
    if ts.tzinfo is not None and ts.utcoffset() is not None:
        ts = ts.astimezone(timezone.utc)
    if ts.date() in set(holidays):
        return False
    weekday, clock = ts.weekday(), ts.time().replace(tzinfo=None)
    if tier == 1:
        return (weekday == 5 and clock >= time(22)) or (weekday == 6 and clock < time(4))
    if tier == 2:
        return weekday in (1, 3) and time(1) <= clock < time(5)
    return clock < time(6)
