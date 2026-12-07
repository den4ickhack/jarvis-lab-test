import unittest
from app import booking_quote


class PricingTests(unittest.TestCase):
    def test_studio_two_nights(self):
        self.assertEqual(booking_quote('studio', 2), {'total': 4100, 'deposit': 2000})

    def test_zero_nights(self):
        with self.assertRaises(ValueError):
            booking_quote('studio', 0)

    def test_negative_nights(self):
        with self.assertRaises(ValueError):
            booking_quote('loft', -1)

    def test_loft_two_nights(self):
        self.assertEqual(booking_quote('loft', 2), {'total': 5500, 'deposit': 3000})

    def test_unknown_listing(self):
        with self.assertRaises(ValueError):
            booking_quote('missing', 2)
