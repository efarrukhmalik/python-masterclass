from model import price

def setup(db):
    db.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            id TEXT PRIMARY KEY NOT NULL,
            show TEXT NOT NULL,
            adults INTEGER NOT NULL,
            children INTEGER NOT NULL,
            voucher INTEGER NOT NULL
                CHECK (voucher IN (0, 1)),
            note TEXT NOT NULL,
            dollars INTEGER NOT NULL
        )
    """)
def insert_booking(db, card):
    values = (card.id, card.show, card.adults,
              card.children, int(card.voucher),
              card.note, price(card))
    db.execute("""
        INSERT INTO bookings
        (id, show, adults, children,
         voucher, note, dollars)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, values)
def find_booking(db, key):
    result = db.execute("""
        SELECT id, show, adults, children,
               voucher, note, dollars
        FROM bookings WHERE id = ?
    """, (key,))
    return result.fetchone()
