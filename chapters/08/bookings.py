bookings = [
    {"id": "A1", "show": "M",
     "adults": 4, "children": 3,
     "voucher": False},
    {"id": "B1", "show": "E",
     "adults": 5, "children": 3,
     "voucher": True},
]
for card in bookings:
    size = card["adults"] + card["children"]
    print(card["show"], card["id"], size)
