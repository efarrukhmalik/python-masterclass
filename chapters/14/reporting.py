def report_lines(seats, cash):
    lines = []
    for show in ("M", "E"):
        count = seats[show]
        amount = cash[show]
        line = f"{show} {count} seats ${amount}"
        lines.append(line)
    return lines
