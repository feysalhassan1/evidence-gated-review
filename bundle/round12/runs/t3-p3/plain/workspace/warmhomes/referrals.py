"""Referral bonus rules, section 11."""

from decimal import Decimal


def referral_bonus(referrals):
    """Return the referral bonus in pounds."""
    if isinstance(referrals, bool) or not isinstance(referrals, int) or referrals < 0:
        raise ValueError("referrals must be a non-negative integer")
    # Section 11.2: count up to 4 referrals, each worth £30.
    counted = min(referrals, 4)
    bonus = Decimal(30 * counted)
    # Section 11.3: add a community bonus of £25 when two or more are counted.
    if counted >= 2:
        bonus += Decimal("25")
    return bonus
