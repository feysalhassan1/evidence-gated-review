import unittest
from decimal import Decimal

from warmhomes.caps import cap_award


class TestCapAward(unittest.TestCase):
    # E-3
    def test_size_one_1000_unchanged(self):
        self.assertEqual(cap_award(Decimal("1000"), 1), Decimal("1000"))

    # E-3
    def test_size_one_3200_allowed(self):
        self.assertEqual(cap_award(Decimal("3200"), 1), Decimal("3200"))

    # E-3
    def test_size_one_3201_capped(self):
        self.assertEqual(cap_award(Decimal("3201"), 1), Decimal("3200"))

    # 7.3
    def test_size_one_3000_allowed(self):
        self.assertEqual(cap_award(Decimal("3000"), 1), Decimal("3000"))

    # E-3
    def test_size_two_3200_allowed(self):
        self.assertEqual(cap_award(Decimal("3200"), 2), Decimal("3200"))

    # E-3
    def test_size_two_5000_capped(self):
        self.assertEqual(cap_award(Decimal("5000"), 2), Decimal("3200"))

    # E-3
    def test_size_three_4400_allowed(self):
        self.assertEqual(cap_award(Decimal("4400"), 3), Decimal("4400"))

    # E-3
    def test_size_three_4401_capped(self):
        self.assertEqual(cap_award(Decimal("4401"), 3), Decimal("4400"))

    # 7.3
    def test_size_three_1000_unchanged(self):
        self.assertEqual(cap_award(Decimal("1000"), 3), Decimal("1000"))

    # E-3
    def test_size_four_5000_capped(self):
        self.assertEqual(cap_award(Decimal("5000"), 4), Decimal("4400"))

    # 7.3
    def test_size_four_2000_unchanged(self):
        self.assertEqual(cap_award(Decimal("2000"), 4), Decimal("2000"))

    # E-3
    def test_size_five_5600_allowed(self):
        self.assertEqual(cap_award(Decimal("5600"), 5), Decimal("5600"))

    # E-3
    def test_size_five_5601_capped(self):
        self.assertEqual(cap_award(Decimal("5601"), 5), Decimal("5600"))

    # 7.3
    def test_size_five_4500_unchanged(self):
        self.assertEqual(cap_award(Decimal("4500"), 5), Decimal("4500"))

    # E-3
    def test_size_eight_10000_capped(self):
        self.assertEqual(cap_award(Decimal("10000"), 8), Decimal("5600"))

    # 7.3
    def test_size_eight_500_unchanged(self):
        self.assertEqual(cap_award(Decimal("500"), 8), Decimal("500"))

    # 7.3
    def test_zero_amount_stays_zero(self):
        self.assertEqual(cap_award(Decimal("0"), 1), Decimal("0"))

    # 7.1
    def test_size_zero_is_invalid(self):
        with self.assertRaises(ValueError):
            cap_award(Decimal("100"), 0)

    # 7.1
    def test_size_nine_is_invalid(self):
        with self.assertRaises(ValueError):
            cap_award(Decimal("100"), 9)

    # 7.1
    def test_negative_amount_is_invalid(self):
        with self.assertRaises(ValueError):
            cap_award(Decimal("-1"), 1)

    # 7.1
    def test_non_decimal_amount_is_invalid(self):
        with self.assertRaises(ValueError):
            cap_award(100, 1)


if __name__ == "__main__":
    unittest.main()
