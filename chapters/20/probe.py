import csv
from pathlib import Path
from tempfile import TemporaryDirectory
from intake import read_rows

header = "id,show,adults,children,voucher,note"
with TemporaryDirectory() as folder:
    path = Path(folder) / "trial.csv"
    lines = [header, "A1,M,4,3,no,Early",
             'A2,M,0,1,no,"Late']
    text = "\n".join(lines)
    path.write_text(text, encoding="utf-8")
    try:
        read_rows(path)
    except csv.Error:
        print("Check the CSV quotes.")
