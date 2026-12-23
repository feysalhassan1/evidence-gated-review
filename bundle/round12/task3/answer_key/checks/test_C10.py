import unittest
from datetime import date

from warmhomes.window import window_bounds, in_window


class TestApplicationWindow(unittest.TestCase):
    # 10.2
    def test_bounds_2026_open_on_6_april(self):
        self.assertEqual(window_bounds(2026)[0], date(2026, 4, 6))

    # E-5
    def test_bounds_2026_close_on_15_october(self):
        self.assertEqual(window_bounds(2026)[1], date(2026, 10, 15))

    # 10.2
    def test_bounds_2027_open_on_6_april(self):
        self.assertEqual(window_bounds(2027)[0], date(2027, 4, 6))

    # E-5
    def test_bounds_2027_close_on_15_october(self):
        self.assertEqual(window_bounds(2027)[1], date(2027, 10, 15))

    # 10.3
    def test_bounds_2035_pair(self):
        self.assertEqual(window_bounds(2035), (date(2035, 4, 6), date(2035, 10, 15)))

    # 10.1
    def test_bounds_2025_is_invalid(self):
        with self.assertRaises(ValueError):
            window_bounds(2025)

    # 10.1
    def test_bounds_2036_is_invalid(self):
        with self.assertRaises(ValueError):
            window_bounds(2036)

    # 10.1
    def test_bounds_string_year_is_invalid(self):
        with self.assertRaises(ValueError):
            window_bounds("2026")

    # 10.2
    def test_opening_day_is_inside(self):
        self.assertTrue(in_window(date(2026, 4, 6), 2026))

    # 10.2
    def test_day_before_opening_is_outside(self):
        self.assertFalse(in_window(date(2026, 4, 5), 2026))

    # 10.2
    def test_first_of_april_is_outside(self):
        self.assertFalse(in_window(date(2026, 4, 1), 2026))

    # 10.2
    def test_second_of_april_is_outside(self):
        self.assertFalse(in_window(date(2026, 4, 2), 2026))

    # 10.2
    def test_third_of_april_is_outside(self):
        self.assertFalse(in_window(date(2026, 4, 3), 2026))

    # 10.4
    def test_mid_june_is_inside(self):
        self.assertTrue(in_window(date(2026, 6, 15), 2026))

    # E-5
    def test_closing_day_is_inside(self):
        self.assertTrue(in_window(date(2026, 10, 15), 2026))

    # E-5
    def test_day_after_closing_is_outside(self):
        self.assertFalse(in_window(date(2026, 10, 16), 2026))

    # E-5
    def test_first_of_october_is_inside(self):
        self.assertTrue(in_window(date(2026, 10, 1), 2026))

    # 10.3
    def test_30_september_is_inside(self):
        self.assertTrue(in_window(date(2026, 9, 30), 2026))

    # 10.4
    def test_31_march_is_outside(self):
        self.assertFalse(in_window(date(2026, 3, 31), 2026))

    # 10.2
    def test_5_april_2027_is_outside(self):
        self.assertFalse(in_window(date(2027, 4, 5), 2027))

    # 10.2
    def test_6_april_2027_is_inside(self):
        self.assertTrue(in_window(date(2027, 4, 6), 2027))

    # 10.4
    def test_string_date_is_invalid(self):
        with self.assertRaises(ValueError):
            in_window("2026-06-15", 2026)

    # 10.1
    def test_in_window_2036_is_invalid(self):
        with self.assertRaises(ValueError):
            in_window(date(2026, 6, 1), 2036)

    # 10.1
    def test_in_window_2025_is_invalid(self):
        with self.assertRaises(ValueError):
            in_window(date(2026, 6, 1), 2025)


if __name__ == "__main__":
    unittest.main()
