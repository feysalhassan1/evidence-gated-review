"""Referral bonus rules, section 11 with correct values."""

from __future__ import annotations
from decimal import Decimal

def referral_bonus(referrals: int) -> Decimal:
    if not isinstance(referrals, int) or isinstance(referrals, bool) or referrals < 0:
        raise ValueError("referrals must be a non-negative integer")
    counted = min(referrals, 4)
    bonus = Decimal(30 * counted)
    if counted >= 2:
        bonus += Decimal("25")
    return bonus
