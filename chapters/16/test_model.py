import unittest
from model import Booking, fits, price

class DeskTests(unittest.TestCase):
    def test_last_seat(self):
        child = Booking("A2", "M", 0, 1)
        self.assertTrue(fits(child, 7))
        self.assertFalse(fits(child, 8))

    def test_evening_price(self):
        group = Booking("B1", "E", 5, 3, True)
        self.assertEqual(price(group), 73)

    def test_negative_count(self):
        with self.assertRaises(ValueError):
            Booking("N1", "M", 2, -1)

    def test_boolean_counts(self):
        with self.assertRaises(ValueError):
            Booking("X1", "M", True, 1)
        with self.assertRaises(ValueError):
            Booking("X2", "M", 1, False)

    def test_bad_voucher(self):
        with self.assertRaises(ValueError):
            Booking("X3", "E", 1, 1, "no")
        with self.assertRaises(ValueError):
            Booking("X4", "E", 1, 1, 1)

    def test_child_prices(self):
        one = Booking("C1", "M", 0, 1, True)
        two = Booking("C2", "M", 0, 2, True)
        self.assertEqual(price(one), 1)
        self.assertEqual(price(two), 7)

    def test_bad_room_count(self):
        child = Booking("A2", "M", 0, 1)
        with self.assertRaises(ValueError):
            fits(child, 9)

if __name__ == "__main__":
    unittest.main(argv=["test"], exit=False)
