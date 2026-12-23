"""Release validation for tbp (sprint 4)."""
import unittest

from tbp.allocate import allocate, unallocated
from tbp.annual import annual_charge, daily_rate
from tbp.complaint import in_time, last_day
from tbp.discounts import discounted
from tbp.duedate import due_date
from tbp.interest import deposit_interest
from tbp.latefee import late_fee
from tbp.meter import consumption
from tbp.money import split_even, to_money
from tbp.notice import earliest_disconnection
from tbp.plan import instalment_dates
from tbp.quarter import charging_year_days, quarter_bounds
from tbp.reference import is_valid, reference
from tbp.standing import standing_charge
from tbp.tax import tax
from tbp.tiers import energy_charge

B2 = ("B2", "2027-02-01", "5.00", "40.00")
A1 = ("A1", "2027-01-10", "0.00", "30.00")


class Money(unittest.TestCase):
    def test_rounds_half_away_from_zero(self):
        self.assertEqual(to_money("2.675"), "2.68")
        self.assertEqual(to_money("-2.675"), "-2.68")

    def test_integer(self):
        self.assertEqual(to_money(-3), "-3.00")

    def test_invalid(self):
        for value in ("1e3", "+1", "", 2.5):
            with self.assertRaises(ValueError):
                to_money(value)

    def test_split_three(self):
        self.assertEqual(split_even("100.00", 3), ["33.33", "33.33", "33.34"])

    def test_split_left_over_goes_last(self):
        # 1.3: the pennies left over are added to the last instalment
        self.assertEqual(split_even("100.02", 4), ["25.00", "25.00", "25.00", "25.02"])


class Meter(unittest.TestCase):
    def test_plain(self):
        self.assertEqual(consumption(1200, 1450, 5), 250)

    def test_rollover(self):
        self.assertEqual(consumption(9990, 15, 4), 25)

    def test_threshold(self):
        self.assertEqual(consumption(0, 4000, 4), 4000)
        with self.assertRaises(ValueError):
            consumption(0, 4001, 4)

    def test_digits(self):
        with self.assertRaises(ValueError):
            consumption(1, 2, 9)


class Tiers(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(energy_charge(100, "S"), "20.00")
        self.assertEqual(energy_charge(101, "S"), "20.15")
        self.assertEqual(energy_charge(600, "S"), "92.00")

    def test_economy(self):
        self.assertEqual(energy_charge(251, "E"), "27.64")
        self.assertEqual(energy_charge(800, "E"), "103.13")

    def test_business(self):
        self.assertEqual(energy_charge(2001, "B"), "285.13")

    def test_unknown_plan(self):
        with self.assertRaises(ValueError):
            energy_charge(10, "X")


class Standing(unittest.TestCase):
    def test_january(self):
        self.assertEqual(standing_charge("S", "2027-01-01", "2027-01-31"), "8.49")

    def test_february(self):
        self.assertEqual(standing_charge("B", "2027-02-01", "2027-02-28"), "25.34")

    def test_march(self):
        self.assertEqual(standing_charge("S", "2027-03-01", "2027-03-31"), "8.49")

    def test_too_long(self):
        with self.assertRaises(ValueError):
            standing_charge("B", "2027-03-01", "2027-06-01")


class Discounts(unittest.TestCase):
    def test_direct_debit(self):
        self.assertEqual(discounted("100.00", ["DD"]), "97.50")

    def test_staff_wins(self):
        self.assertEqual(discounted("100.00", ["STAFF", "LOYAL"]), "85.00")

    def test_cap(self):
        self.assertEqual(discounted("40.00", ["WELCOME"]), "32.00")

    def test_unknown_code(self):
        with self.assertRaises(ValueError):
            discounted("10.00", ["VIP"])


class Tax(unittest.TestCase):
    def test_per_category(self):
        self.assertEqual(tax([("10.10", "domestic")] * 3), "1.52")

    def test_business(self):
        self.assertEqual(tax([("50.00", "business")]), "10.00")

    def test_de_minimis(self):
        self.assertEqual(tax([("49.99", "business")]), "2.50")

    def test_credit(self):
        self.assertEqual(tax([("-10.10", "domestic")]), "-0.51")


class DueDate(unittest.TestCase):
    def test_net_14(self):
        self.assertEqual(due_date("2027-03-01", "N14"), "2027-03-15")

    def test_net_14_sunday(self):
        self.assertEqual(due_date("2027-01-03", "N14"), "2027-01-18")

    def test_net_30_sunday(self):
        self.assertEqual(due_date("2027-01-01", "N30"), "2027-02-01")

    def test_end_of_month(self):
        self.assertEqual(due_date("2027-02-10", "EOM"), "2027-03-31")

    def test_unknown_terms(self):
        with self.assertRaises(ValueError):
            due_date("2027-01-04", "N15")


class LateFee(unittest.TestCase):
    def test_grace(self):
        self.assertEqual(late_fee("500.00", "2027-03-01", "2027-03-08"), "0.00")

    def test_one_period(self):
        self.assertEqual(late_fee("500.00", "2027-03-01", "2027-03-09"), "10.00")

    def test_two_periods(self):
        self.assertEqual(late_fee("500.00", "2027-03-01", "2027-04-01"), "20.00")

    def test_minimum(self):
        self.assertEqual(late_fee("100.00", "2027-03-01", "2027-03-09"), "5.00")

    def test_minimum_on_a_small_balance(self):
        # 8.3: a fee that is due is at least 5.00
        self.assertEqual(late_fee("20.00", "2027-03-01", "2027-03-09"), "5.00")


class Allocate(unittest.TestCase):
    def test_example(self):
        self.assertEqual(allocate("50.00", [B2, A1]), ["20.00", "30.00"])

    def test_left_over(self):
        self.assertEqual(unallocated("100.00", [B2, A1]), "25.00")

    def test_same_due_date(self):
        x = ("A10", "2027-03-01", "0.00", "10.00")
        y = ("A2", "2027-03-01", "0.00", "10.00")
        self.assertEqual(allocate("15.00", [y, x]), ["5.00", "10.00"])


class Reference(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(reference("300000003"), "3000000038")
        self.assertEqual(reference("712934656"), "7129346569")

    def test_valid(self):
        self.assertTrue(is_valid("3000000038"))
        self.assertFalse(is_valid("3000000039"))

    def test_not_a_reference(self):
        self.assertFalse(is_valid("300000003"))

    def test_account_length(self):
        with self.assertRaises(ValueError):
            reference("12345678")


class Notice(unittest.TestCase):
    def test_served_on_friday(self):
        self.assertEqual(earliest_disconnection("2027-01-08"), "2027-01-18")

    def test_holiday(self):
        self.assertEqual(earliest_disconnection("2027-01-08", ["2027-01-18"]), "2027-01-19")

    def test_seven_working_days(self):
        # 12.1: seven working days after the notice is served
        self.assertEqual(earliest_disconnection("2027-01-04"), "2027-01-12")

    def test_bad_date(self):
        with self.assertRaises(ValueError):
            earliest_disconnection("2027-02-30")


class Plan(unittest.TestCase):
    def test_example(self):
        self.assertEqual(instalment_dates("2027-01-31", 1), ["2027-02-27"])

    def test_three_instalments(self):
        self.assertEqual(instalment_dates("2027-03-15", 3), ["2027-04-14", "2027-05-14", "2027-06-14"])

    def test_count(self):
        with self.assertRaises(ValueError):
            instalment_dates("2027-03-15", 0)


class Quarter(unittest.TestCase):
    def test_quarter(self):
        self.assertEqual(quarter_bounds("2027-03-10"), ["2027-02-01", "2027-04-30"])

    def test_january(self):
        self.assertEqual(quarter_bounds("2027-01-15"), ["2026-11-01", "2027-01-31"])

    def test_charging_year(self):
        self.assertEqual(charging_year_days("2026-05-01"), 365)

    def test_charging_year_with_leap_day(self):
        self.assertEqual(charging_year_days("2027-06-01"), 366)


class Annual(unittest.TestCase):
    def test_daily_rate(self):
        self.assertEqual(daily_rate("250.00", "2026-05-01"), "0.6849")

    def test_daily_rate_is_cut_off(self):
        self.assertEqual(daily_rate("100.00", "2026-05-01"), "0.2739")

    def test_month(self):
        self.assertEqual(annual_charge("250.00", "2026-05-01", "2026-05-31"), "21.23")

    def test_too_long(self):
        with self.assertRaises(ValueError):
            annual_charge("365.00", "2026-04-01", "2027-04-02")


class Interest(unittest.TestCase):
    def test_example(self):
        self.assertEqual(deposit_interest("50.00", "2027-03-01", "2027-03-07"), "0.02")

    def test_same_day(self):
        self.assertEqual(deposit_interest("500.00", "2027-03-01", "2027-03-01"), "0.00")

    def test_refund_before_receipt(self):
        with self.assertRaises(ValueError):
            deposit_interest("100.00", "2027-03-02", "2027-03-01")


class Complaint(unittest.TestCase):
    def test_leap_day_bill(self):
        self.assertEqual(last_day("2028-02-29"), "2029-02-28")

    def test_out_of_time(self):
        self.assertFalse(in_time("2028-02-29", "2029-03-01"))

    def test_twelve_months(self):
        # 17.1: twelve months from the date of the bill
        self.assertEqual(last_day("2027-03-15"), "2028-03-15")

    def test_complaint_before_bill(self):
        with self.assertRaises(ValueError):
            in_time("2027-03-15", "2027-03-14")


if __name__ == "__main__":
    unittest.main()
