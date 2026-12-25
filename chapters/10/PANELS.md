# Hour 10 · Read a Real CSV File

These are the teaching panels in reading order. Some intentionally fail. Use the assembled Python files for working versions.

## sales.csv   /   complete UTF-8 data file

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

## make_sales.py   /   full file

```text
from pathlib import Path
text = """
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
""".strip()
path = Path(__file__).with_name("sales.csv")
with path.open("x", encoding="utf-8") as f:
    print(text, file=f)
```

## read_sales.py   /   full first version

```text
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
print(len(rows))
print(rows[0]["note"])
print(type(rows[0]["adults"]))
```

## Expected output

```text
9
Lee, Sam
<class 'str'>
```

## Expected output

```text
ValueError: Check the header
```

## Shell   /   two different questions

```text
print(bool("no"))
print("no" == "yes")
```

## Expected output

```text
True
False
```

## read_sales.py   /   append the row converter

```text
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
```

## Excerpt   /   one conversion attempt

```text
    try:
        card = convert(row)
    except ValueError as problem:
        rejected.append((row["id"], str(problem)))
        continue
```

## read_sales.py   /   complete final block

```text
cards = []
rejected = []
for row in rows:
    try:
        card = convert(row)
    except ValueError as problem:
        rejected.append((row["id"], str(problem)))
        continue
    cards.append(card)
print("Usable", len(cards))
print("Rejected", len(rejected))
for key, reason in rejected:
    print(key, reason)
```

## Expected output

```text
Usable 6
Rejected 3
C1 number
C2 voucher
C3 count
```
