"""Independent acceptance checks for the assembled Hour 21 programs."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys
import unittest
import shutil
import sqlite3

SOURCE = Path(__file__).resolve().parent / "chapters" / "21"


class EndToEnd(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name) / "Lantern Hall"
        self.home.mkdir()
        for file in SOURCE.iterdir():
            if file.suffix == ".py" or file.name in ("sales.csv", "expected.txt"):
                shutil.copyfile(file, self.home / file.name)

    def call(self, *args, status=0):
        p = subprocess.run([sys.executable, "-B", *args], cwd=self.home, timeout=15,
                           capture_output=True, text=True)
        self.assertEqual(p.returncode, status, p.stdout + p.stderr)
        return p.stdout.strip(), p.stderr

    def test_historical_day(self):
        out, _ = self.call("replay.py")
        ref = (self.home / "expected.txt").read_text(encoding="utf-8").splitlines()
        self.assertEqual(out.splitlines(), ref+["Matches True"])
        folder = self.home / "history_01"
        self.assertEqual((folder / "decisions.txt").read_text(encoding="utf-8").splitlines(), ref)
        db = sqlite3.connect(folder / "hall.db")
        try:
            self.assertEqual(db.execute("SELECT * FROM bookings ORDER BY id").fetchall(), [
                ("A1","M",4,3,0,"Lee, Sam",66),
                ("A2","M",0,1,0,"Café",6),
                ("B1","E",5,3,1,"Balcony",73)])
        finally:
            db.close()
        self.call("replay.py", status=1)
        self.assertEqual(self.call("audit.py")[0], "Bookings 3\nGuests 16\nDollars 145")

    def test_arguments_and_conflicts(self):
        cmd = ("desk.py", "--db", "May Show.db")
        self.call(*cmd, "report", status=2)
        self.assertFalse((self.home/"May Show.db").exists())
        self.call(*cmd, "init")
        self.call(*cmd, "init", status=2)
        for args in [("X","2","1"), ("M","two","1"), ("M","-2","1"), ("M","0","0")]:
            self.call(*cmd, "book", "T1", *args, status=2)
        self.assertEqual(self.call(*cmd, "list")[0], "")
        sale = (*cmd, "book", "B1", "E", "5", "3")
        self.assertEqual(self.call(*sale, "--voucher")[0], "B1 accepted")
        self.assertEqual(self.call(*sale, "--voucher")[0], "B1 repeat")
        self.assertEqual(self.call(*sale, status=1)[0], "B1 conflict")
        self.assertEqual(self.call(*cmd,"book","B2","E","0","1",status=1)[0], "B2 capacity")
        self.assertEqual(self.call(*cmd,"report")[0], "M 0 seats $0\nE 8 seats $73\nDay $73")

    def test_malformed_files(self):
        source = self.home / "sales.csv"
        header = b"id,show,adults,children,voucher,note\nA1,M,4,3,no,Early\n"
        for reason, data in [("missing",None), ("quoting",header+b'A2,M,0,1,no,"Orchid'),
                             ("header",b"id,show\n"), ("width",header+b"A3,M\n"),
                             ("encoding",header+bytes([255]))]:
            with self.subTest(reason=reason):
                if data is None:
                    source.unlink()
                else:
                    source.write_bytes(data)
                self.call("replay.py",status=1)
                history = self.home / "history_01"
                self.assertEqual((history / "desk.log").read_text().strip(),"WARNING input "+reason)
                self.assertFalse((history/"decisions.txt").exists())
                self.assertEqual(self.call("desk.py","--db","history_01/hall.db","list")[0],"")
                history.rename(self.home / reason)


if __name__ == "__main__":
    unittest.main()
