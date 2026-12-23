import unittest
from decimal import Decimal

from warmhomes.award import base_award, award_for


class TestAward(unittest.TestCase):
    # 6.1
    def test_base_award_band_a(self):
        self.assertEqual(base_award("A"), Decimal("2400"))

    # 6.1
    def test_base_award_band_b(self):
        self.assertEqual(base_award("B"), Decimal("1800"))

    # 6.1
    def test_base_award_band_c(self):
        self.assertEqual(base_award("C"), Decimal("1200"))

    # 6.1
    def test_base_award_band_d(self):
        self.assertEqual(base_award("D"), Decimal("600"))

    # 6.1
    def test_base_award_unknown_band_is_invalid(self):
        with self.assertRaises(ValueError):
            base_award("E")

    # 6.1
    def test_base_award_lower_case_band_is_invalid(self):
        with self.assertRaises(ValueError):
            base_award("a")

    # 6.1
    def test_base_award_non_string_is_invalid(self):
        with self.assertRaises(ValueError):
            base_award(None)

    # 6.3
    def test_award_for_band_a_size_one(self):
        self.assertEqual(award_for("A", 1), Decimal("2400"))

    # 6.3
    def test_award_for_band_b_size_one(self):
        self.assertEqual(award_for("B", 1), Decimal("1800"))

    # 6.3
    def test_award_for_band_d_size_one(self):
        self.assertEqual(award_for("D", 1), Decimal("600"))

    # 6.3
    def test_award_for_band_a_size_two(self):
        self.assertEqual(award_for("A", 2), Decimal("2650"))

    # 6.3
    def test_award_for_band_a_size_three(self):
        self.assertEqual(award_for("A", 3), Decimal("2900"))

    # 6.3
    def test_award_for_band_b_size_two(self):
        self.assertEqual(award_for("B", 2), Decimal("2050"))

    # 6.3
    def test_award_for_band_c_size_two(self):
        self.assertEqual(award_for("C", 2), Decimal("1450"))

    # 6.3
    def test_award_for_band_d_size_two(self):
        self.assertEqual(award_for("D", 2), Decimal("850"))

    # 6.3
    def test_award_for_band_c_size_four(self):
        self.assertEqual(award_for("C", 4), Decimal("1950"))

    # 6.3
    def test_award_for_band_d_size_eight(self):
        self.assertEqual(award_for("D", 8), Decimal("2350"))

    # 6.3
    def test_award_for_band_a_size_eight(self):
        self.assertEqual(award_for("A", 8), Decimal("4150"))

    # 6.2
    def test_award_for_size_zero_is_invalid(self):
        with self.assertRaises(ValueError):
            award_for("A", 0)

    # 6.2
    def test_award_for_size_nine_is_invalid(self):
        with self.assertRaises(ValueError):
            award_for("A", 9)

    # 6.2
    def test_award_for_unknown_band_is_invalid(self):
        with self.assertRaises(ValueError):
            award_for("E", 1)


if __name__ == "__main__":
    unittest.main()
