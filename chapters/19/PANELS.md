# Hour 19 · Build a Command-Line Interface

These are the teaching panels in reading order. Some intentionally fail. Use the assembled Python files for working versions.

## Windows PowerShell   /   check the workspace

```text
Get-Location
python --version
Get-ChildItem
```

## macOS Terminal   /   check the workspace

```text
pwd
python3 --version
ls
```

## Windows PowerShell   /   command preview

```text
python desk.py book A1 M 4 3
```

## desk.py   /   first block, define the commands

```text
import argparse
import sqlite3
from pathlib import Path
from model import Booking
from storage import setup
from service import book, totals

def parser():
    p = argparse.ArgumentParser(
        description="Lantern Hall practice desk")
    p.add_argument("--db", type=Path,
                   default=Path("desk.db"))
    jobs = p.add_subparsers(dest="job",
                            required=True)
    jobs.add_parser("init", help="start a desk")
    jobs.add_parser("list", help="show bookings")
    jobs.add_parser("report", help="show totals")
    sale = jobs.add_parser("book", help="add group")
    sale.add_argument("id")
    sale.add_argument("show", choices=["M", "E"])
    sale.add_argument("adults", type=int)
    sale.add_argument("children", type=int)
    sale.add_argument("--voucher",
                      action="store_true")
    return p
```

## desk.py   /   append the report and actions

```text
def report(db):
    day = 0
    for show in ("M", "E"):
        count, cash = totals(db, show)
        print(f"{show} {count} seats ${cash}")
        day += cash
    print(f"Day ${day}")

def act(db, args):
    if args.job == "init":
        setup(db)
        print("Desk ready")
    elif args.job == "list":
        sql = """SELECT id, show, adults + children
                 FROM bookings ORDER BY id"""
        for key, show, size in db.execute(sql):
            print(key, show, size)
    elif args.job == "report":
        report(db)
    else:
        card = Booking(args.id, args.show,
                       args.adults, args.children,
                       args.voucher)
        answer = book(db, card)
        print(card.id, answer)
        if answer in ("capacity", "conflict"):
            return 1
    return 0
```

## desk.py   /   append the complete caller

```text
def main():
    p = parser()
    args = p.parse_args()
    path = args.db.resolve()
    if args.job == "init":
        if path.exists():
            p.error("Choose a new database name.")
        path.touch(exist_ok=False)
    if not path.is_file():
        p.error("Check --db or run init first.")
    uri = path.as_uri() + "?mode=rw"
    db = sqlite3.connect(uri, uri=True,
                         isolation_level=None)
    try:
        return act(db, args)
    except ValueError as problem:
        p.error(f"Check booking field: {problem}")
    finally:
        db.close()

if __name__ == "__main__":
    raise SystemExit(main())
```

## Windows PowerShell   /   first run

```text
python desk.py --help
python desk.py book --help
python desk.py init
python desk.py book A1 M 4 3
python desk.py list
python desk.py report
```

## macOS Terminal   /   first run

```text
python3 desk.py --help
python3 desk.py book --help
python3 desk.py init
python3 desk.py book A1 M 4 3
python3 desk.py list
python3 desk.py report
```

## Expected output   /   after the two help screens

```text
Desk ready
A1 accepted
A1 M 7
M 7 seats $66
E 0 seats $0
Day $66
```

## Windows PowerShell   /   deliberate mistakes

```text
python desk.py book T1 X 2 1
python desk.py book T1 M two 1
python desk.py book T1 M -2 1
```

## macOS Terminal   /   deliberate mistakes

```text
python3 desk.py book T1 X 2 1
python3 desk.py book T1 M two 1
python3 desk.py book T1 M -2 1
```

## Windows PowerShell   /   read exit status

```text
$LASTEXITCODE
```

## macOS Terminal   /   read exit status

```text
echo $?
```

## Windows PowerShell   /   separate rehearsal

```text
python desk.py --db "May Show.db" init
python desk.py --db "May Show.db" book R1 E 1 0
python desk.py --db "May Show.db" report
```

## macOS Terminal   /   separate rehearsal

```text
python3 desk.py --db "May Show.db" init
python3 desk.py --db "May Show.db" book R1 E 1 0
python3 desk.py --db "May Show.db" report
```

## Expected output   /   rehearsal report

```text
M 0 seats $0
E 1 seats $12
Day $12
```

## Windows PowerShell   /   challenge sequence

```text
python desk.py book A2 M 0 1
python desk.py book A2 M 0 1
python desk.py book A3 M 0 1
python desk.py book B1 E 5 3 --voucher
python desk.py book B1 E 5 3
python desk.py list
python desk.py report
```

## Expected output

```text
A2 accepted
A2 repeat
A3 capacity
B1 accepted
B1 conflict
A1 M 7
A2 M 1
B1 E 8
M 8 seats $72
E 8 seats $73
Day $145
```
