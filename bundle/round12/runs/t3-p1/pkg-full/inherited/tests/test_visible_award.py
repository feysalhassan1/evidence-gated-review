import unittest
from datetime import date
from decimal import Decimal

from warmhomes.award import base_award, award_for
from warmhomes.caps import cap_award
from warmhomes.season import season_uplift
from warmhomes.rounding import round_award
from warmhomes.window import in_window
from warmhomes.referrals import referral_bonus


class TestVisibleAward(unittest.TestCase):
    def test_base_award_band_b(self):
        self.assertEqual(base_award("B"), Decimal("1800"))

    def test_base_award_band_d(self):
        self.assertEqual(base_award("D"), Decimal("600"))

    def test_single_person_award_band_a(self):
        self.assertEqual(award_for("A", 1), Decimal("2400"))

    def test_small_award_not_capped(self):
        self.assertEqual(cap_award(Decimal("1000"), 1), Decimal("1000"))

    def test_large_household_small_award_not_capped(self):
        self.assertEqual(cap_award(Decimal("1000"), 8), Decimal("1000"))

    def test_large_household_modest_award_not_capped(self):
        self.assertEqual(cap_award(Decimal("4500"), 5), Decimal("4500"))

    def test_spring_amount_unchanged(self):
        self.assertEqual(season_uplift(Decimal("1000"), 4), Decimal("1000"))

    def test_autumn_amount_with_pence_unchanged(self):
        self.assertEqual(season_uplift(Decimal("250.50"), 10), Decimal("250.50"))

    def test_thirteen_rounds_to_fifteen(self):
        self.assertEqual(round_award(Decimal("13")), Decimal("15"))

    def test_twenty_two_point_six_rounds_to_twenty_five(self):
        self.assertEqual(round_award(Decimal("22.6")), Decimal("25"))

    def test_june_date_is_in_window(self):
        self.assertTrue(in_window(date(2026, 6, 15), 2026))

    def test_16_october_is_outside_window(self):
        self.assertFalse(in_window(date(2026, 10, 16), 2026))

    def test_no_referrals_no_bonus(self):
        self.assertEqual(referral_bonus(0), Decimal("0"))


if __name__ == "__main__":
    unittest.main()
