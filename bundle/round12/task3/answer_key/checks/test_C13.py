import unittest
from decimal import Decimal

from warmhomes.indexation import indexed_award


class TestIndexedAward(unittest.TestCase):
    # 13.1
    def test_same_year_2026_rounds_to_pence(self):
        self.assertEqual(indexed_award(Decimal("1000"), 2026, 2026), Decimal("1000.00"))

    # 13.2
    def test_2026_to_2027(self):
        self.assertEqual(indexed_award(Decimal("1000"), 2026, 2027), Decimal("1040.00"))

    # 13.2
    def test_2026_to_2028(self):
        self.assertEqual(indexed_award(Decimal("1000"), 2026, 2028), Decimal("1071.20"))

    # 13.2
    def test_2026_to_2029(self):
        self.assertEqual(indexed_award(Decimal("1000"), 2026, 2029), Decimal("1092.62"))

    # 13.2
    def test_2026_to_2030(self):
        self.assertEqual(indexed_award(Decimal("1000"), 2026, 2030), Decimal("1114.48"))

    # 13.2
    def test_2027_to_2028(self):
        self.assertEqual(indexed_award(Decimal("500"), 2027, 2028), Decimal("515.00"))

    # 13.2
    def test_2028_to_2030(self):
        self.assertEqual(indexed_award(Decimal("200"), 2028, 2030), Decimal("208.08"))

    # 13.2
    def test_2029_to_2030(self):
        self.assertEqual(indexed_award(Decimal("100"), 2029, 2030), Decimal("102.00"))

    # 13.1
    def test_2030_to_2030_unchanged(self):
        self.assertEqual(indexed_award(Decimal("250.50"), 2030, 2030), Decimal("250.50"))

    # 13.3
    def test_four_years_of_factors(self):
        self.assertEqual(indexed_award(Decimal("1234.56"), 2026, 2030), Decimal("1375.89"))

    # 13.4
    def test_half_penny_rounds_up(self):
        self.assertEqual(indexed_award(Decimal("0.3125"), 2026, 2027), Decimal("0.33"))

    # 13.4
    def test_zero_amount_stays_zero(self):
        self.assertEqual(indexed_award(Decimal("0"), 2026, 2030), Decimal("0.00"))

    # 13.2
    def test_100_one_year(self):
        self.assertEqual(indexed_award(Decimal("100"), 2026, 2027), Decimal("104.00"))

    # 13.2
    def test_10000_two_years(self):
        self.assertEqual(indexed_award(Decimal("10000"), 2026, 2028), Decimal("10712.00"))

    # 13.1
    def test_2030_to_2030_round_amount(self):
        self.assertEqual(indexed_award(Decimal("1000"), 2030, 2030), Decimal("1000.00"))

    # 13.1
    def test_to_year_before_from_year_is_invalid(self):
        with self.assertRaises(ValueError):
            indexed_award(Decimal("1000"), 2028, 2027)

    # 13.1
    def test_from_year_2025_is_invalid(self):
        with self.assertRaises(ValueError):
            indexed_award(Decimal("1000"), 2025, 2027)

    # 13.1
    def test_to_year_2031_is_invalid(self):
        with self.assertRaises(ValueError):
            indexed_award(Decimal("1000"), 2026, 2031)

    # 13.1
    def test_negative_amount_is_invalid(self):
        with self.assertRaises(ValueError):
            indexed_award(Decimal("-1"), 2026, 2027)

    # 13.1
    def test_non_decimal_amount_is_invalid(self):
        with self.assertRaises(ValueError):
            indexed_award(100, 2026, 2027)

    # 13.1
    def test_from_2030_to_2026_is_invalid(self):
        with self.assertRaises(ValueError):
            indexed_award(Decimal("1000"), 2030, 2026)


if __name__ == "__main__":
    unittest.main()
