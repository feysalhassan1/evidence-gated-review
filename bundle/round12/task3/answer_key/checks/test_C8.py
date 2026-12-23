import unittest
from decimal import Decimal

from warmhomes.season import season_uplift


class TestSeasonUplift(unittest.TestCase):
    # 8.2
    def test_november_adds_ten_percent(self):
        self.assertEqual(season_uplift(Decimal("1000"), 11), Decimal("1100"))

    # 8.2
    def test_december_adds_ten_percent(self):
        self.assertEqual(season_uplift(Decimal("2000"), 12), Decimal("2200"))

    # 8.2
    def test_january_adds_ten_percent(self):
        self.assertEqual(season_uplift(Decimal("500"), 1), Decimal("550"))

    # 8.2
    def test_february_adds_ten_percent_with_pence(self):
        self.assertEqual(season_uplift(Decimal("100.50"), 2), Decimal("110.55"))

    # 8.2
    def test_november_zero_stays_zero(self):
        self.assertEqual(season_uplift(Decimal("0"), 11), Decimal("0"))

    # 8.3
    def test_march_unchanged(self):
        self.assertEqual(season_uplift(Decimal("1000"), 3), Decimal("1000"))

    # 8.3
    def test_april_unchanged(self):
        self.assertEqual(season_uplift(Decimal("1000"), 4), Decimal("1000"))

    # 8.3
    def test_may_unchanged(self):
        self.assertEqual(season_uplift(Decimal("1000"), 5), Decimal("1000"))

    # 8.3
    def test_june_unchanged(self):
        self.assertEqual(season_uplift(Decimal("1000"), 6), Decimal("1000"))

    # 8.3
    def test_july_unchanged(self):
        self.assertEqual(season_uplift(Decimal("1000"), 7), Decimal("1000"))

    # 8.3
    def test_august_unchanged(self):
        self.assertEqual(season_uplift(Decimal("1000"), 8), Decimal("1000"))

    # 8.3
    def test_september_unchanged(self):
        self.assertEqual(season_uplift(Decimal("1000"), 9), Decimal("1000"))

    # 8.3
    def test_october_unchanged(self):
        self.assertEqual(season_uplift(Decimal("1000"), 10), Decimal("1000"))

    # 8.3
    def test_april_pence_unchanged(self):
        self.assertEqual(season_uplift(Decimal("250.75"), 4), Decimal("250.75"))

    # 8.1
    def test_month_zero_is_invalid(self):
        with self.assertRaises(ValueError):
            season_uplift(Decimal("1000"), 0)

    # 8.1
    def test_month_thirteen_is_invalid(self):
        with self.assertRaises(ValueError):
            season_uplift(Decimal("1000"), 13)

    # 8.1
    def test_negative_amount_is_invalid(self):
        with self.assertRaises(ValueError):
            season_uplift(Decimal("-1"), 11)

    # 8.1
    def test_string_month_is_invalid(self):
        with self.assertRaises(ValueError):
            season_uplift(Decimal("1000"), "11")

    # 8.1
    def test_non_decimal_amount_is_invalid(self):
        with self.assertRaises(ValueError):
            season_uplift(1000, 11)


if __name__ == "__main__":
    unittest.main()
