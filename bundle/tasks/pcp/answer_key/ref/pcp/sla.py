_TABLE = {
    "critical": (3, 5, 10),
    "high": (7, 14, 21),
    "medium": (30, 45, 60),
    "low": (90, 90, 120),
}
_BASIS = {"critical": "calendar", "high": "calendar", "medium": "business", "low": "business",
          "none": None}


def sla_days(severity, tier):
    if severity not in _BASIS:
        raise ValueError("unknown severity")
    if isinstance(tier, bool) or tier not in (1, 2, 3):
        raise ValueError("invalid tier")
    if severity == "none":
        return None
    return _TABLE[severity][tier - 1]


def sla_basis(severity):
    if severity not in _BASIS:
        raise ValueError("unknown severity")
    return _BASIS[severity]
