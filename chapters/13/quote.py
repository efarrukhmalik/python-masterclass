import pricing
from checks import convert

def main():
    row = {"id": "T1", "show": "M",
           "adults": "2", "children": "1",
           "voucher": "yes", "note": "Trial"}
    card = convert(row)
    print("Quote", pricing.ticket_total(
        card["adults"], card["children"],
        card["voucher"]))
if __name__ == "__main__":
    main()
