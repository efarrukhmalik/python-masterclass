import argparse
import sqlite3
from pathlib import Path
from model import Booking
from storage import setup
from service import book, totals

def parser():
    p = argparse.ArgumentParser(
        description="Lantern Hall practice desk")
    p.add_argument("--db", type=Path,
                   default=Path("desk.db"))
    jobs = p.add_subparsers(dest="job",
                            required=True)
    jobs.add_parser("init", help="start a desk")
    jobs.add_parser("list", help="show bookings")
    jobs.add_parser("report", help="show totals")
    sale = jobs.add_parser("book", help="add group")
    sale.add_argument("id")
    sale.add_argument("show", choices=["M", "E"])
    sale.add_argument("adults", type=int)
    sale.add_argument("children", type=int)
    sale.add_argument("--voucher",
                      action="store_true")
    return p
def report(db):
    day = 0
    for show in ("M", "E"):
        count, cash = totals(db, show)
        print(f"{show} {count} seats ${cash}")
        day += cash
    print(f"Day ${day}")

def act(db, args):
    if args.job == "init":
        setup(db)
        print("Desk ready")
    elif args.job == "list":
        sql = """SELECT id, show, adults + children
                 FROM bookings ORDER BY id"""
        for key, show, size in db.execute(sql):
            print(key, show, size)
    elif args.job == "report":
        report(db)
    else:
        card = Booking(args.id, args.show,
                       args.adults, args.children,
                       args.voucher)
        answer = book(db, card)
        print(card.id, answer)
        if answer in ("capacity", "conflict"):
            return 1
    return 0
def main():
    p = parser()
    args = p.parse_args()
    path = args.db.resolve()
    if args.job == "init":
        if path.exists():
            p.error("Choose a new database name.")
        path.touch(exist_ok=False)
    if not path.is_file():
        p.error("Check --db or run init first.")
    uri = path.as_uri() + "?mode=rw"
    db = sqlite3.connect(uri, uri=True,
                         isolation_level=None)
    try:
        return act(db, args)
    except ValueError as problem:
        p.error(f"Check booking field: {problem}")
    finally:
        db.close()

if __name__ == "__main__":
    raise SystemExit(main())
