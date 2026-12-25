# Hour 11 · Make the Numbers Reconcile

These are the teaching panels in reading order. Some intentionally fail. Use the assembled Python files for working versions.

## closing.py   /   append the starting totals

```text
seats = {"M": 0, "E": 0}
cash = {"M": 0, "E": 0}
accepted = {}
held = []
```

## closing.py   /   append the decision loop

```text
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
```

## closing.py   /   append the first display

```text
for show in ("M", "E"):
    print(show, seats[show], cash[show])
print("Accepted", list(accepted))
for key, reason in held:
    print(key, reason)
```

## Expected output

```text
M 8 72
E 8 73
Accepted ['A1', 'B1', 'A2']
A1 repeat
A1 conflict
B2 capacity
```

## Deliberate mistake   /   replacement condition

```text
    if show == "M" and key == "A1":
```

## Expected output   /   first two lines

```text
M 8 67
E 8 78
```

## Corrected replacement condition

```text
    if card["voucher"]:
```

## Excerpt   /   temporary change before counting

```text
cards[-1]["children"] = 2
```

## closing.py   /   complete final block

```text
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
```

## Expected output

```text
C1 number
C2 voucher
C3 count
Decisions 3 3 3
Rows 9 9
Balanced True
Guests 16
Dollars 145
```
