def ticket_total(adults, children, voucher=False):
    total = adults * 12 + children * 6
    if voucher:
        total = total - 5
    return total

matinee = ticket_total(4, 3)
regular = ticket_total(5, 3)
paid = ticket_total(5, 3, voucher=True)
print("Discount", regular - paid)
print("Cash", matinee + paid)
