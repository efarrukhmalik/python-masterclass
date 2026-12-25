# Hour 04 · Decide Who Fits

These are the teaching panels in reading order. Some intentionally fail. Use the assembled Python files for working versions.

## Shell   /   compare three groups

```text
limit = 8
print(7 <= limit)
print(8 <= limit)
print(9 <= limit)
```

## Expected output

```text
True
True
False
```

## Shell   /   continue with limit set to 8

```text
guests = 8
print(guests < limit)
print(guests == limit)
print(guests > limit)
```

## Expected output

```text
False
True
False
```

## seats.py   /   full file

```text
limit = 8
adults = int(input("Adults? "))
children = int(input("Children? "))
guests = adults + children

if guests < limit:
    print("Fits with room left")
elif guests == limit:
    print("Exact fit")
else:
    print("Too many guests")
```

## Expected output

```text
Adults? 4
Children? 3
Fits with room left
```

## Expected output

```text
Adults? 5
Children? 3
Exact fit
```

## Expected output

```text
Adults? 6
Children? 3
Too many guests
```

## Deliberate mistake   /   replacement block

```text
if guests < limit:
    print("Admit")
else:
    print("Decline")
```

## gate.py   /   corrected comparison

```text
if guests <= limit:
```

## Shell   /   test each category

```text
adults = -1
children = 3
print(adults < 0 or children < 0)
```

## Expected output

```text
True
```

## checked_seats.py   /   full answer

```text
limit = 8
adults = int(input("Adults? "))
children = int(input("Children? "))
guests = adults + children
if adults < 0 or children < 0:
    print("Invalid count")
elif guests == 0:
    print("Empty group")
elif guests > limit:
    print("Too many guests")
else:
    print("Admit", guests)
    total = adults * 12 + children * 6
    print("Ticket dollars", total)
```

## Expected output

```text
Adults? 5
Children? 3
Admit 8
Ticket dollars 78
```
