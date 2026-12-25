# Hour 09 · Find a Booking Fast

These are the teaching panels in reading order. Some intentionally fail. Use the assembled Python files for working versions.

## Shell   /   membership in a set

```text
known = {"A1", "B1", "A1"}
print(len(known))
print("A1" in known)
print("A2" in known)
```

## Expected output

```text
2
True
False
```

## Shell   /   membership in a dictionary

```text
shows = {"A1": "M", "B1": "E"}
print("A1" in shows)
print("M" in shows)
print(shows["A1"])
```

## Expected output

```text
True
False
M
```

## lookup.py   /   full file

```text
bookings = [
    {"id": "A1", "show": "M", "adults": 4,
     "children": 3, "voucher": False},
    {"id": "B1", "show": "E", "adults": 5,
     "children": 3, "voucher": True},
    {"id": "A2", "show": "M", "adults": 0,
     "children": 1, "voucher": False},
]
by_id = {}
for card in bookings:
    key = card["id"]
    by_id[key] = card
print(by_id["A1"]["adults"])
```

## Expected output

```text
4
```

## Replacement block   /   look up an unknown ID

```text
wanted = "Z9"
if wanted in by_id:
    print(by_id[wanted]["show"])
else:
    print("Unknown booking", wanted)
```

## Expected output

```text
Unknown booking Z9
```

## Excerpt   /   add two arrivals before indexing

```text
again = bookings[0].copy()
changed = bookings[0].copy()
changed["adults"] = 3
bookings.append(again)
bookings.append(changed)
```

## Excerpt   /   inspect the original and the index

```text
print("Arrivals", len(bookings))
print("Keys", len(by_id))
print("Original", bookings[0]["adults"])
print("Indexed", by_id["A1"]["adults"])
```

## Expected output

```text
Arrivals 5
Keys 3
Original 4
Indexed 3
```

## Replacement block   /   guard the assignment

```text
    if key not in by_id:
        by_id[key] = card
```

## Expected output

```text
Arrivals 5
Keys 3
Original 4
Indexed 4
```

## Excerpt   /   compare the two later arrivals

```text
print(again == by_id["A1"])
print(changed == by_id["A1"])
```

## Expected output

```text
True
False
```

## Replacement line   /   voucher experiment

```text
changed["voucher"] = True
```

## audit_ids.py   /   complete index and report

```text
by_id = {}
for card in bookings:
    key = card["id"]
    if key not in by_id:
        by_id[key] = card
        print("Accepted", key)
    elif card == by_id[key]:
        print("Repeat", key)
    else:
        print("Conflict", key)
print("A1 adults", by_id["A1"]["adults"])
```

## Expected output

```text
Accepted A1
Accepted B1
Accepted A2
Repeat A1
Conflict A1
A1 adults 4
```
