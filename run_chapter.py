"""Exercise a chapter without modifying the source folders."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
CASES = {
    1: ["receipt.py", "evening.py"],
    2: ["named.py", "named_evening.py"],
    3: [("desk.py", "4 3"), ("desk_line.py", "5 3")],
    4: [("checked_seats.py", v) for v in ["4 3","5 3","6 3","0 0","-1 3"]],
    5: ["queue_seats.py", "full_house.py"],
    6: ["prices.py", "quotes.py"],
    7: [("console_desk.py", "four 4 3 n 5 3 y q")],
    8: ["bookings.py", "door.py"],
    9: ["audit_ids.py"],
    10: ["read_sales.py"],
    11: ["closing.py", "boundary.py"],
    12: ["export_day.py", "check_day.py"],
    13: ["quote.py", "preview.py", "import_check.py"],
    14: ["close_day.py", "verify_day.py"],
    15: ["demo.py", "room_trial.py"],
    16: ["test_seats.py", "test_model.py"],
    17: ["save_one.py", "read_one.py", "test_storage.py"],
    18: ["last_seat.py", "rollback_trial.py"],
    19: ["desk.py init", "desk.py book A1 M 4 3", "desk.py book A2 M 0 1",
         "desk.py book A2 M 0 1", ("desk.py book A3 M 0 1", "", 1),
         "desk.py book B1 E 5 3 --voucher", "desk.py list", "desk.py report"],
    20: ["probe.py", "recover.py"],
    21: ["-m unittest test_model test_storage", "replay.py",
         "desk.py --db history_01/hall.db list", "desk.py --db history_01/hall.db report",
         "compare_copy.py", "desk.py --db demo.db init",
         "desk.py --db demo.db book D1 M 4 3", "desk.py --db demo.db book D2 M 0 1",
         "desk.py --db demo.db book D2 M 0 1", ("desk.py --db demo.db book D3 M 0 1", "", 1),
         "desk.py --db demo.db list", "desk.py --db demo.db report", "audit.py"],
}

def exercise(number):
    source = ROOT / "chapters" / f"{number:02d}"
    output = []
    with tempfile.TemporaryDirectory() as temp:
        dest = Path(temp) / "practice desk"
        dest.mkdir()
        for path in source.iterdir():
            if path.suffix == ".py" or path.name in ("sales.csv", "expected.txt"):
                shutil.copyfile(path, dest / path.name)
        for case in CASES[number]:
            cmd, answers, status = (case, "", 0) if isinstance(case, str) else (*case, 0)[:3]
            output.append("$ python " + cmd)
            if answers:
                output.append("Replies in order  " + answers)
            result = subprocess.run([sys.executable, "-B", *cmd.split()], cwd=dest,
                                    input=answers.replace(" ", "\n")+"\n",
                                    capture_output=True, text=True, encoding="utf-8",
                                    env={**os.environ, "PYTHONIOENCODING": "utf-8"}, timeout=30)
            if result.returncode != status:
                raise RuntimeError(f"{cmd} exited {result.returncode}\n{result.stdout}{result.stderr}")
            if result.stdout.strip():
                output.append(result.stdout.strip())
            if "unittest" in cmd or cmd.startswith("test_"):
                if "OK" not in result.stderr or "FAILED" in result.stderr:
                    raise AssertionError(result.stderr)
                output.append("Tests passed")
            elif result.stderr.strip():
                raise AssertionError(result.stderr)
            if status:
                output.append(f"Expected exit status {status}")
    return "\n".join(output)+"\n"

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("chapter", choices=["all"]+[str(i) for i in CASES])
    args = p.parse_args()
    numbers = CASES if args.chapter == "all" else [int(args.chapter)]
    for n in numbers:
        text = exercise(n)
        expected = ROOT / "chapters" / f"{n:02d}" / "DEMO.txt"
        if text != expected.read_text(encoding="utf-8"):
            raise AssertionError(f"Chapter {n} differs from DEMO.txt\n{text}")
        if args.chapter != "all":
            print(text, end="")
        print(f"Chapter {n:02d} passed")

if __name__ == "__main__":
    main()
