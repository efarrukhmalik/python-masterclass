adult_text = input("Adults? ")
child_text = input("Children? ")
adults = int(adult_text)
children = int(child_text)
guests = adults + children
total = adults * 12 + children * 6
print(f"Lantern Hall  Guests {guests}  ${total}")
print(f"Adults {adults}   Children {children}")
