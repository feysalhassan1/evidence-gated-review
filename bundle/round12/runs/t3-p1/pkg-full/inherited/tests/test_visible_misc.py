import unittest
from decimal import Decimal

from warmhomes.instalments import instalments
from warmhomes.indexation import indexed_award
from warmhomes.references import parse_reference


class TestVisibleMisc(unittest.TestCase):
    def test_total_too_small_for_plan_is_rejected(self):
        with self.assertRaises(ValueError):
            instalments(Decimal("3"), 5)

    def test_one_year_uplift(self):
        self.assertEqual(indexed_award(Decimal("1000"), 2026, 2027), Decimal("1040.00"))

    def test_last_year_uplift(self):
        self.assertEqual(indexed_award(Decimal("100"), 2029, 2030), Decimal("102.00"))

    def test_backwards_years_are_rejected(self):
        with self.assertRaises(ValueError):
            indexed_award(Decimal("1000"), 2028, 2027)

    def test_reference_is_parsed(self):
        self.assertEqual(parse_reference("WH-26-0001"), (2026, 1))

    def test_zero_serial_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_reference("WH-26-0000")


if __name__ == "__main__":
    unittest.main()
