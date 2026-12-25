from model import fits
from storage import find_booking, insert_booking

def totals(db, show):
    result = db.execute("""
        SELECT COALESCE(SUM(adults + children), 0),
               COALESCE(SUM(dollars), 0)
        FROM bookings WHERE show = ?
    """, (show,))
    return result.fetchone()
def decide(db, card):
    old = find_booking(db, card.id)
    if old is not None:
        data = (card.id, card.show, card.adults,
                card.children, int(card.voucher),
                card.note)
        if old[:6] == data:
            return "repeat"
        return "conflict"
    taken, dollars = totals(db, card.show)
    if not fits(card, taken):
        return "capacity"
    insert_booking(db, card)
    return "accepted"
def book(db, card):
    db.execute("BEGIN IMMEDIATE")
    try:
        answer = decide(db, card)
        db.execute("COMMIT")
        return answer
    finally:
        if db.in_transaction:
            db.execute("ROLLBACK")
