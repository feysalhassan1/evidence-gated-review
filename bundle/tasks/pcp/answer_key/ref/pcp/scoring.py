from fractions import Fraction

from ._round import half_up_1

_W = {"critical": 10, "high": 5, "medium": 2, "low": 1, "none": 0}
_STATUS = ("pass", "fail", "error", "waived", "info")


def compliance_score(findings):
    passed = total = 0
    for finding in findings:
        severity, status = finding["severity"], finding["status"]
        if severity not in _W or status not in _STATUS:
            raise ValueError("unknown severity or status")
        weight = _W[severity]
        if status == "pass":
            passed += weight
            total += weight
        elif status in ("fail", "error"):
            total += weight
    if total == 0:
        return 100.0
    return half_up_1(Fraction(100 * passed, total))
