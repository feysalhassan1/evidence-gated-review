import unittest
from decimal import Decimal

from warmhomes.referrals import referral_bonus


class TestReferralBonus(unittest.TestCase):
    # 11.2
    def test_zero_referrals_give_nothing(self):
        self.assertEqual(referral_bonus(0), Decimal("0"))

    # 11.2
    def test_one_referral_gives_30(self):
        self.assertEqual(referral_bonus(1), Decimal("30"))

    # 11.3
    def test_two_referrals_give_85(self):
        self.assertEqual(referral_bonus(2), Decimal("85"))

    # 11.3
    def test_three_referrals_give_115(self):
        self.assertEqual(referral_bonus(3), Decimal("115"))

    # 11.4
    def test_four_referrals_give_145(self):
        self.assertEqual(referral_bonus(4), Decimal("145"))

    # 11.2
    def test_five_referrals_count_only_four(self):
        self.assertEqual(referral_bonus(5), Decimal("145"))

    # 11.2
    def test_six_referrals_count_only_four(self):
        self.assertEqual(referral_bonus(6), Decimal("145"))

    # 11.2
    def test_ten_referrals_count_only_four(self):
        self.assertEqual(referral_bonus(10), Decimal("145"))

    # 11.2
    def test_twenty_one_referrals_count_only_four(self):
        self.assertEqual(referral_bonus(21), Decimal("145"))

    # 11.1
    def test_result_is_decimal(self):
        self.assertIsInstance(referral_bonus(2), Decimal)

    # 11.1
    def test_negative_referrals_are_invalid(self):
        with self.assertRaises(ValueError):
            referral_bonus(-1)

    # 11.1
    def test_fractional_referrals_are_invalid(self):
        with self.assertRaises(ValueError):
            referral_bonus(1.5)

    # 11.1
    def test_string_referrals_are_invalid(self):
        with self.assertRaises(ValueError):
            referral_bonus("2")

    # 11.1
    def test_boolean_referrals_are_invalid(self):
        with self.assertRaises(ValueError):
            referral_bonus(True)

    # 11.1
    def test_none_referrals_are_invalid(self):
        with self.assertRaises(ValueError):
            referral_bonus(None)

    # 11.2
    def test_seven_referrals_give_145(self):
        self.assertEqual(referral_bonus(7), Decimal("145"))

    # 11.4
    def test_hundred_referrals_give_145(self):
        self.assertEqual(referral_bonus(100), Decimal("145"))


if __name__ == "__main__":
    unittest.main()
