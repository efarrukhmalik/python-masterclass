from model import Booking, fits

party = Booking("P1", "E", 2, 1)
for taken in (0, 5, 6, 8):
    print(taken, fits(party, taken))
