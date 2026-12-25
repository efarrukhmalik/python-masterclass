# Hour 12 · Write a Report You Can Reopen

These are the teaching panels in reading order. Some intentionally fail. Use the assembled Python files for working versions.

## export_day.py   /   recovery starting values

```text
seats = {"M": 8, "E": 8}
cash = {"M": 72, "E": 73}
```

## Expected output   /   summary.csv

```text
show,seats,dollars
M,8,72
E,8,73
```

## Data excerpt   /   one show in JSON

```text
{"E": {"seats": 8, "dollars": 73}}
```

## export_day.py   /   append the report

```text
import csv
import json
from pathlib import Path

report = {}
for show in ("M", "E"):
    report[show] = {
        "seats": seats[show],
        "dollars": cash[show]
    }
```

## export_day.py   /   append the destinations

```text
folder = Path(__file__).parent / "run_01"
folder.mkdir()
table = folder / "summary.csv"
record = folder / "summary.json"
```

## export_day.py   /   append both writers

```text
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
```

## check_day.py   /   full first version

```text
import csv
import json
from pathlib import Path

folder = Path(__file__).parent / "run_01"
table = folder / "summary.csv"
record = folder / "summary.json"
with table.open(encoding="utf-8",
                newline="") as f:
    rows = list(csv.DictReader(f))
print(rows[0]["seats"])
print(rows[0]["seats"] == 8)
```

## Expected output

```text
8
False
```

## check_day.py   /   replace the inspection prints

```text
from_csv = {}
for row in rows:
    show = row["show"]
    if show in from_csv:
        raise ValueError("Repeated show")
    from_csv[show] = {
        "seats": int(row["seats"]),
        "dollars": int(row["dollars"])
    }
print(from_csv["M"]["seats"] == 8)
```

## Expected output

```text
True
```

## check_day.py   /   append the JSON reader

```text
with record.open(encoding="utf-8") as f:
    from_json = json.load(f)
```

## check_day.py   /   complete comparison block

```text
expected = {
    "M": {"seats": 8, "dollars": 72},
    "E": {"seats": 8, "dollars": 73}
}
for name, copy in [("CSV", from_csv),
                   ("JSON", from_json)]:
    total = copy["M"]["dollars"]
    total = total + copy["E"]["dollars"]
    print(name, copy == expected, total)
```

## Expected output

```text
CSV True 145
JSON True 145
```
