from model import Booking, fits, price

matinee = Booking("A1", "M", 4, 3)
evening = Booking("B1", "E", 5, 3, True)
for card in (matinee, evening):
    print(card.id, fits(card, 0), price(card))
