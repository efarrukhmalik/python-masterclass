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
def process(db, row):
    try:
        values = convert(row)
    except ValueError as problem:
        return str(problem)
    card = Booking(**values)
    return decide(db, card)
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
