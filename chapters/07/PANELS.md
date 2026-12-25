# Hour 07 · Recover from Bad Input

These are the teaching panels in reading order. Some intentionally fail. Use the assembled Python files for working versions.

## Shell   /   conversion experiment

```text
print(int("04"))
print(int("-1"))
print(int("four"))
```

## one_count.py   /   full file

```text
text = input("Adults? ")
try:
    count = int(text)
except ValueError:
    print("Please use whole numbers.")
else:
    print("You entered", count)
```

## Expected output

```text
Adults? four
Please use whole numbers.
```

## ask_count.py   /   full file

```text
def ask_count(prompt):
    while True:
        text = input(prompt).strip()
        if text.lower() == "q":
            return None
        if text == "":
            print("Enter a count.")
            continue
        try:
            count = int(text)
        except ValueError:
            print("Use a whole number.")
            continue
        if count < 0:
            print("Use zero or more.")
            continue
        return count

adults = ask_count("Adults? ")
print("Result", adults)
```

## Expected output

```text
Adults? 
Enter a count.
Adults? four
Use a whole number.
Adults? -1
Use zero or more.
Adults? 4
Result 4
```

## Deliberate mistake   /   replace the caller

```text
adults = ask_count("Adults? ")
if adults:
    children = ask_count("Children? ")
    print("Children entered", children)
else:
    print("Desk closed")
```

## Expected output

```text
Adults? 0
Desk closed
```

## two_counts.py   /   corrected caller

```text
adults = ask_count("Adults? ")
if adults is None:
    print("Desk closed")
else:
    children = ask_count("Children? ")
    if children is None:
        print("Desk closed")
    else:
        print("Guests", adults + children)
```

## Expected output

```text
Adults? 4
Children? three
Use a whole number.
Children? 3
Guests 7
```

## console_desk.py   /   append below ask_count

```text
def ticket_total(adults, children, voucher=False):
    total = adults * 12 + children * 6
    if voucher:
        total = total - 5
    return total
```

## Excerpt   /   add above the desk loop

```text
def ask_voucher():
    while True:
        text = input("Voucher? ").strip().lower()
        if text in ("y", "n", "q"):
            return text
        print("Enter y, n or q.")
```

## console_desk.py   /   complete caller

```text
while True:
    adults = ask_count("Adults? ")
    if adults is None:
        break
    children = ask_count("Children? ")
    if children is None:
        break
    guests = adults + children
    if guests == 0 or guests > 8:
        print("Choose 1 to 8 guests.")
        continue
    reply = ask_voucher()
    if reply == "q":
        break
    due = ticket_total(adults, children, reply == "y")
    print("Due", due)
print("Desk closed")
```

## Expected output

```text
Adults? 0
Children? 2
Voucher? n
Due 12
Adults? 5
Children? 3
Voucher? y
Due 73
Adults? q
Desk closed
```
