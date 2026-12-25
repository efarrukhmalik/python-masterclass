import csv
import json
from pathlib import Path

folder = Path(__file__).parent / "run_01"
table = folder / "summary.csv"
record = folder / "summary.json"
with table.open(encoding="utf-8",
                newline="") as f:
    rows = list(csv.DictReader(f))
from_csv = {}
for row in rows:
    show = row["show"]
    if show in from_csv:
        raise ValueError("Repeated show")
    from_csv[show] = {
        "seats": int(row["seats"]),
        "dollars": int(row["dollars"])
    }
with record.open(encoding="utf-8") as f:
    from_json = json.load(f)
expected = {
    "M": {"seats": 8, "dollars": 72},
    "E": {"seats": 8, "dollars": 73}
}
for name, copy in [("CSV", from_csv),
                   ("JSON", from_json)]:
    total = copy["M"]["dollars"]
    total = total + copy["E"]["dollars"]
    print(name, copy == expected, total)
