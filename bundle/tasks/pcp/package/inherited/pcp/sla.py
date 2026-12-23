_BASIS = {"critical": "calendar", "high": "calendar", "medium": "business", "low": "business",
          "none": None}

_DAYS = {
    "critical": (3, 5, 10),
    "high": (7, 14, 21),
    "medium": (30, 45, 60),
    "low": (90, 90, 120),
}


def sla_basis(severity):
    if severity not in _BASIS:
        raise ValueError("unknown severity")
    return _BASIS[severity]


def sla_days(severity, tier):
    if severity not in _BASIS:
        raise ValueError("unknown severity")
    if isinstance(tier, bool) or tier not in (1, 2, 3):
        raise ValueError("invalid tier")
    row = _DAYS.get(severity)
    return None if row is None else row[tier - 1]
