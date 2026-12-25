import csv
from pathlib import Path

path = Path(__file__).with_name("sales.csv")
fields = ["id", "show", "adults",
          "children", "voucher", "note"]
with path.open(encoding="utf-8-sig",
               newline="") as f:
    reader = csv.DictReader(f)
    if reader.fieldnames != fields:
        raise ValueError("Check the header")
    rows = list(reader)
def convert(row):
    if None in row or None in row.values():
        raise ValueError("width")
    key = row["id"].strip()
    show = row["show"].strip()
    if not key or show not in ("M", "E"):
        raise ValueError("identity")
    try:
        a = int(row["adults"])
        c = int(row["children"])
    except ValueError:
        raise ValueError("number") from None
    if a < 0 or c < 0 or a + c == 0:
        raise ValueError("count")
    flag = row["voucher"].strip().lower()
    if flag not in ("yes", "no"):
        raise ValueError("voucher")
    return {"id": key, "show": show,
            "adults": a, "children": c,
            "voucher": flag == "yes",
            "note": row["note"]}
cards = []
rejected = []
for row in rows:
    try:
        card = convert(row)
    except ValueError as problem:
        rejected.append((row["id"], str(problem)))
        continue
    cards.append(card)
seats = {"M": 0, "E": 0}
cash = {"M": 0, "E": 0}
accepted = {}
held = []
for card in cards:
    key = card["id"]
    show = card["show"]
    if key in accepted:
        if card == accepted[key]:
            reason = "repeat"
        else:
            reason = "conflict"
        held.append((key, reason))
        continue
    a = card["adults"]
    c = card["children"]
    size = a + c
    if seats[show] + size > 8:
        held.append((key, "capacity"))
        continue
    amount = a * 12 + c * 6
    if card["voucher"]:
        amount = amount - 5
    accepted[key] = card
    seats[show] = seats[show] + size
    cash[show] = cash[show] + amount
for show in ("M", "E"):
    print(show, seats[show], cash[show])
print("Accepted", list(accepted))
for key, reason in held:
    print(key, reason)
for key, reason in rejected:
    print(key, reason)
sold = len(accepted)
waiting = len(held)
bad = len(rejected)
accounted = sold + waiting + bad
print("Decisions", sold, waiting, bad)
print("Rows", accounted, len(rows))
print("Balanced", accounted == len(rows))
print("Guests", seats["M"] + seats["E"])
print("Dollars", cash["M"] + cash["E"])
import csv
import json
from pathlib import Path

report = {}
for show in ("M", "E"):
    report[show] = {
        "seats": seats[show],
        "dollars": cash[show]
    }
folder = Path(__file__).parent / "run_01"
folder.mkdir()
table = folder / "summary.csv"
record = folder / "summary.json"
with table.open("x", encoding="utf-8",
                newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["show", "seats", "dollars"])
    for show, row in report.items():
        writer.writerow([show, row["seats"],
                         row["dollars"]])

with record.open("x", encoding="utf-8") as f:
    json.dump(report, f, indent=2)
print(folder.name)
