"""Release validation for lending (LNR 6.1)."""
import unittest

from lending.cards import card_number, is_valid_card
from lending.due import return_by
from lending.fines import overdue_fine
from lending.holds import hold_order
from lending.limits import hold_allowed
from lending.loans import loan_days
from lending.lost import lost_charge
from lending.membership import expiry_date, renewal_open
from lending.reminders import reminder_dates
from lending.renewals import renew
from lending.rounding import round_fine
from lending.shelf import pickup_deadline
from lending.suspension import blocked
from lending.transfers import transfer_arrival


class Loans(unittest.TestCase):
    def test_table(self):
        self.assertEqual(loan_days("book", "child"), 28)
        self.assertEqual(loan_days("dvd", "staff"), 14)

    def test_new_release(self):
        self.assertEqual(loan_days("book", "staff", True), 14)

    def test_child_laptop(self):
        with self.assertRaises(ValueError):
            loan_days("laptop", "child")


class ReturnDate(unittest.TestCase):
    def test_plain(self):
        self.assertEqual(return_by("2027-03-01", 21), "2027-03-22")

    def test_sunday(self):
        self.assertEqual(return_by("2027-03-01", 6), "2027-03-08")

    def test_range(self):
        with self.assertRaises(ValueError):
            return_by("2027-03-01", 91)


class Renewals(unittest.TestCase):
    def test_renew(self):
        self.assertEqual(renew("2027-03-10", "2027-03-05", 0, 21, 0), "2027-03-26")

    def test_twice(self):
        self.assertIsNone(renew("2027-03-10", "2027-03-05", 2, 21, 0))

    def test_hold_waiting(self):
        self.assertIsNone(renew("2027-03-10", "2027-03-05", 0, 21, 1))


class Fines(unittest.TestCase):
    def test_grace(self):
        self.assertEqual(overdue_fine("dvd", "2027-03-01", "2027-03-03"), "0.00")

    def test_week(self):
        self.assertEqual(overdue_fine("magazine", "2027-03-01", "2027-03-08"), "0.60")

    def test_cap(self):
        self.assertEqual(overdue_fine("laptop", "2027-03-01", "2027-03-20"), "40.00")


class Rounding(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(round_fine("1.03"), "1.05")
        self.assertEqual(round_fine("12.375"), "12.40")

    def test_too_many_decimals(self):
        with self.assertRaises(ValueError):
            round_fine("1.2345")


class Holds(unittest.TestCase):
    def test_example(self):
        self.assertEqual(hold_order([("H2", "2027-03-02", "adult", False), ("H1", "2027-03-01", "staff", False)]),
                         ["H1", "H2"])

    def test_accessibility(self):
        self.assertEqual(hold_order([("A", "2027-03-01", "adult", False), ("Z", "2027-03-05", "staff", True)]),
                         ["Z", "A"])


class Shelf(unittest.TestCase):
    def test_bad_date(self):
        with self.assertRaises(ValueError):
            pickup_deadline("2027-02-30")


class Lost(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(lost_charge("book", "20.00", 3), "19.00")
        self.assertEqual(lost_charge("laptop", "600.00", 4), "620.00")


class Membership(unittest.TestCase):
    def test_expiry(self):
        self.assertEqual(expiry_date("2027-03-15", "adult"), "2030-03-14")

    def test_window(self):
        self.assertTrue(renewal_open("2030-06-30", "2030-07-30"))


class Blocked(unittest.TestCase):
    def test_examples(self):
        self.assertFalse(blocked("9.99", 0, "adult"))
        self.assertTrue(blocked("5.00", 0, "child"))


class Transfers(unittest.TestCase):
    def test_same_zone(self):
        self.assertEqual(transfer_arrival("2027-03-01", "CEN", "HIL"), "2027-03-02")

    def test_same_branch(self):
        self.assertEqual(transfer_arrival("2027-03-07", "CEN", "CEN"), "2027-03-07")


class Limits(unittest.TestCase):
    def test_adult(self):
        self.assertTrue(hold_allowed("adult", 14, "book"))
        self.assertFalse(hold_allowed("adult", 3, "laptop", 1))


class Reminders(unittest.TestCase):
    def test_courtesy(self):
        dates = reminder_dates("2027-03-10")
        self.assertEqual(len(dates), 4)
        self.assertEqual(dates[0], "2027-03-08")


class Cards(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(card_number("123456789012"), "1234567890125")
        self.assertEqual(card_number("000000000006"), "000000000006X")

    def test_not_valid(self):
        self.assertFalse(is_valid_card(None))
        self.assertTrue(is_valid_card("1234567890125"))


if __name__ == "__main__":
    unittest.main()
