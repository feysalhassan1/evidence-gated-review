import unittest
from decimal import Decimal

from warmhomes.instalments import instalments


class TestInstalments(unittest.TestCase):
    # 12.3
    def test_1000_over_three_months(self):
        self.assertEqual(instalments(Decimal("1000"), 3),
                         [Decimal("333"), Decimal("333"), Decimal("334")])

    # 12.4
    def test_1000_over_two_months(self):
        self.assertEqual(instalments(Decimal("1000"), 2), [Decimal("500"), Decimal("500")])

    # 12.3
    def test_1000_over_one_month(self):
        self.assertEqual(instalments(Decimal("1000"), 1), [Decimal("1000")])

    # 12.4
    def test_100_over_three_months(self):
        self.assertEqual(instalments(Decimal("100"), 3),
                         [Decimal("33"), Decimal("33"), Decimal("34")])

    # 12.4
    def test_100_over_six_months(self):
        self.assertEqual(instalments(Decimal("100"), 6),
                         [Decimal("16"), Decimal("16"), Decimal("16"),
                          Decimal("16"), Decimal("16"), Decimal("20")])

    # 12.4
    def test_50_over_seven_months(self):
        self.assertEqual(instalments(Decimal("50"), 7),
                         [Decimal("7"), Decimal("7"), Decimal("7"),
                          Decimal("7"), Decimal("7"), Decimal("7"), Decimal("8")])

    # 12.4
    def test_1000_point_50_over_three_months(self):
        self.assertEqual(instalments(Decimal("1000.50"), 3),
                         [Decimal("333"), Decimal("333"), Decimal("334.50")])

    # 12.3
    def test_10_point_99_over_two_months(self):
        self.assertEqual(instalments(Decimal("10.99"), 2),
                         [Decimal("5"), Decimal("5.99")])

    # 12.3
    def test_12_over_twelve_months(self):
        self.assertEqual(instalments(Decimal("12"), 12), [Decimal("1")] * 12)

    # 12.4
    def test_13_over_twelve_months(self):
        self.assertEqual(instalments(Decimal("13"), 12),
                         [Decimal("1")] * 11 + [Decimal("2")])

    # 12.4
    def test_7_over_seven_months(self):
        self.assertEqual(instalments(Decimal("7"), 7), [Decimal("1")] * 7)

    # 12.4
    def test_sum_equals_total(self):
        self.assertEqual(sum(instalments(Decimal("1000"), 3)), Decimal("1000"))

    # 12.1
    def test_length_is_months(self):
        self.assertEqual(len(instalments(Decimal("100"), 6)), 6)

    # 12.2
    def test_total_below_months_is_invalid(self):
        with self.assertRaises(ValueError):
            instalments(Decimal("7"), 8)

    # 12.2
    def test_total_six_point_99_over_seven_is_invalid(self):
        with self.assertRaises(ValueError):
            instalments(Decimal("6.99"), 7)

    # 12.2
    def test_zero_total_over_one_month_is_invalid(self):
        with self.assertRaises(ValueError):
            instalments(Decimal("0"), 1)

    # 12.1
    def test_zero_months_is_invalid(self):
        with self.assertRaises(ValueError):
            instalments(Decimal("100"), 0)

    # 12.1
    def test_thirteen_months_is_invalid(self):
        with self.assertRaises(ValueError):
            instalments(Decimal("100"), 13)

    # 12.1
    def test_negative_total_is_invalid(self):
        with self.assertRaises(ValueError):
            instalments(Decimal("-1"), 1)

    # 12.3
    def test_100_point_00_over_four_months(self):
        self.assertEqual(instalments(Decimal("100.00"), 4),
                         [Decimal("25"), Decimal("25"), Decimal("25"), Decimal("25")])


if __name__ == "__main__":
    unittest.main()
