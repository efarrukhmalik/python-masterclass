# Hour 18 · Keep the Last Seat Safe

These are the teaching panels in reading order. Some intentionally fail. Use the assembled Python files for working versions.

## service.py   /   first block, read totals

```text
from model import fits
from storage import find_booking, insert_booking

def totals(db, show):
    result = db.execute("""
        SELECT COALESCE(SUM(adults + children), 0),
               COALESCE(SUM(dollars), 0)
        FROM bookings WHERE show = ?
    """, (show,))
    return result.fetchone()
```

## service.py   /   append the decision

```text
def decide(db, card):
    old = find_booking(db, card.id)
    if old is not None:
        data = (card.id, card.show, card.adults,
                card.children, int(card.voucher),
                card.note)
        if old[:6] == data:
            return "repeat"
        return "conflict"
    taken, dollars = totals(db, card.show)
    if not fits(card, taken):
        return "capacity"
    insert_booking(db, card)
    return "accepted"
```

## service.py   /   append the single sale

```text
def book(db, card):
    db.execute("BEGIN IMMEDIATE")
    try:
        answer = decide(db, card)
        db.execute("COMMIT")
        return answer
    finally:
        if db.in_transaction:
            db.execute("ROLLBACK")
```

## last_seat.py   /   full file

```text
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
```

## Expected output

```text
A1 accepted
A2 accepted
A2 repeat
A3 capacity
(8, 72)
```

## Excerpt   /   insert before the totals print

```text
    changed = Booking("A2", "M", 0, 1, True)
    print(book(db, changed))
```

## Excerpt   /   controlled rollback after setup

```text
    from service import decide
    trial = Booking("T1", "M", 1, 0)
    db.execute("BEGIN IMMEDIATE")
    print(decide(db, trial))
    print("Pending", totals(db, "M"))
    db.execute("ROLLBACK")
    print("After", totals(db, "M"))
```

## Expected output   /   first three lines

```text
accepted
Pending (1, 12)
After (0, 0)
```

## rollback_trial.py   /   starting block

```text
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
```

## rollback_trial.py   /   append the first connection

```text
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
```

## rollback_trial.py   /   complete second connection

```text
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
```

## Expected output

```text
accepted
Trial accepted
practice stop
None
(7, 66)
accepted
(8, 72)
(0, 0)
```
