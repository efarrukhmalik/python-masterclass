# Hour 17 · Store Bookings in SQLite

These are the teaching panels in reading order. Some intentionally fail. Use the assembled Python files for working versions.

## storage.py   /   first block, table definition

```text
from model import price

def setup(db):
    db.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            id TEXT PRIMARY KEY NOT NULL,
            show TEXT NOT NULL,
            adults INTEGER NOT NULL,
            children INTEGER NOT NULL,
            voucher INTEGER NOT NULL
                CHECK (voucher IN (0, 1)),
            note TEXT NOT NULL,
            dollars INTEGER NOT NULL
        )
    """)
```

## storage.py   /   append the insert function

```text
def insert_booking(db, card):
    values = (card.id, card.show, card.adults,
              card.children, int(card.voucher),
              card.note, price(card))
    db.execute("""
        INSERT INTO bookings
        (id, show, adults, children,
         voucher, note, dollars)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, values)
```

## save_one.py   /   full file

```text
import sqlite3
from pathlib import Path
from model import Booking
from storage import setup, insert_booking

home = Path(__file__).parent / "practice_01"
home.mkdir()
path = home / "hall.db"
card = Booking("A1", "M", 4, 3,
               note="Lee, Sam")
db = sqlite3.connect(path)
try:
    setup(db)
    db.commit()
    insert_booking(db, card)
    db.commit()
finally:
    db.close()
print("Saved", card.id)
```

## Expected output

```text
Saved A1
```

## read_one.py   /   full first version

```text
import sqlite3
from pathlib import Path

home = Path(__file__).parent / "practice_01"
path = home / "hall.db"
if not path.is_file():
    raise FileNotFoundError(path)
db = sqlite3.connect(path)
try:
    result = db.execute("""
        SELECT id, show, adults, children,
               voucher, note, dollars
        FROM bookings ORDER BY id
    """)
    print(result.fetchall())
finally:
    db.close()
```

## Expected output

```text
[('A1', 'M', 4, 3, 0, 'Lee, Sam', 66)]
```

## read_one.py   /   replacement inside try

```text
    print(find_booking(db, "A1"))
    print(find_booking(db, "Z9"))
```

## test_storage.py   /   first block

```text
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
```

## test_storage.py   /   continue inside with, then run

```text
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
```

## storage.py   /   complete lookup function

```text
def find_booking(db, key):
    result = db.execute("""
        SELECT id, show, adults, children,
               voucher, note, dollars
        FROM bookings WHERE id = ?
    """, (key,))
    return result.fetchone()
```

## Expected output

```text
('A1', 'M', 4, 3, 0, 'Lee, Sam', 66)
None
```
