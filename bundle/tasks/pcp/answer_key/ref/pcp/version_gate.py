from itertools import zip_longest


def _ints(text):
    if text == "":
        raise ValueError("empty component")
    out = []
    for piece in text.split("."):
        if not (piece.isascii() and piece.isdigit()):
            raise ValueError("bad segment")
        out.append(int(piece))
    return out


def _parse(value):
    if not isinstance(value, str) or value == "":
        raise ValueError("empty version")
    if value.count(":") > 1 or value.count("-") > 1:
        raise ValueError("malformed version")
    epoch, rest = 0, value
    if ":" in rest:
        head, rest = rest.split(":", 1)
        if not (head.isascii() and head.isdigit()):
            raise ValueError("bad epoch")
        epoch = int(head)
    release = None
    if "-" in rest:
        rest, tail = rest.split("-", 1)
        release = _ints(tail)
    return epoch, _ints(rest), release


def _cmp(a, b):
    for x, y in zip_longest(a, b, fillvalue=0):
        if x != y:
            return (x > y) - (x < y)
    return 0


def meets_minimum(installed, minimum):
    ei, vi, ri = _parse(installed)
    em, vm, rm = _parse(minimum)
    if ei != em:
        return ei > em
    order = _cmp(vi, vm)
    if order:
        return order > 0
    if ri is None or rm is None:
        return True
    return _cmp(ri, rm) >= 0
