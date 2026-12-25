import logging
import sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory
from storage import setup
from messages import attempt
from service import totals

header = "id,show,adults,children,voucher,note"
first = "A1,M,4,3,no,Early"
with TemporaryDirectory() as folder:
    home = Path(folder)
    log = home / "practice.log"
    logging.basicConfig(filename=log,
                        format="%(message)s",
                        force=True)
    bad = home / "broken.csv"
    good = home / "corrected.csv"
    text = [header, first, 'A2,M,0,1,no,"Orchid']
    bad.write_text("\n".join(text), encoding="utf-8")
    db = sqlite3.connect(home / "trial.db",
                         isolation_level=None)
    try:
        setup(db)
        attempt(db, bad)
        print("Before", totals(db, "M"))
        entry = log.read_text(encoding="utf-8")
        print(entry.strip())
        print("Orchid" in entry)
        text[-1] += '"'
        good.write_text("\n".join(text),
                        encoding="utf-8")
        result = attempt(db, good)
        if result is not None:
            for line in result:
                print(line)
    finally:
        db.close()
        logging.shutdown()
