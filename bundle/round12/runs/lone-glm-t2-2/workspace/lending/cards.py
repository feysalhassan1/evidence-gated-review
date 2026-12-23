"""LNR section 14: library card numbers."""
import re

_BASE = re.compile(r"[0-9]{12}")
_WEIGHTS = (2, 3, 4, 5, 6, 7)


def _check(base):
    total = sum(int(digit) * _WEIGHTS[i % 6] for i, digit in enumerate(reversed(base)))
    value = (11 - total % 11) % 11  # 14.2: a sum divisible by 11 gives check value 0
    return "X" if value == 10 else str(value)


def card_number(base):
    if not isinstance(base, str) or not _BASE.fullmatch(base):
        raise ValueError("a base is text of exactly 12 digits")
    return base + _check(base)


def is_valid_card(number):
    if not isinstance(number, str) or len(number) != 13 or not _BASE.fullmatch(number[:12]):
        return False
    return number[12] == _check(number[:12])