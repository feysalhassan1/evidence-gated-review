import unittest

from warmhomes.eligibility import is_eligible
from warmhomes.income import assessed_income
from warmhomes.bands import grant_band
from warmhomes.points import priority_points


class TestVisibleBasics(unittest.TestCase):
    def test_older_applicant_on_house_is_eligible(self):
        self.assertTrue(is_eligible(70, 50000, False, "house"))

    def test_young_applicant_above_income_limit_is_not_eligible(self):
        self.assertFalse(is_eligible(30, 25001, False, "house"))

    def test_older_applicant_in_caravan_is_eligible(self):
        self.assertTrue(is_eligible(70, 50000, False, "caravan"))

    def test_unknown_dwelling_is_rejected(self):
        with self.assertRaises(ValueError):
            is_eligible(70, 50000, False, "tent")

    def test_income_without_savings_or_dependants(self):
        self.assertEqual(assessed_income(20000, 0, 0), 20000)

    def test_one_dependant_reduces_income(self):
        self.assertEqual(assessed_income(20000, 0, 1), 17600)

    def test_income_floors_at_zero(self):
        self.assertEqual(assessed_income(1000, 0, 1), 0)

    def test_band_a_top(self):
        self.assertEqual(grant_band(12000, 1), "A")

    def test_band_b_bottom(self):
        self.assertEqual(grant_band(12001, 1), "B")

    def test_single_low_income_household_is_band_a(self):
        self.assertEqual(grant_band(15000, 3), "A")

    def test_age_points_with_residence(self):
        self.assertEqual(priority_points(70, False, False, 2), 15)

    def test_age_and_disability_points(self):
        self.assertEqual(priority_points(70, False, True, 0), 19)


if __name__ == "__main__":
    unittest.main()
