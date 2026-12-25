adult_text = input("Adults? ")
child_text = input("Children? ")
adults = int(adult_text)
children = int(child_text)
guests = adults + children
total = adults * 12 + children * 6
print("Guests", guests)
print("Ticket dollars", total)
