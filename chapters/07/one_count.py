text = input("Adults? ")
try:
    count = int(text)
except ValueError:
    print("Please use whole numbers.")
else:
    print("You entered", count)
