import sqlite3
from pathlib import Path

home = Path(__file__).resolve().parent
path = home / "history_01" / "hall.db"
uri = path.as_uri() + "?mode=ro"
db = sqlite3.connect(uri, uri=True)
try:
    rows = db.execute("""
        SELECT id, show, adults + children, dollars
        FROM bookings ORDER BY id
    """).fetchall()
finally:
    db.close()
expected = [("A1", "M", 7, 66),
            ("A2", "M", 1, 6),
            ("B1", "E", 8, 73)]
if rows != expected:
    raise ValueError("Review the saved bookings")
print("Bookings", len(rows))
print("Guests", sum(r[2] for r in rows))
print("Dollars", sum(r[3] for r in rows))
