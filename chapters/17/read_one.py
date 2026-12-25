from storage import find_booking
import sqlite3
from pathlib import Path

home = Path(__file__).parent / "practice_01"
path = home / "hall.db"
if not path.is_file():
    raise FileNotFoundError(path)
db = sqlite3.connect(path)
try:
    print(find_booking(db, "A1"))
    print(find_booking(db, "Z9"))
finally:
    db.close()
