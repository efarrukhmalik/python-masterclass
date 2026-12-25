bookings = [
    {"id": "A1", "show": "M", "adults": 4,
     "children": 3, "voucher": False},
    {"id": "B1", "show": "E", "adults": 5,
     "children": 3, "voucher": True},
    {"id": "A2", "show": "M", "adults": 0,
     "children": 1, "voucher": False},
]
by_id = {}
for card in bookings:
    key = card["id"]
    by_id[key] = card
print(by_id["A1"]["adults"])
