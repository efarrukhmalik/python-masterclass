def ticket_total(adults, children, voucher=False):
    total = adults * 12 + children * 6
    if voucher:
        total = total - 5
    return total

matinee = ticket_total(4, 3)
evening = ticket_total(5, 3, voucher=True)
print("Matinee", matinee)
print("Evening", evening)
print("Day", matinee + evening)
