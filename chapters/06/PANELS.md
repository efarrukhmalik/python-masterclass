# Hour 06 · Give One Job to a Function

These are the teaching panels in reading order. Some intentionally fail. Use the assembled Python files for working versions.

## first_price.py   /   full file

```text
def ticket_total(adults, children):
    return adults * 12 + children * 6

amount = ticket_total(4, 3)
print("Collect", amount)
```

## Expected output

```text
Collect 66
```

## Replacement line   /   reversed counts

```text
amount = ticket_total(3, 4)
```

## Expected output

```text
Collect 60
```

## prices.py   /   full file

```text
def ticket_total(adults, children, voucher=False):
    total = adults * 12 + children * 6
    if voucher:
        total = total - 5
    return total

matinee = ticket_total(4, 3)
evening = ticket_total(5, 3, voucher=True)
print("Matinee", matinee)
print("Evening", evening)
```

## Expected output

```text
Matinee 66
Evening 73
```

## Replacement line   /   named arguments

```text
matinee = ticket_total(children=3, adults=4)
```

## Deliberate mistake   /   replacement line

```text
    print(total)
```

## Expected output

```text
66
73
Matinee None
Evening None
```

## Excerpt   /   deliberate addition test

```text
print("Day", matinee + evening)
```

## Corrected replacement line

```text
    return total
```

## Expected output

```text
Matinee 66
Evening 73
Day 139
```

## Excerpt   /   check a fresh call

```text
print(ticket_total(5, 3))
```

## Expected output

```text
78
```

## quotes.py   /   full answer

```text
def ticket_total(adults, children, voucher=False):
    total = adults * 12 + children * 6
    if voucher:
        total = total - 5
    return total

matinee = ticket_total(4, 3)
regular = ticket_total(5, 3)
paid = ticket_total(5, 3, voucher=True)
print("Discount", regular - paid)
print("Cash", matinee + paid)
```

## Expected output

```text
Discount 5
Cash 139
```
