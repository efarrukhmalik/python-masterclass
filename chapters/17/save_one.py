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
