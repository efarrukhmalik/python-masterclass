from dataclasses import dataclass

@dataclass(frozen=True)
class Booking:
    id: str
    show: str
    adults: int
    children: int
    voucher: bool = False
    note: str = ""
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
