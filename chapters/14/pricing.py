def ticket_total(adults, children, voucher=False):
    total = adults * 12 + children * 6
    if voucher:
        total = total - 5
    return total

if __name__ == "__main__":
    print("Price check", ticket_total(1, 0))
