"""Exercise the downloadable app through the same HTTP routes as the browser."""

import hashlib
from http.client import HTTPConnection
import json
from pathlib import Path
import subprocess
import sys
import unittest
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]


class WorkbenchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = subprocess.Popen(
            [sys.executable, "-B", "app.py", "--no-browser"], cwd=ROOT,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8",
        )
        cls.addClassCleanup(cls.stop_server)
        line = cls.server.stdout.readline().strip()
        if not line.startswith("Python Masterclass is open at "):
            raise RuntimeError(f"Workbench startup failed: {line}\n{cls.server.stderr.read()}")
        cls.url = line.split(" at ", 1)[1].rstrip("/")
        cls.address = urlsplit(cls.url)

    @classmethod
    def stop_server(cls):
        cls.server.terminate()
        cls.server.communicate(timeout=10)

    def request(self, method, path, body=None, headers=None):
        connection = HTTPConnection(self.address.hostname, self.address.port, timeout=45)
        try:
            connection.request(method, path, body, headers or {})
            response = connection.getresponse()
            return response.status, response.read().decode("utf-8")
        finally:
            connection.close()

    def get(self, path):
        status, body = self.request("GET", path)
        self.assertEqual(status, 200, path)
        return body

    def lab(self, number, inputs=None, status=200, headers=None):
        code, text = self.request("POST", f"/api/run/{number}", json.dumps(inputs or {}),
                                  {"Content-Type": "application/json", **(headers or {})})
        self.assertEqual(code, status, text)
        return json.loads(text)

    def test_index_routes_sources_and_assets(self):
        index = self.get("/")
        self.assertIn("Farrukh Malik", index)
        for number in range(1, 22):
            with self.subTest(hour=number):
                path = f"/chapter/{number:02d}"
                self.assertIn(f'href="{path}"', index)
                lab = self.get(path)
                self.assertIn(f'data-chapter="{number}"', lab)
                self.assertIn("Predict the result", lab)
                self.assertIn("Read the chapter source", lab)
        self.assertIn(".workbench", self.get("/style.css"))
        self.assertIn("showResult", self.get("/lab.js"))

    def test_all_default_examples(self):
        answers = ("66", "66", "7", "yes", "8", "139", "66", "8", "1", "6", "16",
                   "145", "25", "yes", "yes", "0", "yes", "66", "0", "72", "145")
        for number, answer in enumerate(answers, 1):
            with self.subTest(hour=number):
                data = self.lab(number)
                self.assertEqual(data["answer"], answer)
                self.assertTrue(data["sections"])

    def test_boundaries_and_alternate_scenarios(self):
        self.assertEqual(self.lab(1, {"mode": "quoted"})["sections"][0][1].splitlines()[-1],
                         "Printed value  4 * 12 + 3 * 6")
        self.assertEqual(self.lab(2, {"adults": "5", "voucher": "yes"})["answer"], "73")
        self.assertIn("'43'", str(self.lab(3)["sections"]))
        for adults, children, expected in [("5", "3", "yes"), ("6", "3", "no"), ("0", "0", "no"), ("-1", "3", "no")]:
            with self.subTest(adults=adults, children=children):
                data = self.lab(4, {"adults": adults, "children": children})
                self.assertEqual(data["answer"], expected)
                self.assertEqual("Ticket dollars" in str(data["sections"]), expected == "yes")
        self.assertIn("Uncalled slips  1", str(self.lab(5)["sections"]))
        self.assertIn("$78", str(self.lab(6)["sections"]))
        self.assertEqual(self.lab(7, {"replies": "0\nbad\n2\nn"})["answer"], "12")
        self.assertEqual(self.lab(7, {"replies": "4\nq"})["answer"], "none")
        self.assertIn("B1", str(self.lab(8, {"show": "E"})["sections"]))
        self.assertIn("Adults on the stored card  4", str(self.lab(9)["sections"]))
        csv_data = str(self.lab(10)["sections"])
        for value in ("Lee, Sam", "Café", "Rejected  3", "Rows  9"):
            self.assertIn(value, csv_data)
        boundary = self.lab(11, {"scenario": "2"})
        self.assertEqual(boundary["answer"], "15")
        self.assertIn("Dollars 139", str(boundary["sections"]))
        export = self.lab(12)
        self.assertEqual(set(export["files"]), {"summary.csv", "summary.json"})
        self.assertIn("Repeated destination refused", str(export["sections"]))
        self.assertIn("E 0 seats $0", str(self.lab(13)["sections"]))
        moved = self.lab(14, {"scenario": "move to matinee"})
        self.assertEqual(moved["answer"], "no")
        self.assertIn("Day $145", str(moved["sections"]))
        self.assertIn("M 8 seats $67", str(moved["sections"]))
        self.assertEqual(self.lab(15, {"taken": "6"})["answer"], "no")
        self.assertEqual(self.lab(15, {"adults": "true"})["answer"], "invalid")
        broken_test = self.lab(16, {"variant": "strict"})
        self.assertEqual(broken_test["answer"], "1")
        self.assertIn("FAIL: test_last_seat", str(broken_test["sections"]))
        self.assertIn("None", str(self.lab(17, {"key": "Z9"})["sections"]))
        committed = self.lab(18, {"scenario": "commit"})
        self.assertEqual(committed["answer"], "72")
        self.assertIn("A2 capacity", str(committed["sections"]))

    def test_cli_refusals_recovery_and_historical_audit(self):
        self.assertEqual(self.lab(19, {"key": "A1", "adults": "4", "children": "3"})["answer"], "0")
        self.assertEqual(self.lab(19, {"key": "A1", "adults": "3"})["answer"], "1")
        self.assertEqual(self.lab(19, {"key": "A3", "seed": "matinee full"})["answer"], "1")
        self.assertEqual(self.lab(19, {"show": "invalid"})["answer"], "2")
        self.assertIn("May Show.db", str(self.lab(19, {"job": "init", "seed": "new"})["sections"]))
        self.assertEqual(self.lab(20, {"scenario": "broken only"})["answer"], "0")
        diagnostics = dict(self.lab(20)["sections"])["Diagnostic categories"]
        self.assertEqual(diagnostics, "input quoting")
        capstone = self.lab(21)
        self.assertIn("Matches True", dict(capstone["sections"])["Historical report and exact comparison"])
        self.assertIn("Day $72", dict(capstone["sections"])["Separate demo desk"])
        self.assertEqual(dict(capstone["sections"])["Read-only historical audit"], "Bookings 3\nGuests 16\nDollars 145")
        self.assertEqual(self.lab(21, {"children": "2"})["answer"], "145")

    def test_bad_input_and_local_boundary(self):
        self.assertIn("whole number", self.lab(3, {"adults": "four"}, status=422)["error"])
        self.assertIn("header", self.lab(10, {"csv": "wrong,csv"}, status=422)["error"].lower())
        self.assertEqual(self.lab(3)["answer"], "7")
        self.assertIn("local workbench", self.lab(1, status=403, headers={"Origin": "https://example.invalid"})["error"])
        for path in ("/../app.py", "/chapter/99"):
            self.assertEqual(self.request("GET", path)[0], 404)

    def test_original_fixtures_survive_experiments(self):
        files = list((ROOT / "chapters").rglob("*"))
        def digest():
            return {p: hashlib.sha256(p.read_bytes()).digest() for p in files if p.is_file()}
        before = digest()
        self.lab(14, {"scenario": "move to matinee"})
        self.lab(16, {"variant": "strict"})
        self.lab(21)
        self.assertEqual(digest(), before)
        self.assertEqual(list((ROOT / "chapters").rglob("*")), files)


if __name__ == "__main__":
    unittest.main()
