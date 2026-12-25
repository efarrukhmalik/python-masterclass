from reporting import report_lines

seats = {"E": 0, "M": 7}
cash = {"E": 0, "M": 66}
for line in report_lines(seats, cash):
    print(line)
