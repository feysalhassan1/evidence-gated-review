import unittest

from warmhomes.bands import grant_band


class TestGrantBand(unittest.TestCase):
    # 3.2
    def test_size_one_12000_is_band_a(self):
        self.assertEqual(grant_band(12000, 1), "A")

    # 3.2
    def test_size_one_12001_is_band_b(self):
        self.assertEqual(grant_band(12001, 1), "B")

    # 3.2
    def test_size_one_18000_is_band_b(self):
        self.assertEqual(grant_band(18000, 1), "B")

    # 3.2
    def test_size_one_18001_is_band_c(self):
        self.assertEqual(grant_band(18001, 1), "C")

    # 3.2
    def test_size_one_24000_is_band_c(self):
        self.assertEqual(grant_band(24000, 1), "C")

    # 3.2
    def test_size_one_24001_is_band_d(self):
        self.assertEqual(grant_band(24001, 1), "D")

    # 3.2
    def test_zero_assessed_size_one_is_band_a(self):
        self.assertEqual(grant_band(0, 1), "A")

    # E-2
    def test_size_two_14500_is_band_a(self):
        self.assertEqual(grant_band(14500, 2), "A")

    # E-2
    def test_size_two_14501_is_band_b(self):
        self.assertEqual(grant_band(14501, 2), "B")

    # E-2
    def test_size_two_20500_is_band_b(self):
        self.assertEqual(grant_band(20500, 2), "B")

    # E-2
    def test_size_two_20501_is_band_c(self):
        self.assertEqual(grant_band(20501, 2), "C")

    # E-2
    def test_size_two_26500_is_band_c(self):
        self.assertEqual(grant_band(26500, 2), "C")

    # E-2
    def test_size_two_26501_is_band_d(self):
        self.assertEqual(grant_band(26501, 2), "D")

    # E-2
    def test_size_three_17000_is_band_a(self):
        self.assertEqual(grant_band(17000, 3), "A")

    # E-2
    def test_size_three_23001_is_band_c(self):
        self.assertEqual(grant_band(23001, 3), "C")

    # E-2
    def test_size_three_29001_is_band_d(self):
        self.assertEqual(grant_band(29001, 3), "D")

    # E-2
    def test_size_eight_29500_is_band_a(self):
        self.assertEqual(grant_band(29500, 8), "A")

    # E-2
    def test_size_eight_35501_is_band_c(self):
        self.assertEqual(grant_band(35501, 8), "C")

    # E-2
    def test_size_eight_41500_is_band_c(self):
        self.assertEqual(grant_band(41500, 8), "C")

    # E-2
    def test_size_eight_41501_is_band_d(self):
        self.assertEqual(grant_band(41501, 8), "D")

    # 3.1
    def test_negative_assessed_is_invalid(self):
        with self.assertRaises(ValueError):
            grant_band(-1, 1)

    # 3.1
    def test_household_size_zero_is_invalid(self):
        with self.assertRaises(ValueError):
            grant_band(10000, 0)

    # 3.1
    def test_household_size_nine_is_invalid(self):
        with self.assertRaises(ValueError):
            grant_band(10000, 9)


if __name__ == "__main__":
    unittest.main()
