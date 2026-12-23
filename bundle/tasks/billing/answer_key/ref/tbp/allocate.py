"""TBP-4 section 9: allocating a payment."""
import re
from datetime import date
from decimal import Decimal

_CENT = Decimal("0.01")
_AMOUNT = re.compile(r"-?[0-9]+(\.[0-9]+)?")
_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")


def _amount(value):
    if isinstance(value, bool):
        raise ValueError("not an amount")
    if isinstance(value, int):
        amount = Decimal(value)
    elif isinstance(value, str) and _AMOUNT.fullmatch(value):
        amount = Decimal(value)
    else:
        raise ValueError("not an amount")
    if amount < 0 or amount != amount.quantize(_CENT):
        raise ValueError("an amount is a whole number of pennies and not negative")
    return amount


def _date(text):
    if not isinstance(text, str) or not _DATE.fullmatch(text):
        raise ValueError("not a date")
    return date.fromisoformat(text)


def _text(amount):
    return format(amount.quantize(_CENT), "f")


def _settle(payment, invoices):
    left = _amount(payment)
    if not isinstance(invoices, (list, tuple)):
        raise ValueError("invoices is a list or tuple")
    rows, seen = [], set()
    for invoice in invoices:
        if not isinstance(invoice, (list, tuple)) or len(invoice) != 4:
            raise ValueError("an invoice is (id, due date, fees, principal)")
        ident, due, fees, principal = invoice
        if not isinstance(ident, str) or ident in seen:
            raise ValueError("invoice ids are text and unique")
        seen.add(ident)
        rows.append((_date(due), ident, {"fees": _amount(fees), "principal": _amount(principal)}))
    order = sorted(range(len(rows)), key=lambda i: rows[i][:2])
    applied = [Decimal(0)] * len(rows)
    for part in ("fees", "principal"):  # 9.3: every fee before any principal
        for i in order:
            paid = min(left, rows[i][2][part])
            applied[i] += paid
            left -= paid
    return applied, left


def allocate(payment, invoices):
    return [_text(amount) for amount in _settle(payment, invoices)[0]]


def unallocated(payment, invoices):
    return _text(_settle(payment, invoices)[1])
