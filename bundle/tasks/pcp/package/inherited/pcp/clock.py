import json
from datetime import date, timedelta


def load_holidays(path):
    with open(path, encoding="utf-8") as handle:
        return {date.fromisoformat(text) for text in json.load(handle)["holidays"]}


def add_sla(published, days, basis, holidays):
    if basis not in ("calendar", "business"):
        raise ValueError("unknown basis")
    if isinstance(days, bool) or not isinstance(days, int) or days < 0:
        raise ValueError("invalid N")
    closed = set(holidays)

    def business(day):
        return day.weekday() < 5 and day not in closed

    if days == 0:
        return published
    if basis == "calendar":
        due = published + timedelta(days=days - 1)
        while due > published and not business(due):
            due -= timedelta(days=1)
        return due
    due, counted = published, 0
    while counted < days:
        due += timedelta(days=1)
        if business(due):
            counted += 1
    return due
