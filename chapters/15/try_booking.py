from model import Booking

first = Booking("A1", "M", 4, 3)
second = Booking("B1", "E", 5, 3, voucher=True)
print(first.id, first.show, first.voucher)
print(second.id, second.adults, second.voucher)
