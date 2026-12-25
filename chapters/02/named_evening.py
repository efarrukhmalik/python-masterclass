adults = 5
children = 3
adult_price = 12
child_price = 6
voucher = 5
adult_sales = adults * adult_price
child_sales = children * child_price
total = adult_sales + child_sales
due = total - voucher
print("Lantern Hall Evening")
print("Adults", adult_sales)
print("Children", child_sales)
print("Total dollars", total)
print("Voucher", voucher)
print("Due", due)
