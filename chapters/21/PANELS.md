# Hour 21 · Run Lantern Hall

These are the teaching panels in reading order. Some intentionally fail. Use the assembled Python files for working versions.

## Windows PowerShell   /   application tests

```text
python -m unittest test_model test_storage
```

## macOS Terminal   /   application tests

```text
python3 -m unittest test_model test_storage
```

## replay.py   /   first block, prepare a fresh run

```text
import logging
import sqlite3
from pathlib import Path
from storage import setup
from messages import attempt

def main():
    home = Path(__file__).parent
    source = home / "sales.csv"
    ref = home / "expected.txt"
    text = ref.read_text(encoding="utf-8-sig")
    expected = text.splitlines()
    folder = home / "history_01"
    folder.mkdir()
    logging.basicConfig(
        filename=folder / "desk.log",
        format="%(levelname)s %(message)s")
    path = folder / "hall.db"
    db = sqlite3.connect(path, isolation_level=None)
```

## replay.py   /   second block, run and compare

```text
    try:
        setup(db)
        actual = attempt(db, source)
    finally:
        db.close()
    if actual is None:
        return 1
    output = folder / "decisions.txt"
    with output.open("x", encoding="utf-8") as f:
        for line in actual:
            print(line)
            print(line, file=f)
    match = actual == expected
    print("Matches", match)
    return 0 if match else 1

if __name__ == "__main__":
    raise SystemExit(main())
```

## Windows PowerShell   /   historical run

```text
python replay.py
```

## macOS Terminal   /   historical run

```text
python3 replay.py
```

## Expected output

```text
1 A1 accepted
2 B1 accepted
3 A1 repeat
4 A1 conflict
5 B2 capacity
6 A2 accepted
7 C1 number
8 C2 voucher
9 C3 count
M 8 seats $72
E 8 seats $73
Day $145
Matches True
```

## Windows PowerShell   /   reopen history

```text
python desk.py --db history_01/hall.db list
python desk.py --db history_01/hall.db report
```

## macOS Terminal   /   reopen history

```text
python3 desk.py --db history_01/hall.db list
python3 desk.py --db history_01/hall.db report
```

## Expected output

```text
A1 M 7
A2 M 1
B1 E 8
M 8 seats $72
E 8 seats $73
Day $145
```

## compare_copy.py   /   full file

```text
from pathlib import Path

home = Path(__file__).parent
path = home / "history_01" / "decisions.txt"
lines = path.read_text(encoding="utf-8").splitlines()
trial = lines.copy()
trial[9] = "M 8 seats $67"
trial[10] = "E 8 seats $78"
print("Same last line", trial[-1] == lines[-1])
for i, line in enumerate(trial):
    if line != lines[i]:
        print(i + 1, lines[i], "became", line)
```

## Expected output

```text
Same last line True
10 M 8 seats $72 became M 8 seats $67
11 E 8 seats $73 became E 8 seats $78
```

## Windows PowerShell   /   open the demo desk

```text
python desk.py --db demo.db init
python desk.py --db demo.db book D1 M 4 3
```

## macOS Terminal   /   open the demo desk

```text
python3 desk.py --db demo.db init
python3 desk.py --db demo.db book D1 M 4 3
```

## audit.py   /   full independent check

```text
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
```

## Expected output

```text
Bookings 3
Guests 16
Dollars 145
```

## Windows PowerShell   /   complete the demonstration

```text
python desk.py --db demo.db book D2 M 0 1
python desk.py --db demo.db book D2 M 0 1
python desk.py --db demo.db book D3 M 0 1
python desk.py --db demo.db list
python desk.py --db demo.db report
python audit.py
```

## Expected output

```text
D2 accepted
D2 repeat
D3 capacity
D1 M 7
D2 M 1
M 8 seats $72
E 0 seats $0
Day $72
Bookings 3
Guests 16
Dollars 145
```
