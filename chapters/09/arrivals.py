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
print("Arrivals", len(bookings))
print("Keys", len(by_id))
print("Original", bookings[0]["adults"])
print("Indexed", by_id["A1"]["adults"])
print(again == by_id["A1"])
print(changed == by_id["A1"])
