"""Referral bonus rules, section 11."""

from __future__ import annotations
from decimal import Decimal

def referral_bonus(referrals: int) -> Decimal:
    """Return the referral bonus in pounds.
    
    Implements 11-referrals.md.
    """
    # Reject boolean values; they are subclasses of int but the spec requires a
    # genuine integer.
    if type(referrals) is not int or referrals < 0:
        raise ValueError('referrals must be a non-negative integer')
    counted = min(referrals, 4)
    bonus = Decimal(30 * counted)
    if counted >= 2:
        bonus += Decimal('25')
    return bonus
