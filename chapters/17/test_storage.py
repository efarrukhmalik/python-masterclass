import sqlite3
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from model import Booking
from storage import setup, insert_booking
from storage import find_booking

class StorageTests(unittest.TestCase):
    def test_original_survives(self):
        first = Booking("A1", "M", 4, 3,
                        note="O'Neil")
        other = Booking("A1", "M", 3, 3)
        with TemporaryDirectory() as folder:
            path = Path(folder) / "test.db"
            db = sqlite3.connect(path)
            try:
                setup(db)
                insert_booking(db, first)
                db.commit()
                error = sqlite3.IntegrityError
                with self.assertRaises(error):
                    insert_booking(db, other)
                db.rollback()
            finally:
                db.close()
            db = sqlite3.connect(path)
            try:
                row = find_booking(db, "A1")
                expected = ("A1", "M", 4, 3,
                            0, "O'Neil", 66)
                self.assertEqual(row, expected)
                sql = "SELECT COUNT(*) FROM bookings"
                count = db.execute(sql).fetchone()[0]
                self.assertEqual(count, 1)
                self.assertIsNone(
                    find_booking(db, "Z9"))
            finally:
                db.close()

if __name__ == "__main__":
    unittest.main(argv=["test"], exit=False)
