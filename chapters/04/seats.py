limit = 8
adults = int(input("Adults? "))
children = int(input("Children? "))
guests = adults + children

if guests < limit:
    print("Fits with room left")
elif guests == limit:
    print("Exact fit")
else:
    print("Too many guests")
