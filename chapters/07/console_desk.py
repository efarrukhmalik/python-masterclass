def ask_count(prompt):
    while True:
        text = input(prompt).strip()
        if text.lower() == "q":
            return None
        if text == "":
            print("Enter a count.")
            continue
        try:
            count = int(text)
        except ValueError:
            print("Use a whole number.")
            continue
        if count < 0:
            print("Use zero or more.")
            continue
        return count

def ticket_total(adults, children, voucher=False):
    total = adults * 12 + children * 6
    if voucher:
        total = total - 5
    return total
def ask_voucher():
    while True:
        text = input("Voucher? ").strip().lower()
        if text in ("y", "n", "q"):
            return text
        print("Enter y, n or q.")
while True:
    adults = ask_count("Adults? ")
    if adults is None:
        break
    children = ask_count("Children? ")
    if children is None:
        break
    guests = adults + children
    if guests == 0 or guests > 8:
        print("Choose 1 to 8 guests.")
        continue
    reply = ask_voucher()
    if reply == "q":
        break
    due = ticket_total(adults, children, reply == "y")
    print("Due", due)
print("Desk closed")
