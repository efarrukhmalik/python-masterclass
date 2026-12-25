"""Run interactive adaptations of the original chapter exercises."""

from contextlib import closing, redirect_stdout
import csv
from dataclasses import dataclass, field
from importlib import import_module
from io import StringIO
import json
import logging
from pathlib import Path
import re
import runpy
from shutil import copyfile
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory

from apps.catalog import CHAPTERS, LABS, default_fields


@dataclass
class Result:
    label: str
    answer: str
    sections: list[tuple[str, str]]
    files: dict[str, str] = field(default_factory=dict)
    seats: dict[str, int] = field(default_factory=dict)


def result(label, answer, *sections, files=None, seats=None):
    return Result(label, str(answer), list(sections), files or {}, seats or {})


def integer(raw, label, minimum=0, maximum=99):
    try:
        value = int(raw)
    except ValueError:
        raise ValueError(f"{label} needs a whole number.") from None
    if not minimum <= value <= maximum:
        raise ValueError(f"{label} must be between {minimum} and {maximum}.")
    return value


def counts(values, minimum=0):
    return (integer(values["adults"], "Adults", minimum),
            integer(values["children"], "Children", minimum))


def amount(adults, children, voucher=False):
    return adults * 12 + children * 6 - (5 if voucher else 0)


def dollars(value):
    return "$" + str(value)


def command(work, *args, replies=""):
    return subprocess.run([sys.executable, "-X", "utf8", "-B", *args], cwd=work,
                          input=replies, capture_output=True, encoding="utf-8", timeout=12)


def successful(work, *args):
    run = command(work, *args)
    if run.returncode:
        raise RuntimeError(f"{args[0]} exited with {run.returncode}: {run.stderr}")
    return run.stdout.strip()


def example(work, filename):
    # Only fixed, supplied filenames run here, inside a fresh worker.
    with redirect_stdout(StringIO()):
        return runpy.run_path(str(work / filename))


def hour01(v, work):
    a, c = counts(v)
    equation = f"{a} * 12 + {c} * 6"
    printed = equation if v["mode"] == "quoted" else str(amount(a, c))
    return result("Matinee dollars", amount(a, c),
                  ("Matinee receipt", f"Adults  {a} × $12\nChildren  {c} × $6\nPrinted value  {printed}"),
                  ("Evening receipt", "Adults  5 × $12\nChildren  3 × $6\nVoucher  −$5\nTotal  $73"))


def hour02(v, work):
    a, c = counts(v)
    discount = v["voucher"] == "yes" and a + c > 0
    return result("Due in dollars", amount(a, c, discount),
                  ("Named values", f"adults = {a}\nchildren = {c}\nadult_price = 12\nchild_price = 6\nvoucher = 5"),
                  ("Calculated values", f"adult_sales = {a * 12}\nchild_sales = {c * 6}\ntotal = {amount(a, c)}\nvoucher applied = {discount}\ndue = {amount(a, c, discount)}"))


def hour03(v, work):
    a, c = counts(v)
    raw = v["adults"] + v["children"]
    return result("Guest count", a + c,
                  ("Raw replies", f"adult_text = {v['adults']!r}\nchild_text = {v['children']!r}\nJoined text  {raw!r}"),
                  ("Converted values", f"adults = {a}\nchildren = {c}\n{a} + {c} = {a+c}\nLantern Hall  Guests {a+c}  {dollars(amount(a,c))}"))


def hour04(v, work):
    a, c = counts(v, -99)
    run = command(work, "checked_seats.py", replies=f"{a}\n{c}\n")
    if run.returncode:
        raise RuntimeError("The chapter decision program failed.")
    admitted = "Admit " in run.stdout
    return result("Admit the group?", "yes" if admitted else "no", ("Desk decision", run.stdout.strip()),
                  seats={"Practice room": a + c if admitted else 0})


def hour05(v, work):
    parts = v["groups"].split(",")
    if len(parts) > 30:
        raise ValueError("Enter up to 30 group sizes.")
    groups = [integer(size, "Group size", 1) for size in parts]
    limit = integer(v["steps"], "Slips to call", 0, 30)
    free, declined, trace = 8, 0, []
    for group in groups[:limit]:
        if group <= free:
            free -= group
            trace.append(f"Admit {group} → {free} free")
        else:
            declined += 1
            trace.append(f"Decline {group} → {free} free")
        if free == 0:
            break
    remaining = ", ".join(map(str, groups[len(trace):])) or "None"
    return result("Guests seated", 8 - free, ("Queue timeline", "\n".join(trace) or "No slips called."),
                  ("At this step", f"Parties declined  {declined}\nUncalled slips  {remaining}"),
                  seats={"Practice room": 8 - free})


def hour06(v, work):
    a, c = counts(v)
    ticket_total = example(work, "quotes.py")["ticket_total"]
    first, regular = ticket_total(4, 3), ticket_total(a, c)
    paid = ticket_total(a, c, v["voucher"] == "yes" and a + c > 0)
    return result("Combined cash", first + paid,
                  ("Function returns", f"Matinee ticket_total(4, 3)  {dollars(first)}\nEvening before voucher  {dollars(regular)}\nEvening due  {dollars(paid)}\nDiscount  {dollars(regular-paid)}"))


def hour07(v, work):
    replies = v["replies"].splitlines()
    if len(replies) > 40 or any(len(line) > 32 for line in replies):
        raise ValueError("Enter up to 40 short replies, one per line.")
    run = command(work, "console_desk.py", replies="\n".join([*replies, "q"]) + "\n")
    if run.returncode:
        raise RuntimeError("The practice desk could not complete those replies.")
    prices = re.findall(r"\bDue (-?\d+)", run.stdout)
    return result("Last price", prices[-1] if prices else "none",
                  ("Replies", "\n".join(replies) or "No replies entered."), ("Desk transcript", run.stdout.strip()))


def hour08(v, work):
    cards = example(work, "door.py")["bookings"]
    if v["order"] == "reverse":
        cards.reverse()
    show = v["show"]
    selected = [card for card in cards if card["show"] == show]
    n = sum(card["adults"] + card["children"] for card in selected)
    text = "\n".join(f"{card['id']} · {card['show']} · {card['adults']} adults, {card['children']} children" for card in selected)
    return result("Seats for this show", n, ("Booking cards", text), seats={show: n})


def hour09(v, work):
    cards = example(work, "audit_ids.py")["bookings"]
    cards[-1]["adults"] = integer(v["adults"], "Adults")
    accepted, trace, conflicts = {}, [], 0
    for card in cards:
        key = card["id"]
        if key not in accepted:
            accepted[key] = card
            trace.append(f"{key} accepted")
            continue
        differences = [f"{name}: {value} → {card[name]}" for name, value in accepted[key].items() if value != card[name]]
        if differences:
            conflicts += 1
            trace.append(f"{key} conflict ({', '.join(differences)})")
        else:
            trace.append(f"{key} repeat")
    return result("Conflicts", conflicts, ("Five arrivals", "\n".join(trace)),
                  ("First A1", f"Adults on the stored card  {accepted['A1']['adults']}\nUnique IDs  {len(accepted)}"))


def hour10(v, work):
    if len(v["csv"].splitlines()) > 80:
        raise ValueError("Keep the practice CSV to 80 lines or fewer.")
    (work / "sales.csv").write_text(v["csv"], encoding="utf-8")
    data = example(work, "read_sales.py")
    usable = "\n".join(f"{r['id']} · {r['show']} · {r['adults']} adults, {r['children']} children · {r['note']}" for r in data["cards"])
    rejected = "\n".join(f"{key or '?'} · {reason}" for key, reason in data["rejected"])
    return result("Usable rows", len(data["cards"]), ("CSV read", f"Rows  {len(data['rows'])}\nRejected  {len(data['rejected'])}"),
                  ("Usable", usable or "None"), ("Rejected", rejected or "None"))


def hour11(v, work):
    text = successful(work, "closing.py" if v["scenario"] == "1" else "boundary.py")
    seats = {line[0]: int(line.split()[1]) for line in text.splitlines()[:2]}
    return result("Guests across both shows", sum(seats.values()), ("Reconciliation", text), seats=seats)


def hour12(v, work):
    successful(work, "export_day.py")
    check = successful(work, "check_day.py")
    paths = sorted((work / "run_01").iterdir())
    files = {p.name: p.read_text(encoding="utf-8") for p in paths}
    again = command(work, "export_day.py")
    if again.returncode == 0 or files != {p.name: p.read_text(encoding="utf-8") for p in paths}:
        raise RuntimeError("The original report export was not preserved.")
    sections = [("Read-back comparison", check + "\nRepeated destination refused; original files preserved.")]
    sections += [(name, data) for name, data in files.items() if v["format"] == "both" or name.endswith("." + v["format"])]
    totals = json.loads(files["summary.json"])
    return result("Day dollars", sum(row["dollars"] for row in totals.values()), *sections, files=files)


def hour13(v, work):
    imported = StringIO()
    with redirect_stdout(imported):
        checks, pricing, reporting = (import_module(name) for name in ("checks", "pricing", "reporting"))
    row = dict(id="T1", show=v["show"], adults=v["adults"], children=v["children"], voucher=v["voucher"], note="Trial")
    card = checks.convert(row)
    show = card["show"]
    due = pricing.ticket_total(card["adults"], card["children"], card["voucher"])
    seats = {"M": 0, "E": 0}
    cash = seats.copy()
    seats[show], cash[show] = card["adults"] + card["children"], due
    return result("Quote in dollars", due, ("checks.convert", repr(card)), ("pricing.ticket_total", f"Quote  {dollars(due)}"),
                  ("reporting.report_lines", "\n".join(reporting.report_lines(seats, cash))),
                  ("Import check", imported.getvalue() or "No output"))


def hour14(v, work):
    from close_day import close

    sales = work / "sales.csv"
    if v["scenario"] == "move to matinee":
        with sales.open(encoding="utf-8", newline="") as stream:
            rows = list(csv.reader(stream))
        for index in (1, 2, 3, 4):
            rows[index][4] = "no" if rows[index][4] == "yes" else "yes"
        with sales.open("w", encoding="utf-8", newline="") as stream:
            csv.writer(stream).writerows(rows)
    actual = close(sales)
    expected = (work / "expected.txt").read_text(encoding="utf-8").splitlines()
    mismatch = next((f"Line {i}\nExpected  {left}\nActual  {right}"
                     for i, (left, right) in enumerate(zip(expected, actual), 1) if left != right), "")
    if not mismatch and len(actual) != len(expected):
        mismatch = f"Line count: expected {len(expected)}, got {len(actual)}."
    return result("Report matches?", "no" if mismatch else "yes", ("Closing report", "\n".join(actual)),
                  ("Exact comparison", mismatch or "All twelve lines match."))


def hour15(v, work):
    from model import Booking, fits, price

    raw = v["adults"].strip().lower()
    adult = raw == "true" if raw in ("true", "false") else integer(raw, "Adults", -99)
    try:
        card = Booking("T1", "M", adult, integer(v["children"], "Children", -99))
    except ValueError as error:
        return result("Booking fits?", "invalid", ("Booking field error", str(error)))
    taken = integer(v["taken"], "Seats already taken", 0, 8)
    accepted = fits(card, taken)
    return result("Booking fits?", "yes" if accepted else "no", ("Booking", repr(card)),
                  ("Occupancy", f"Taken  {taken}\nParty  {card.adults + card.children}\nFits  {accepted}" +
                   (f"\nPrice  {dollars(price(card))}" if accepted else "")), seats={"Already seated": taken})


def hour16(v, work):
    if v["variant"] == "strict":
        path = work / "model.py"
        source = path.read_text(encoding="utf-8")
        rule = "return taken + card.adults + card.children <= 8"
        if rule not in source:
            raise RuntimeError("The sample boundary rule could not be found.")
        path.write_text(source.replace(rule, rule.replace("<=", "<"), 1), encoding="utf-8")
    app = command(work, "-m", "unittest", "-v", "test_model")
    standalone = command(work, "-m", "unittest", "-v", "test_seats")
    if standalone.returncode or "Ran 7 tests" not in app.stderr or "errors=" in app.stderr:
        raise RuntimeError("The lesson could not run both test suites.")
    failures = re.search(r"failures=(\d+)", app.stderr)
    return result("Application test failures", int(failures[1]) if failures else 0,
                  ("Seven application tests", app.stderr.strip()), ("Standalone comparison", standalone.stderr.strip()))


def hour17(v, work):
    from model import Booking
    from storage import find_booking, insert_booking, setup

    path = work / "hall.db"
    card = Booking("A1", "M", 4, 3, note="Lee, Sam")
    with closing(sqlite3.connect(path)) as db:
        setup(db)
        insert_booking(db, card)
        db.commit()
        duplicate = "Duplicate trial skipped."
        if v["duplicate"] == "yes":
            try:
                insert_booking(db, card)
            except sqlite3.IntegrityError:
                db.rollback()
                duplicate = "The primary key refused duplicate A1."
    with closing(sqlite3.connect(path)) as db:
        lookup, first = find_booking(db, v["key"]), find_booking(db, "A1")
    return result("Lookup found?", "yes" if lookup else "no",
                  ("Stored A1 after reopening", repr(first)), ("Lookup", repr(lookup)), ("Primary key", duplicate))


def hour18(v, work):
    from model import Booking
    from service import book, decide, totals
    from storage import find_booking, setup

    path = work / "hall.db"
    with closing(sqlite3.connect(path, isolation_level=None)) as db:
        setup(db)
        first = book(db, Booking("A1", "M", 4, 3))
        db.execute("BEGIN IMMEDIATE")
        try:
            trial = decide(db, Booking("T1", "M", 0, 1))
            if v["scenario"] == "commit":
                db.execute("COMMIT")
        finally:
            if db.in_transaction:
                db.execute("ROLLBACK")
    with closing(sqlite3.connect(path, isolation_level=None)) as db:
        saved = find_booking(db, "T1")
        before = totals(db, "M")
        last = book(db, Booking("A2", "M", 0, 1))
        matinee, evening = totals(db, "M"), totals(db, "E")
    return result("Matinee dollars after reopening", before[1],
                  ("Transaction timeline", f"A1 {first} and committed.\nT1 {trial} while pending.\nOutcome  {v['scenario']}.\nT1 after reopening  {saved}\nBefore next sale  {before[0]} seats, {dollars(before[1])}."),
                  ("Next request", f"A2 {last}\nMatinee  {matinee[0]} seats, {dollars(matinee[1])}\nEvening  {evening[0]} seats, {dollars(evening[1])}"),
                  seats={"Matinee": matinee[0], "Evening": evening[0]})


def hour19(v, work):
    desk = ("desk.py", "--db", "May Show.db")
    if v["seed"] != "new":
        successful(work, *desk, "init")
    if v["seed"] in ("one booking", "matinee full"):
        successful(work, *desk, "book", "A1", "M", "4", "3")
    if v["seed"] == "matinee full":
        successful(work, *desk, "book", "A2", "M", "0", "1")
    args = (*desk, v["job"])
    if v["job"] == "book":
        args += (v["key"], v["show"], v["adults"], v["children"])
        if v["voucher"] == "yes":
            args += ("--voucher",)
    run = command(work, *args)
    return result("Exit status", run.returncode, ("Arguments", repr(list(args))),
                  ("Command output", "\n".join(s.strip() for s in (run.stdout, run.stderr) if s.strip()) or "No bookings yet."))


def hour20(v, work):
    from messages import attempt, log
    from service import totals
    from storage import setup

    if "\n" in v["note"] or "\r" in v["note"]:
        raise ValueError("Enter a note on one line.")
    base = "id,show,adults,children,voucher,note\nA1,M,4,3,no,Early\n"
    corrected = base + 'A2,M,0,1,no,"' + v["note"].replace('"', '""') + '"\n'
    paths = {"broken": work / "broken.csv", "corrected": work / "corrected.csv"}
    paths["broken"].write_text(corrected[:-2] + "\n", encoding="utf-8")
    paths["corrected"].write_text(corrected, encoding="utf-8")
    diagnostics, operator = StringIO(), StringIO()
    handler = logging.StreamHandler(diagnostics)
    log.addHandler(handler)
    log.propagate = False
    steps = {"broken then corrected": ("broken", "corrected"), "broken only": ("broken",), "corrected only": ("corrected",)}[v["scenario"]]
    trace = []
    try:
        with closing(sqlite3.connect(work / "trial.db", isolation_level=None)) as db:
            setup(db)
            for step in steps:
                with redirect_stdout(operator):
                    lines = attempt(db, paths[step])
                n, cash = totals(db, "M")
                trace.append(f"After {step} file  {n} seats, {dollars(cash)}")
                if lines:
                    trace.extend(lines)
    finally:
        log.removeHandler(handler)
        handler.close()
    return result("Final matinee dollars", cash, ("Operator messages", operator.getvalue().strip() or "Import completed."),
                  ("Diagnostic categories", diagnostics.getvalue().strip() or "No warnings"),
                  ("Recovery timeline", "\n".join(trace)), ("Corrected fictional CSV", corrected))


def hour21(v, work):
    children = integer(v["children"], "Children in the second demo booking", 1, 8)
    historical = successful(work, "replay.py")
    mismatch = successful(work, "compare_copy.py")
    desk = ("desk.py", "--db", "demo.db")
    successful(work, *desk, "init")
    first = successful(work, *desk, "book", "D1", "M", "4", "3")
    second = command(work, *desk, "book", "D2", "M", "0", str(children))
    if second.returncode not in (0, 1):
        raise RuntimeError("The practice booking command failed.")
    demo = successful(work, *desk, "report")
    audit = successful(work, "audit.py")
    return result("Historical dollars after the demo", int(audit.splitlines()[-1].split()[-1]),
                  ("Historical report and exact comparison", historical), ("Same total, different lines", mismatch),
                  ("Separate demo desk", "\n".join((first, second.stdout.strip(), demo))),
                  ("Read-only historical audit", audit))


RUNNERS = (hour01, hour02, hour03, hour04, hour05, hour06, hour07, hour08, hour09, hour10, hour11,
           hour12, hour13, hour14, hour15, hour16, hour17, hour18, hour19, hour20, hour21)


def run(number, supplied):
    if not isinstance(supplied, dict):
        raise ValueError("Inputs should be a set of labeled values.")
    values = default_fields(number)
    for control in LABS[number].fields:
        if control.key not in supplied:
            continue
        value = supplied[control.key]
        if not isinstance(value, str) or len(value) > (9000 if control.multiline else 160):
            raise ValueError(f"Check the length of {control.label.lower()}.")
        if control.options and value not in control.options:
            raise ValueError(f"Choose an option for {control.label.lower()}.")
        values[control.key] = value

    with TemporaryDirectory(prefix="lantern-hall-") as folder:
        work = Path(folder)
        source = CHAPTERS / f"{number:02d}"
        for file in source.iterdir():
            if file.suffix == ".py" or file.name in {"sales.csv", "expected.txt"}:
                copyfile(file, work / file.name)
        sys.path.insert(0, folder)
        try:
            return RUNNERS[number - 1](values, work)
        finally:
            sys.path.remove(folder)
