# Hour 13 · Split the Program into Modules

These are the teaching panels in reading order. Some intentionally fail. Use the assembled Python files for working versions.

## pricing.py   /   full first version

```text
def ticket_total(adults, children, voucher=False):
    total = adults * 12 + children * 6
    if voucher:
        total = total - 5
    return total

print("Price check", ticket_total(1, 0))
```

## Expected output

```text
Price check 12
```

## quote.py   /   full first version

```text
import pricing

print("Quote", pricing.ticket_total(2, 1))
```

## Expected output

```text
Price check 12
Quote 30
```

## checks.py   /   full file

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

## quote.py   /   full conversion trial

```text
import pricing
from checks import convert

row = {"id": "T1", "show": "M",
       "adults": "2", "children": "1",
       "voucher": "yes", "note": "Trial"}
card = convert(row)
print("Quote", pricing.ticket_total(
    card["adults"], card["children"],
    card["voucher"]))
```

## Expected output

```text
Price check 12
Quote 25
```

## Excerpt   /   identify the imported file

```text
print(pricing.__file__)
```

## pricing.py   /   replace the loose print

```text
if __name__ == "__main__":
    print("Price check", ticket_total(1, 0))
```

## preview.py   /   full file

```text
from reporting import report_lines

seats = {"E": 0, "M": 7}
cash = {"E": 0, "M": 66}
for line in report_lines(seats, cash):
    print(line)
```

## quote.py   /   append after defining main

```text
if __name__ == "__main__":
    main()
```

## import_check.py   /   full file

```text
import pricing
import checks
import reporting
import quote
print("Ready")
```

## Expected output

```text
Ready
```

## reporting.py   /   full answer

```text
def report_lines(seats, cash):
    lines = []
    for show in ("M", "E"):
        count = seats[show]
        amount = cash[show]
        line = f"{show} {count} seats ${amount}"
        lines.append(line)
    return lines
```

## Expected output

```text
M 7 seats $66
E 0 seats $0
```
