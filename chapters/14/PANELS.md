# Hour 14 · Build the Closing Report

These are the teaching panels in reading order. Some intentionally fail. Use the assembled Python files for working versions.

## sales.csv   /   complete reference fixture

```text
id,show,adults,children,voucher,note
A1,M,4,3,no,"Lee, Sam"
B1,E,5,3,yes,Balcony
A1,M,4,3,no,"Lee, Sam"
A1,M,4,3,yes,"Lee, Sam"
B2,E,1,0,no,Late
A2,M,0,1,no,Café
C1,M,two,0,no,Call
C2,E,1,0,maybe,Check
C3,M,0,0,no,Blank
```

## close_day.py   /   first block, imports and decision

```text
import csv
from pathlib import Path
from checks import convert
from pricing import ticket_total
from reporting import report_lines

def decide(row, accepted, seats, cash):
    try:
        card = convert(row)
    except ValueError as problem:
        return str(problem)
    key = card["id"]
    if key in accepted:
        if accepted[key] == card:
            return "repeat"
        return "conflict"
    show = card["show"]
    a = card["adults"]
    c = card["children"]
    if seats[show] + a + c > 8:
        return "capacity"
    due = ticket_total(a, c, card["voucher"])
    accepted[key] = card
    seats[show] += a + c
    cash[show] += due
    return "accepted"
```

## close_day.py   /   second block, complete caller

```text
def close(path):
    accepted = {}
    seats = {"M": 0, "E": 0}
    cash = {"M": 0, "E": 0}
    lines = []
    fields = ["id", "show", "adults",
              "children", "voucher", "note"]
    with path.open(encoding="utf-8-sig",
                   newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != fields:
            raise ValueError("Check the header")
        for i, row in enumerate(reader, 1):
            key = row["id"] or "?"
            why = decide(row, accepted, seats, cash)
            lines.append(f"{i} {key} {why}")
    lines.extend(report_lines(seats, cash))
    total = cash["M"] + cash["E"]
    lines.append(f"Day ${total}")
    return lines

if __name__ == "__main__":
    path = Path(__file__).with_name("sales.csv")
    for line in close(path):
        print(line)
```

## Expected output   /   changed decisions in late_check.py

```text
3 A1 capacity
4 A1 capacity
```

## expected.txt   /   frozen reference report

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
```

## verify_day.py   /   full answer

```text
from pathlib import Path
from close_day import close

home = Path(__file__).parent
source = home / "sales.csv"
reference = home / "expected.txt"
text = reference.read_text(encoding="utf-8")
expected = text.splitlines()
actual = close(source)
print("Matches", actual == expected)
```

## Expected output

```text
Matches True
```
