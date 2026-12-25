# Hour 03 · Ask the Person at the Desk

These are the teaching panels in reading order. Some intentionally fail. Use the assembled Python files for working versions.

## Shell   /   ask once

```text
reply = input("Adults? ")
```

## Shell   /   inspect the reply

```text
print(reply)
print(reply * 2)
print(int(reply) * 2)
```

## Expected output

```text
4
44
8
```

## Shell   /   compare both values

```text
count = int(reply)
print(reply + reply)
print(count + count)
```

## Expected output

```text
44
8
```

## desk.py   /   full file

```text
adult_text = input("Adults? ")
child_text = input("Children? ")
adults = int(adult_text)
children = int(child_text)
guests = adults + children
total = adults * 12 + children * 6
print("Guests", guests)
print("Ticket dollars", total)
```

## Expected output

```text
Adults? 4
Children? 3
Guests 7
Ticket dollars 66
```

## Expected output

```text
Adults? 5
Children? 3
Guests 8
Ticket dollars 78
```

## Excerpt   /   temporary inspection line

```text
print(type(adult_text), type(adults))
```

## Expected output

```text
<class 'str'> <class 'int'>
```

## Deliberate mistake   /   replacement line

```text
guests = adult_text + child_text
```

## Expected output

```text
Adults? 4
Children? 3
Guests 43
Ticket dollars 66
```

## Corrected replacement line

```text
guests = adults + children
```

## Shell   /   format a sample price

```text
price = 12
print(f"One adult pays ${price}.")
```

## Expected output

```text
One adult pays $12.
```

## desk_line.py   /   full answer

```text
adult_text = input("Adults? ")
child_text = input("Children? ")
adults = int(adult_text)
children = int(child_text)
guests = adults + children
total = adults * 12 + children * 6
print(f"Lantern Hall  Guests {guests}  ${total}")
print(f"Adults {adults}   Children {children}")
```

## Expected output

```text
Adults? 5
Children? 3
Lantern Hall  Guests 8  $78
Adults 5   Children 3
```
