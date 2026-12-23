import unittest
from datetime import date

from warmhomes.ranking import rank_applications


def app(ident, points, when, reference):
    return {"id": ident, "points": points, "date": when, "reference": reference}


class TestRanking(unittest.TestCase):
    # 5.1
    def test_empty_list_returns_empty_list(self):
        self.assertEqual(rank_applications([]), [])

    # 5.2
    def test_higher_points_first(self):
        apps = [app("a", 10, date(2026, 5, 1), "WH-26-0001"),
                app("b", 20, date(2026, 6, 1), "WH-26-0002")]
        self.assertEqual(rank_applications(apps), ["b", "a"])

    # 5.2
    def test_three_distinct_scores_ordered(self):
        apps = [app("a", 5, date(2026, 5, 1), "WH-26-0001"),
                app("b", 15, date(2026, 5, 1), "WH-26-0002"),
                app("c", 10, date(2026, 5, 1), "WH-26-0003")]
        self.assertEqual(rank_applications(apps), ["b", "c", "a"])

    # 5.3
    def test_equal_points_earlier_date_first(self):
        apps = [app("a", 10, date(2026, 6, 1), "WH-26-0001"),
                app("b", 10, date(2026, 5, 1), "WH-26-0002")]
        self.assertEqual(rank_applications(apps), ["b", "a"])

    # 5.3
    def test_equal_points_september_dates(self):
        apps = [app("a", 10, date(2026, 9, 30), "WH-26-0001"),
                app("b", 10, date(2026, 9, 29), "WH-26-0002")]
        self.assertEqual(rank_applications(apps), ["b", "a"])

    # 5.3
    def test_equal_points_january_dates(self):
        apps = [app("a", 7, date(2027, 1, 2), "WH-27-0001"),
                app("b", 7, date(2027, 1, 1), "WH-27-0002")]
        self.assertEqual(rank_applications(apps), ["b", "a"])

    # 5.2
    def test_points_outrank_date(self):
        apps = [app("a", 20, date(2026, 9, 1), "WH-26-0001"),
                app("b", 10, date(2026, 4, 1), "WH-26-0002")]
        self.assertEqual(rank_applications(apps), ["a", "b"])

    # 5.4
    def test_equal_points_and_date_lower_reference_first(self):
        apps = [app("a", 10, date(2026, 5, 1), "WH-26-0002"),
                app("b", 10, date(2026, 5, 1), "WH-26-0001")]
        self.assertEqual(rank_applications(apps), ["b", "a"])

    # 5.4
    def test_reference_prefix_shorter_first(self):
        apps = [app("a", 10, date(2026, 5, 1), "WH-26-10"),
                app("b", 10, date(2026, 5, 1), "WH-26-1")]
        self.assertEqual(rank_applications(apps), ["b", "a"])

    # 5.5
    def test_equal_points_date_reference_lower_id_first(self):
        apps = [app("b", 10, date(2026, 5, 1), "WH-26-0001"),
                app("a", 10, date(2026, 5, 1), "WH-26-0001")]
        self.assertEqual(rank_applications(apps), ["a", "b"])

    # 5.3
    def test_three_way_tie_mixed(self):
        apps = [app("x", 10, date(2026, 5, 2), "WH-26-0002"),
                app("y", 10, date(2026, 5, 1), "WH-26-0009"),
                app("z", 10, date(2026, 5, 1), "WH-26-0001")]
        self.assertEqual(rank_applications(apps), ["z", "y", "x"])

    # 5.6
    def test_every_id_returned_once(self):
        apps = [app("a", 5, date(2026, 5, 1), "WH-26-0003"),
                app("b", 9, date(2026, 4, 1), "WH-26-0001"),
                app("c", 9, date(2026, 3, 1), "WH-26-0002")]
        self.assertEqual(sorted(rank_applications(apps)), ["a", "b", "c"])

    # 5.1
    def test_missing_key_is_invalid(self):
        with self.assertRaises(ValueError):
            rank_applications([{"id": "a", "points": 5, "date": date(2026, 5, 1)}])

    # 5.1
    def test_non_integer_points_is_invalid(self):
        with self.assertRaises(ValueError):
            rank_applications([app("a", "5", date(2026, 5, 1), "WH-26-0001")])

    # 5.1
    def test_non_date_value_is_invalid(self):
        with self.assertRaises(ValueError):
            rank_applications([app("a", 5, "2026-05-01", "WH-26-0001")])

    # 5.1
    def test_duplicate_id_is_invalid(self):
        with self.assertRaises(ValueError):
            rank_applications([app("a", 5, date(2026, 5, 1), "WH-26-0001"),
                               app("a", 6, date(2026, 5, 2), "WH-26-0002")])

    # 5.1
    def test_empty_id_is_invalid(self):
        with self.assertRaises(ValueError):
            rank_applications([app("", 5, date(2026, 5, 1), "WH-26-0001")])

    # 5.1
    def test_non_list_is_invalid(self):
        with self.assertRaises(ValueError):
            rank_applications({"id": "a"})

    # 5.1
    def test_non_dict_item_is_invalid(self):
        with self.assertRaises(ValueError):
            rank_applications([("a", 5, date(2026, 5, 1), "WH-26-0001")])


if __name__ == "__main__":
    unittest.main()
