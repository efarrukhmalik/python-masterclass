# Hour 20 · Make Failures Understandable

These are the teaching panels in reading order. Some intentionally fail. Use the assembled Python files for working versions.

## intake.py   /   first block, file checks

```text
import csv
from checks import convert
from model import Booking
from service import decide, totals

class BadFile(ValueError):
    pass

def read_rows(path):
    fields = ["id", "show", "adults",
              "children", "voucher", "note"]
    with path.open(encoding="utf-8-sig",
                   newline="") as f:
        reader = csv.DictReader(f, strict=True)
        if reader.fieldnames != fields:
            raise BadFile("header")
        rows = list(reader)
    for row in rows:
        if None in row or None in row.values():
            raise BadFile("width")
    return rows
```

## intake.py   /   append one row decision

```text
def process(db, row):
    try:
        values = convert(row)
    except ValueError as problem:
        return str(problem)
    card = Booking(**values)
    return decide(db, card)
```

## intake.py   /   append the import transaction

```text
def load_day(db, path):
    rows = read_rows(path)
    lines = []
    db.execute("BEGIN IMMEDIATE")
    try:
        for i, row in enumerate(rows, 1):
            key = row["id"] or "?"
            why = process(db, row)
            lines.append(f"{i} {key} {why}")
        day = 0
        for show in ("M", "E"):
            n, cash = totals(db, show)
            lines.append(f"{show} {n} seats ${cash}")
            day += cash
        lines.append(f"Day ${day}")
        db.execute("COMMIT")
        return lines
    finally:
        if db.in_transaction:
            db.execute("ROLLBACK")
```

## probe.py   /   full file

```text
import csv
from pathlib import Path
from tempfile import TemporaryDirectory
from intake import read_rows

header = "id,show,adults,children,voucher,note"
with TemporaryDirectory() as folder:
    path = Path(folder) / "trial.csv"
    lines = [header, "A1,M,4,3,no,Early",
             'A2,M,0,1,no,"Late']
    text = "\n".join(lines)
    path.write_text(text, encoding="utf-8")
    try:
        read_rows(path)
    except csv.Error:
        print("Check the CSV quotes.")
```

## Expected output

```text
Check the CSV quotes.
```

## messages.py   /   full file

```text
import csv
import logging
from intake import BadFile, load_day

log = logging.getLogger("lantern")

def attempt(db, path):
    try:
        return load_day(db, path)
    except FileNotFoundError:
        reason = "missing"
        action = "Check the input filename."
    except PermissionError:
        reason = "permission"
        action = "Choose a readable file."
    except UnicodeDecodeError:
        reason = "encoding"
        action = "Export a UTF-8 copy."
    except csv.Error:
        reason = "quoting"
        action = "Check the CSV quotes."
    except BadFile as problem:
        reason = str(problem)
        action = "Check the six columns."
    log.warning("input %s", reason)
    print(action)
    return None
```

## recover.py   /   first block, temporary workspace

```text
import logging
import sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory
from storage import setup
from messages import attempt
from service import totals

header = "id,show,adults,children,voucher,note"
first = "A1,M,4,3,no,Early"
with TemporaryDirectory() as folder:
    home = Path(folder)
    log = home / "practice.log"
    logging.basicConfig(filename=log,
                        format="%(message)s",
                        force=True)
    bad = home / "broken.csv"
    good = home / "corrected.csv"
    text = [header, first, 'A2,M,0,1,no,"Orchid']
    bad.write_text("\n".join(text), encoding="utf-8")
    db = sqlite3.connect(home / "trial.db",
                         isolation_level=None)
```

## recover.py   /   complete second block

```text
    try:
        setup(db)
        attempt(db, bad)
        print("Before", totals(db, "M"))
        entry = log.read_text(encoding="utf-8")
        print(entry.strip())
        print("Orchid" in entry)
        text[-1] += '"'
        good.write_text("\n".join(text),
                        encoding="utf-8")
        result = attempt(db, good)
        if result is not None:
            for line in result:
                print(line)
    finally:
        db.close()
        logging.shutdown()
```

## Expected output

```text
Check the CSV quotes.
Before (0, 0)
input quoting
False
1 A1 accepted
2 A2 accepted
M 8 seats $72
E 0 seats $0
Day $72
```
