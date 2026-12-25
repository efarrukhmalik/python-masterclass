# Hour 15 · Design the Ticket Desk

These are the teaching panels in reading order. Some intentionally fail. Use the assembled Python files for working versions.

## model.py   /   full first version

```text
from dataclasses import dataclass

@dataclass(frozen=True)
class Booking:
    id: str
    show: str
    adults: int
    children: int
    voucher: bool = False
    note: str = ""
```

## try_booking.py   /   full file

```text
from model import Booking

first = Booking("A1", "M", 4, 3)
second = Booking("B1", "E", 5, 3, voucher=True)
print(first.id, first.show, first.voucher)
print(second.id, second.adults, second.voucher)
```

## Expected output

```text
A1 M False
B1 5 True
```

## Replacement line   /   continue inside parentheses

```text
first = Booking("A1", "M", children=3,
                adults=4, note="Lee, Sam")
```

## Deliberate mistake   /   edit a frozen field

```text
first.adults = 5
```

## hint_trial.py   /   full deliberate experiment

```text
from model import Booking

word = Booking("T1", "M", "4", 3)
flag = Booking("T2", "M", True, 3)
print(type(word.adults))
print(flag.adults + flag.children)
```

## Expected output

```text
<class 'str'>
4
```

## Shell   /   compare two type checks

```text
print(isinstance(True, int))
print(type(True) is int)
```

## Expected output

```text
True
False
```

## model.py   /   insert inside Booking

```text
    def __post_init__(self):
        if type(self.id) is not str:
            raise ValueError("identity")
        if not self.id.strip():
            raise ValueError("identity")
        if self.id != self.id.strip():
            raise ValueError("identity")
        if self.show not in ("M", "E"):
            raise ValueError("show")
        if type(self.note) is not str:
            raise ValueError("note")
        if type(self.voucher) is not bool:
            raise ValueError("voucher")
        for count in (self.adults, self.children):
            if type(count) is not int or count < 0:
                raise ValueError("count")
        if self.adults + self.children == 0:
            raise ValueError("empty")
```

## room_trial.py   /   full file

```text
from model import Booking, fits

party = Booking("P1", "E", 2, 1)
for taken in (0, 5, 6, 8):
    print(taken, fits(party, taken))
```

## demo.py   /   full file

```text
from model import Booking, fits, price

matinee = Booking("A1", "M", 4, 3)
evening = Booking("B1", "E", 5, 3, True)
for card in (matinee, evening):
    print(card.id, fits(card, 0), price(card))
```

## model.py   /   complete functions after Booking

```text
def fits(card: Booking, taken: int) -> bool:
    if type(taken) is not int:
        raise ValueError("taken")
    if not 0 <= taken <= 8:
        raise ValueError("taken")
    return taken + card.adults + card.children <= 8

def price(card: Booking) -> int:
    total = card.adults * 12 + card.children * 6
    if card.voucher:
        total -= 5
    return total
```

## Expected output

```text
A1 True 66
B1 True 73
```
