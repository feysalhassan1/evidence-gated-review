"""v1 minimum-version gate. Frozen."""
from itertools import zip_longest


def _ints(text, what):
    if text == "":
        raise ValueError(f"empty {what}")
    out = []
    for piece in text.split("."):
        if not piece.isdigit():
            raise ValueError(f"bad {what} segment {piece!r}")
        out.append(int(piece))
    return out


def _split(value):
    if not isinstance(value, str) or not value:
        raise ValueError("empty version")
    if value.count(":") > 1 or value.count("-") > 1:
        raise ValueError(f"malformed version {value!r}")
    epoch, rest = 0, value
    if ":" in rest:
        e, rest = rest.split(":", 1)
        if not e.isdigit():
            raise ValueError(f"bad epoch {e!r}")
        epoch = int(e)
    release = None
    if "-" in rest:
        rest, r = rest.split("-", 1)
        release = _ints(r, "release")
    return epoch, _ints(rest, "version"), release


def _cmp(a, b):
    for x, y in zip_longest(a, b, fillvalue=0):
        if x != y:
            return (x > y) - (x < y)
    return 0


def meets_minimum(installed, minimum):
    ei, vi, ri = _split(installed)
    em, vm, rm = _split(minimum)
    if ei != em:
        return ei > em
    c = _cmp(vi, vm)
    if c:
        return c > 0
    if ri is None or rm is None:
        return True
    return _cmp(ri, rm) >= 0
