# Hour 02 · Give Your Numbers Names

These are the teaching panels in reading order. Some intentionally fail. Use the assembled Python files for working versions.

## Shell   /   assign and inspect

```text
adults = 4
adult_price = 12
print(adults * adult_price)
```

## Expected output

```text
48
```

## Shell   /   continue in the same session

```text
adult_sales = adults * adult_price
adults = 5
print(adults, adult_sales)
```

## Expected output

```text
5 48
```

## Shell   /   calculate again

```text
adult_sales = adults * adult_price
print(adult_sales)
```

## Expected output

```text
60
```

## named.py   /   full file

```text
adults = 4
children = 3
adult_price = 12
child_price = 6

adult_sales = adults * adult_price
child_sales = children * child_price
total = adult_sales + child_sales

print("Lantern Hall Matinee")
print("Adults", adult_sales)
print("Children", child_sales)
print("Total dollars", total)
```

## Expected output

```text
Lantern Hall Matinee
Adults 48
Children 18
Total dollars 66
```

## Replacement line   /   temporary price

```text
child_price = 7
```

## Expected output

```text
Lantern Hall Matinee
Adults 48
Children 21
Total dollars 69
```

## Deliberate mistake   /   insert before printing

```text
adults = 5
adult_sales = adults * adult_price
```

## Expected output

```text
Lantern Hall Matinee
Adults 60
Children 18
Total dollars 66
```

## Expected output

```text
Lantern Hall Matinee
Adults 60
Children 18
Total dollars 78
```

## Shell   /   deliberate spelling error

```text
print(adult * adult_price)
```

## Shell   /   corrected line

```text
print(adults * adult_price)
```

## Expected output

```text
48
```

## named_evening.py   /   full answer

```text
adults = 5
children = 3
adult_price = 12
child_price = 6
voucher = 5
adult_sales = adults * adult_price
child_sales = children * child_price
total = adult_sales + child_sales
due = total - voucher
print("Lantern Hall Evening")
print("Adults", adult_sales)
print("Children", child_sales)
print("Total dollars", total)
print("Voucher", voucher)
print("Due", due)
```
