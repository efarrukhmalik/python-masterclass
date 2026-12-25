import sqlite3
from model import Booking
from storage import setup
from service import book, totals

db = sqlite3.connect(":memory:",
                     isolation_level=None)
try:
    setup(db)
    first = Booking("A1", "M", 4, 3)
    last = Booking("A2", "M", 0, 1)
    extra = Booking("A3", "M", 0, 1)
    for card in (first, last, last, extra):
        print(card.id, book(db, card))
    print(totals(db, "M"))
finally:
    db.close()
