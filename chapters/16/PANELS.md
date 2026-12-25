# Hour 16 · Test the Boundaries

These are the teaching panels in reading order. Some intentionally fail. Use the assembled Python files for working versions.

## test_model.py   /   full first version

```text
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

if __name__ == "__main__":
    unittest.main(argv=["test"], exit=False)
```

## test_seats.py   /   run with Python 3

```text
import unittest

def fits(count):
    return 1 <= count <= 8

class SeatTests(unittest.TestCase):
    def test_limit(self):
        self.assertTrue(fits(7))
        self.assertTrue(fits(8))
        self.assertFalse(fits(9))
        self.assertFalse(fits(0))

if __name__ == "__main__":
    unittest.main(argv=["test"], exit=False)
```

## model.py   /   deliberate replacement return

```text
    return taken + card.adults + card.children < 8
```

## model.py   /   corrected replacement return

```text
    return taken + card.adults + card.children <= 8
```

## Deliberate mistake   /   inside the count loop

```text
            if not isinstance(count, int) or count < 0:
```

## Corrected replacement   /   inside the loop

```text
            if type(count) is not int or count < 0:
```

## test_model.py   /   four additional methods

```text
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
```
