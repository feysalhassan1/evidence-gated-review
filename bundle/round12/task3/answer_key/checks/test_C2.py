import unittest

from warmhomes.income import assessed_income


class TestAssessedIncome(unittest.TestCase):
    # 2.4
    def test_no_savings_no_dependants(self):
        self.assertEqual(assessed_income(20000, 0, 0), 20000)

    # E-1
    def test_savings_at_10000_add_nothing(self):
        self.assertEqual(assessed_income(20000, 10000, 0), 20000)

    # E-1
    def test_savings_10499_add_nothing(self):
        self.assertEqual(assessed_income(20000, 10499, 0), 20000)

    # E-1
    def test_savings_10500_add_26(self):
        self.assertEqual(assessed_income(20000, 10500, 0), 20026)

    # E-1
    def test_savings_10999_add_26(self):
        self.assertEqual(assessed_income(20000, 10999, 0), 20026)

    # E-1
    def test_savings_11000_add_52(self):
        self.assertEqual(assessed_income(20000, 11000, 0), 20052)

    # E-1
    def test_savings_12000_add_104(self):
        self.assertEqual(assessed_income(5000, 12000, 0), 5104)

    # E-1
    def test_savings_6000_add_nothing(self):
        self.assertEqual(assessed_income(5000, 6000, 0), 5000)

    # E-1
    def test_savings_6500_add_nothing(self):
        self.assertEqual(assessed_income(5000, 6500, 0), 5000)

    # E-1
    def test_savings_9999_add_nothing(self):
        self.assertEqual(assessed_income(5000, 9999, 0), 5000)

    # 2.3
    def test_one_dependant_deducts_2400(self):
        self.assertEqual(assessed_income(30000, 0, 1), 27600)

    # 2.3
    def test_three_dependants_deduct_7200(self):
        self.assertEqual(assessed_income(30000, 0, 3), 22800)

    # 2.4
    def test_result_below_zero_is_zero(self):
        self.assertEqual(assessed_income(1000, 0, 1), 0)

    # 2.3
    def test_deduction_leaves_200(self):
        self.assertEqual(assessed_income(5000, 500, 2), 200)

    # 2.4
    def test_result_exactly_zero_stays_zero(self):
        self.assertEqual(assessed_income(2400, 0, 1), 0)

    # 2.4
    def test_result_minus_one_becomes_zero(self):
        self.assertEqual(assessed_income(2399, 0, 1), 0)

    # 2.1
    def test_negative_income_is_invalid(self):
        with self.assertRaises(ValueError):
            assessed_income(-1, 0, 0)

    # 2.1
    def test_negative_savings_is_invalid(self):
        with self.assertRaises(ValueError):
            assessed_income(10000, -1, 0)

    # 2.1
    def test_eight_dependants_is_invalid(self):
        with self.assertRaises(ValueError):
            assessed_income(30000, 0, 8)

    # 2.1
    def test_negative_dependants_is_invalid(self):
        with self.assertRaises(ValueError):
            assessed_income(30000, 0, -1)

    # E-1
    def test_savings_tariff_then_dependant_deduction(self):
        self.assertEqual(assessed_income(20000, 16000, 1), 17912)


if __name__ == "__main__":
    unittest.main()
