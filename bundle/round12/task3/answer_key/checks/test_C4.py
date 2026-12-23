import unittest

from warmhomes.points import priority_points


class TestPriorityPoints(unittest.TestCase):
    # 4.2
    def test_age_59_gives_no_age_points(self):
        self.assertEqual(priority_points(59, False, False, 0), 0)

    # 4.2
    def test_age_60_gives_one_point(self):
        self.assertEqual(priority_points(60, False, False, 0), 1)

    # 4.2
    def test_age_61_gives_two_points(self):
        self.assertEqual(priority_points(61, False, False, 0), 2)

    # 4.2
    def test_age_74_gives_fifteen_points(self):
        self.assertEqual(priority_points(74, False, False, 0), 15)

    # 4.2
    def test_age_75_gives_fifteen_points(self):
        self.assertEqual(priority_points(75, False, False, 0), 15)

    # 4.2
    def test_age_90_gives_fifteen_points(self):
        self.assertEqual(priority_points(90, False, False, 0), 15)

    # 4.3
    def test_children_give_ten_points(self):
        self.assertEqual(priority_points(40, True, False, 0), 10)

    # 4.3
    def test_children_and_disability_give_eighteen_points(self):
        self.assertEqual(priority_points(50, True, True, 0), 18)

    # 4.3
    def test_children_with_age_and_one_year_resident(self):
        self.assertEqual(priority_points(60, True, False, 1), 13)

    # 4.3
    def test_children_with_three_years_resident(self):
        self.assertEqual(priority_points(45, True, False, 3), 16)

    # 4.3
    def test_all_parts_combined(self):
        self.assertEqual(priority_points(65, True, True, 2), 28)

    # 4.4
    def test_disability_gives_eight_points(self):
        self.assertEqual(priority_points(55, False, True, 0), 8)

    # 4.4
    def test_no_disability_gives_no_points(self):
        self.assertEqual(priority_points(55, False, False, 0), 0)

    # 4.5
    def test_one_year_resident_gives_two_points(self):
        self.assertEqual(priority_points(40, False, False, 1), 2)

    # 4.5
    def test_four_years_resident_gives_eight_points(self):
        self.assertEqual(priority_points(40, False, False, 4), 8)

    # 4.5
    def test_five_years_resident_gives_ten_points(self):
        self.assertEqual(priority_points(40, False, False, 5), 10)

    # 4.5
    def test_twelve_years_resident_capped_at_ten(self):
        self.assertEqual(priority_points(40, False, False, 12), 10)

    # 4.6
    def test_high_score_combined(self):
        self.assertEqual(priority_points(74, True, True, 7), 43)

    # 4.1
    def test_negative_age_is_invalid(self):
        with self.assertRaises(ValueError):
            priority_points(-1, False, False, 0)

    # 4.1
    def test_negative_residence_is_invalid(self):
        with self.assertRaises(ValueError):
            priority_points(40, False, False, -1)


if __name__ == "__main__":
    unittest.main()
