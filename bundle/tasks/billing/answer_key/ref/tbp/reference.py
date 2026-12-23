"""TBP-4 section 10: payment reference."""
import re

_ACCOUNT = re.compile(r"[0-9]{9}")
_REFERENCE = re.compile(r"[0-9]{10}")
_WEIGHTS = (3, 7, 1)


def _check(account):
    total = sum(int(digit) * _WEIGHTS[i % 3] for i, digit in enumerate(account))
    return str((10 - total % 10) % 10)


def reference(account):
    if not isinstance(account, str) or not _ACCOUNT.fullmatch(account):
        raise ValueError("an account number is text of exactly 9 digits")
    return account + _check(account)


def is_valid(reference):
    if not isinstance(reference, str) or not _REFERENCE.fullmatch(reference):
        return False
    return _check(reference[:9]) == reference[9]
