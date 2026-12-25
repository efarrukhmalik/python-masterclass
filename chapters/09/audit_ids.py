bookings = [
    {"id": "A1", "show": "M", "adults": 4,
     "children": 3, "voucher": False},
    {"id": "B1", "show": "E", "adults": 5,
     "children": 3, "voucher": True},
    {"id": "A2", "show": "M", "adults": 0,
     "children": 1, "voucher": False},
]
again = bookings[0].copy()
changed = bookings[0].copy()
changed["adults"] = 3
bookings.append(again)
bookings.append(changed)
by_id = {}
for card in bookings:
    key = card["id"]
    if key not in by_id:
        by_id[key] = card
        print("Accepted", key)
    elif card == by_id[key]:
        print("Repeat", key)
    else:
        print("Conflict", key)
print("A1 adults", by_id["A1"]["adults"])
