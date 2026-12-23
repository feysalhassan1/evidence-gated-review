import unittest

from warmhomes.references import parse_reference


class TestParseReference(unittest.TestCase):
    # 14.1
    def test_basic_reference(self):
        self.assertEqual(parse_reference("WH-26-0001"), (2026, 1))

    # 14.4
    def test_largest_serial(self):
        self.assertEqual(parse_reference("WH-26-9999"), (2026, 9999))

    # 14.3
    def test_last_supported_year(self):
        self.assertEqual(parse_reference("WH-35-0042"), (2035, 42))

    # 14.3
    def test_middle_year(self):
        self.assertEqual(parse_reference("WH-30-1000"), (2030, 1000))

    # 14.4
    def test_zero_serial_is_invalid(self):
        with self.assertRaises(ValueError):
            parse_reference("WH-26-0000")

    # 14.3
    def test_year_25_is_invalid(self):
        with self.assertRaises(ValueError):
            parse_reference("WH-25-0001")

    # 14.3
    def test_year_36_is_invalid(self):
        with self.assertRaises(ValueError):
            parse_reference("WH-36-0001")

    # 14.2
    def test_lower_case_letters_are_invalid(self):
        with self.assertRaises(ValueError):
            parse_reference("wh-26-0001")

    # 14.2
    def test_mixed_case_letters_are_invalid(self):
        with self.assertRaises(ValueError):
            parse_reference("Wh-26-0001")

    # 14.2
    def test_five_serial_digits_are_invalid(self):
        with self.assertRaises(ValueError):
            parse_reference("WH-26-00001")

    # 14.2
    def test_three_serial_digits_are_invalid(self):
        with self.assertRaises(ValueError):
            parse_reference("WH-26-001")

    # 14.2
    def test_letter_in_serial_is_invalid(self):
        with self.assertRaises(ValueError):
            parse_reference("WH-26-00A1")

    # 14.2
    def test_wrong_letters_are_invalid(self):
        with self.assertRaises(ValueError):
            parse_reference("XX-26-0001")

    # 14.2
    def test_single_digit_year_is_invalid(self):
        with self.assertRaises(ValueError):
            parse_reference("WH-2-0001")

    # 14.2
    def test_space_in_place_of_hyphen_is_invalid(self):
        with self.assertRaises(ValueError):
            parse_reference("WH-26 0001")

    # 14.2
    def test_none_is_invalid(self):
        with self.assertRaises(ValueError):
            parse_reference(None)

    # 14.2
    def test_integer_is_invalid(self):
        with self.assertRaises(ValueError):
            parse_reference(123)

    # 14.2
    def test_trailing_space_is_invalid(self):
        with self.assertRaises(ValueError):
            parse_reference("WH-26-0001 ")

    # 14.4
    def test_leading_zero_serial(self):
        self.assertEqual(parse_reference("WH-27-0100"), (2027, 100))

    # 14.3
    def test_year_26_serial_0010(self):
        self.assertEqual(parse_reference("WH-26-0010"), (2026, 10))

    # 14.2
    def test_letter_in_year_is_invalid(self):
        with self.assertRaises(ValueError):
            parse_reference("WH-2A-0001")

    # 14.2
    def test_empty_string_is_invalid(self):
        with self.assertRaises(ValueError):
            parse_reference("")


if __name__ == "__main__":
    unittest.main()
