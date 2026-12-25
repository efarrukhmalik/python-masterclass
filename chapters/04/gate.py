limit = 8
adults = int(input("Adults? "))
children = int(input("Children? "))
guests = adults + children

if guests <= limit:
    print("Admit")
else:
    print("Decline")
