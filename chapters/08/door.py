bookings = [
    {"id": "A1", "show": "M",
     "adults": 4, "children": 3,
     "voucher": False},
    {"id": "B1", "show": "E",
     "adults": 5, "children": 3,
     "voucher": True},
    {"id": "A2", "show": "M",
     "adults": 0, "children": 1,
     "voucher": False},
]
wanted = "M"
seats = 0
for card in bookings:
    if card["show"] == wanted:
        size = card["adults"] + card["children"]
        print(card["id"], size)
        seats = seats + size
print("Seats", seats)
