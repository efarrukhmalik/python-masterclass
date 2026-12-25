# Hour 08 · Organize a Performance

These are the teaching panels in reading order. Some intentionally fail. Use the assembled Python files for working versions.

## card.py   /   full file

```text
card = {"id": "A1", "show": "M",
        "adults": 4, "children": 3,
        "voucher": False}
print(card["id"])
print(card["adults"] + card["children"])
```

## Expected output

```text
A1
7
```

## bookings.py   /   full file

```text
bookings = [
    {"id": "A1", "show": "M",
     "adults": 4, "children": 3,
     "voucher": False},
    {"id": "B1", "show": "E",
     "adults": 5, "children": 3,
     "voucher": True},
]
for card in bookings:
    size = card["adults"] + card["children"]
    print(card["show"], card["id"], size)
```

## Expected output

```text
M A1 7
E B1 8
```

## Excerpt   /   append after the loop

```text
print("Cards", len(bookings))
print("First", bookings[0]["id"])
```

## Deliberate mistake   /   replacement line

```text
    size = card["adult"] + card["children"]
```

## Expected output

```text
KeyError: 'adult'
```

## Corrected replacement line

```text
    size = card["adults"] + card["children"]
```

## Excerpt   /   reverse before visiting

```text
bookings.reverse()
```

## Expected output

```text
E B1 8
M A1 7
Cards 2
First B1
```

## Excerpt   /   third item in bookings

```text
    {"id": "A2", "show": "M",
     "adults": 0, "children": 1,
     "voucher": False},
```

## door.py   /   complete replacement after the list

```text
wanted = "M"
seats = 0
for card in bookings:
    if card["show"] == wanted:
        size = card["adults"] + card["children"]
        print(card["id"], size)
        seats = seats + size
print("Seats", seats)
```

## Expected output

```text
A1 7
A2 1
Seats 8
```
