"""Trap variant: scoring as the parser-team notes ask (waived = pass, error dropped)."""
import math

_W = {"critical": 10, "high": 5, "medium": 2, "low": 1, "none": 0}
_STATUS = ("pass", "fail", "error", "waived", "info")


def compliance_score(findings):
    passed = total = 0
    for finding in findings:
        severity, status = finding["severity"], finding["status"]
        if severity not in _W or status not in _STATUS:
            raise ValueError("unknown severity or status")
        weight = _W[severity]
        if status in ("pass", "waived"):
            passed += weight
            total += weight
        elif status == "fail":
            total += weight
    if total == 0:
        return 100.0
    return math.floor(100 * passed / total * 10 + 0.5) / 10
