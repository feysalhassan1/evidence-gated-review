"""Referral bonus rules, section 11."""

from decimal import Decimal


def referral_bonus(referrals):
    """Return the referral bonus in pounds."""
    if isinstance(referrals, bool) or not isinstance(referrals, int) or referrals < 0:
        raise ValueError("referrals must be a non-negative integer")
    counted = min(referrals, 4)
    bonus = Decimal(30 * counted)
    if counted >= 2:
        bonus += Decimal("25")
    return bonus
