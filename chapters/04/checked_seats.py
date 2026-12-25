limit = 8
adults = int(input("Adults? "))
children = int(input("Children? "))
guests = adults + children
if adults < 0 or children < 0:
    print("Invalid count")
elif guests == 0:
    print("Empty group")
elif guests > limit:
    print("Too many guests")
else:
    print("Admit", guests)
    total = adults * 12 + children * 6
    print("Ticket dollars", total)
