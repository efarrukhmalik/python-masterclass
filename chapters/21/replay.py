import logging
import sqlite3
from pathlib import Path
from storage import setup
from messages import attempt

def main():
    home = Path(__file__).parent
    source = home / "sales.csv"
    ref = home / "expected.txt"
    text = ref.read_text(encoding="utf-8-sig")
    expected = text.splitlines()
    folder = home / "history_01"
    folder.mkdir()
    logging.basicConfig(
        filename=folder / "desk.log",
        format="%(levelname)s %(message)s")
    path = folder / "hall.db"
    db = sqlite3.connect(path, isolation_level=None)
    try:
        setup(db)
        actual = attempt(db, source)
    finally:
        db.close()
    if actual is None:
        return 1
    output = folder / "decisions.txt"
    with output.open("x", encoding="utf-8") as f:
        for line in actual:
            print(line)
            print(line, file=f)
    match = actual == expected
    print("Matches", match)
    return 0 if match else 1

if __name__ == "__main__":
    raise SystemExit(main())
