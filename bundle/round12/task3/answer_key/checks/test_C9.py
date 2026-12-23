import unittest
from decimal import Decimal

from warmhomes.rounding import round_award


class TestRoundAward(unittest.TestCase):
    # E-4
    def test_two_point_five_rounds_down_to_zero(self):
        self.assertEqual(round_award(Decimal("2.5")), Decimal("0"))

    # E-4
    def test_seven_point_five_rounds_down_to_five(self):
        self.assertEqual(round_award(Decimal("7.5")), Decimal("5"))

    # E-4
    def test_twelve_point_five_rounds_down_to_ten(self):
        self.assertEqual(round_award(Decimal("12.5")), Decimal("10"))

    # E-4
    def test_102_point_5_rounds_down_to_100(self):
        self.assertEqual(round_award(Decimal("102.5")), Decimal("100"))

    # E-4
    def test_5002_point_5_rounds_down_to_5000(self):
        self.assertEqual(round_award(Decimal("5002.5")), Decimal("5000"))

    # E-4
    def test_1002_point_5_rounds_down_to_1000(self):
        self.assertEqual(round_award(Decimal("1002.5")), Decimal("1000"))

    # 9.3
    def test_just_below_two_point_five_rounds_to_zero(self):
        self.assertEqual(round_award(Decimal("2.49")), Decimal("0"))

    # 9.3
    def test_just_above_two_point_five_rounds_to_five(self):
        self.assertEqual(round_award(Decimal("2.51")), Decimal("5"))

    # 9.3
    def test_just_below_seven_point_five_rounds_to_five(self):
        self.assertEqual(round_award(Decimal("7.49")), Decimal("5"))

    # 9.3
    def test_just_above_seven_point_five_rounds_to_ten(self):
        self.assertEqual(round_award(Decimal("7.51")), Decimal("10"))

    # 9.3
    def test_just_below_twelve_point_five_rounds_to_ten(self):
        self.assertEqual(round_award(Decimal("12.49")), Decimal("10"))

    # 9.3
    def test_just_above_twelve_point_five_rounds_to_fifteen(self):
        self.assertEqual(round_award(Decimal("12.51")), Decimal("15"))

    # 9.3
    def test_1002_point_49_rounds_to_1000(self):
        self.assertEqual(round_award(Decimal("1002.49")), Decimal("1000"))

    # 9.3
    def test_1002_point_51_rounds_to_1005(self):
        self.assertEqual(round_award(Decimal("1002.51")), Decimal("1005"))

    # 9.3
    def test_exact_multiple_unchanged(self):
        self.assertEqual(round_award(Decimal("1000")), Decimal("1000"))

    # 9.3
    def test_two_point_four_rounds_to_zero(self):
        self.assertEqual(round_award(Decimal("2.4")), Decimal("0"))

    # 9.3
    def test_two_point_six_rounds_to_five(self):
        self.assertEqual(round_award(Decimal("2.6")), Decimal("5"))

    # 9.4
    def test_zero_stays_zero(self):
        self.assertEqual(round_award(Decimal("0")), Decimal("0"))

    # 9.1
    def test_negative_amount_is_invalid(self):
        with self.assertRaises(ValueError):
            round_award(Decimal("-1"))

    # 9.1
    def test_integer_amount_is_invalid(self):
        with self.assertRaises(ValueError):
            round_award(10)


if __name__ == "__main__":
    unittest.main()
