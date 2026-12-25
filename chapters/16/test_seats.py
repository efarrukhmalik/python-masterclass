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
