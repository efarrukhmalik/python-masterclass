import csv
from pathlib import Path
from checks import convert
from pricing import ticket_total
from reporting import report_lines

def decide(row, accepted, seats, cash):
    try:
        card = convert(row)
    except ValueError as problem:
        return str(problem)
    key = card["id"]
    if key in accepted:
        if accepted[key] == card:
            return "repeat"
        return "conflict"
    show = card["show"]
    a = card["adults"]
    c = card["children"]
    if seats[show] + a + c > 8:
        return "capacity"
    due = ticket_total(a, c, card["voucher"])
    accepted[key] = card
    seats[show] += a + c
    cash[show] += due
    return "accepted"
def close(path):
    accepted = {}
    seats = {"M": 0, "E": 0}
    cash = {"M": 0, "E": 0}
    lines = []
    fields = ["id", "show", "adults",
              "children", "voucher", "note"]
    with path.open(encoding="utf-8-sig",
                   newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != fields:
            raise ValueError("Check the header")
        for i, row in enumerate(reader, 1):
            key = row["id"] or "?"
            why = decide(row, accepted, seats, cash)
            lines.append(f"{i} {key} {why}")
    lines.extend(report_lines(seats, cash))
    total = cash["M"] + cash["E"]
    lines.append(f"Day ${total}")
    return lines

if __name__ == "__main__":
    path = Path(__file__).with_name("sales.csv")
    for line in close(path):
        print(line)
