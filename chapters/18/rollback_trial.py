import sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory
from model import Booking
from storage import setup, find_booking
from service import book, decide, totals

def interrupted(db):
    db.execute("BEGIN IMMEDIATE")
    try:
        card = Booking("T1", "M", 0, 1)
        print("Trial", decide(db, card))
        raise RuntimeError("practice stop")
    finally:
        if db.in_transaction:
            db.execute("ROLLBACK")
with TemporaryDirectory() as folder:
    path = Path(folder) / "trial.db"
    db = sqlite3.connect(path, isolation_level=None)
    try:
        setup(db)
        first = Booking("A1", "M", 4, 3)
        print(book(db, first))
        interrupted(db)
    except RuntimeError as problem:
        print(problem)
    finally:
        db.close()
    db = sqlite3.connect(path, isolation_level=None)
    try:
        print(find_booking(db, "T1"))
        print(totals(db, "M"))
        child = Booking("A2", "M", 0, 1)
        print(book(db, child))
        print(totals(db, "M"))
        print(totals(db, "E"))
    finally:
        db.close()
