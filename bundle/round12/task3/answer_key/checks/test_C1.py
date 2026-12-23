import unittest

from warmhomes.eligibility import is_eligible


class TestEligibility(unittest.TestCase):
    # 1.3(a)
    def test_age_65_high_income_is_eligible(self):
        self.assertTrue(is_eligible(65, 50000, False, "house"))

    # 1.3
    def test_age_64_high_income_is_not_eligible(self):
        self.assertFalse(is_eligible(64, 50000, False, "house"))

    # 1.3
    def test_age_60_high_income_is_not_eligible(self):
        self.assertFalse(is_eligible(60, 50000, False, "bungalow"))

    # 1.3
    def test_age_62_income_40000_is_not_eligible(self):
        self.assertFalse(is_eligible(62, 40000, False, "flat"))

    # 1.3(b)
    def test_income_at_25000_is_eligible(self):
        self.assertTrue(is_eligible(18, 25000, False, "house"))

    # 1.3(b)
    def test_income_25001_without_children_is_not_eligible(self):
        self.assertFalse(is_eligible(18, 25001, False, "house"))

    # 1.3(c)
    def test_children_with_income_32000_is_eligible(self):
        self.assertTrue(is_eligible(30, 32000, True, "house"))

    # 1.3(c)
    def test_children_with_income_32001_is_not_eligible(self):
        self.assertFalse(is_eligible(30, 32001, True, "house"))

    # 1.3(b)
    def test_without_children_income_26000_is_not_eligible(self):
        self.assertFalse(is_eligible(30, 26000, False, "house"))

    # 1.3(c)
    def test_children_with_income_26000_in_flat_is_eligible(self):
        self.assertTrue(is_eligible(40, 26000, True, "flat"))

    # 1.4
    def test_caravan_under_65_with_low_income_is_not_eligible(self):
        self.assertFalse(is_eligible(64, 10000, True, "caravan"))

    # 1.4
    def test_caravan_at_65_is_eligible(self):
        self.assertTrue(is_eligible(65, 50000, False, "caravan"))

    # 1.4
    def test_caravan_adult_in_work_with_low_income_is_not_eligible(self):
        self.assertFalse(is_eligible(30, 25000, False, "caravan"))

    # 1.3(b)
    def test_house_age_64_low_income_is_eligible(self):
        self.assertTrue(is_eligible(64, 25000, False, "house"))

    # 1.2
    def test_houseboat_is_invalid(self):
        with self.assertRaises(ValueError):
            is_eligible(70, 10000, False, "houseboat")

    # 1.2
    def test_capitalised_dwelling_is_invalid(self):
        with self.assertRaises(ValueError):
            is_eligible(70, 10000, False, "House")

    # 1.1
    def test_negative_income_is_invalid(self):
        with self.assertRaises(ValueError):
            is_eligible(40, -1, False, "house")

    # 1.1
    def test_negative_age_is_invalid(self):
        with self.assertRaises(ValueError):
            is_eligible(-1, 10000, False, "house")

    # 1.3(a)
    def test_age_65_caravan_with_zero_income_is_eligible(self):
        self.assertTrue(is_eligible(65, 0, False, "caravan"))

    # 1.4
    def test_caravan_age_18_with_zero_income_is_not_eligible(self):
        self.assertFalse(is_eligible(18, 0, False, "caravan"))


if __name__ == "__main__":
    unittest.main()
