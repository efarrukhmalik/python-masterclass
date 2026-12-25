# Hour 01 · Print Your First Receipt

These are the teaching panels in reading order. Some intentionally fail. Use the assembled Python files for working versions.

## Shell   /   compare the two lines

```text
print("4 * 12")
print(4 * 12)
```

## receipt.py   /   first version

```text
print("Lantern Hall")
print("Adults", 4 * 12)
print("Children", 3 * 6)
print("Total dollars", 4 * 12 + 3 * 6)
print("Thank you!")
```

## Expected output

```text
Lantern Hall
Adults 48
Children 18
Total dollars 66
Thank you!
```

## Deliberate mistake   /   line 4

```text
print("Total dollars", "4 * 12 + 3 * 6")
```

## What the cashier sees

```text
Total dollars 4 * 12 + 3 * 6
```

## Corrected line 4

```text
print("Total dollars", 4 * 12 + 3 * 6)
```

## evening.py   /   one working answer

```text
print("Lantern Hall Evening")
print("Adults", 5 * 12)
print("Children", 3 * 6)
print("Group voucher", 5)
print("Total dollars", 5 * 12 + 3 * 6 - 5)
print("Thank you!")
```
