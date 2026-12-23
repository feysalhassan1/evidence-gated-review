# 11 Referral bonus

11.1 `referral_bonus(referrals)` returns a bonus as a `Decimal` in pounds. `referrals` is an integer of 0 or more; any other value raises `ValueError`.

11.2 Each qualifying referral gives £20, and at most 3 referrals are counted. Referrals above 3 add nothing.

11.3 A community bonus of £15 is added once where the number of counted referrals is 2 or more.

11.4 The bonus is £20 for each counted referral, plus the community bonus of 11.3 where it applies.
