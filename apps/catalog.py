"""The learner-facing controls and reading guide for the 21 labs."""

from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHAPTERS = ROOT / "chapters"


@dataclass(frozen=True)
class Field:
    key: str
    label: str
    default: str
    options: tuple[str, ...] = ()
    multiline: bool = False


@dataclass(frozen=True)
class Lab:
    topic: str
    explanation: str
    prediction: str
    fields: tuple[Field, ...]
    source: str


COUNTS = (Field("adults", "Adults", "4"), Field("children", "Children", "3"))
VOUCHER = Field("voucher", "Apply $5 voucher", "no", ("no", "yes"))

LABS = {
    1: Lab("Expressions", "Quotes display the expression as written. Without quotes, Python evaluates it before print displays the result.",
           "What is the matinee total in dollars?", (*COUNTS, Field("mode", "Print style", "evaluate", ("evaluate", "quoted"))), "receipt.py"),
    2: Lab("Variables", "The counts, prices, and voucher have different names. Changing a count changes its subtotal and due, while the $5 voucher keeps its value.",
           "How much is due after the selected voucher?", (*COUNTS, VOUCHER), "named_evening.py"),
    3: Lab("Input and conversion", "Input arrives as strings. Joining the replies places the characters next to each other. Converting each reply with int gives numbers you can add.",
           "How many guests do the converted counts represent?", COUNTS, "desk.py"),
    4: Lab("Conditions", "The desk checks negative counts and empty groups before checking its eight-seat limit. Only admitted groups receive a price.",
           "Will the desk admit this group? Enter yes or no.", COUNTS, "checked_seats.py"),
    5: Lab("Loops", "The loop checks each party in order and breaks when the room is full. A party too large for the remaining seats leaves those seats free for the next party.",
           "How many guests have been seated at the chosen step?",
           (Field("groups", "Group sizes, separated by commas", "3,6,2,3,1"), Field("steps", "Maximum slips to call", "5")), "full_house.py"),
    6: Lab("Functions", "The same function answers different pricing questions with different arguments. The matinee and evening are two sales in this chapter.",
           "What is the combined cash total?",
           (Field("adults", "Evening adults", "5"), COUNTS[1], Field("voucher", "Apply evening voucher", "yes", ("no", "yes"))), "quotes.py"),
    7: Lab("Input recovery", "The desk retries the question with the invalid reply. Putting q on any reply line cancels that booking.",
           "What was the last price, or none if no price was produced?",
           (Field("replies", "Replies in order, one per line", "4\nthree\n3\nn", multiline=True),), "console_desk.py"),
    8: Lab("Lists and dictionaries", "Each booking is a dictionary. Filtering or reversing the list keeps all fields attached to the booking ID.",
           "How many seats are counted for the selected performance?",
           (Field("show", "Performance", "M", ("M", "E")), Field("order", "Card order", "as written", ("as written", "reverse"))), "door.py"),
    9: Lab("Lookup by ID", "Use the first card for each ID as the reference. An identical card is a repeat. A changed card with the same ID is a conflict.",
           "How many conflicts are in the five arrivals?", (Field("adults", "Adults on the final A1 submission", "3"),), "audit_ids.py"),
    10: Lab("CSV and validation", "A CSV reader honors quotes and Unicode. Conversion separates usable and rejected rows. Every usable row still counts at this stage, including repeat IDs.",
            "How many rows pass conversion?", (Field("csv", "Fictional sales CSV", "@sales.csv", multiline=True),), "read_sales.py"),
    11: Lab("Reconciliation", "A booking that repeats, conflicts, or exceeds capacity changes neither show counter. Every CSV row should still have one decision.",
            "How many guests are admitted across both shows?",
            (Field("scenario", "A2 child count", "1", ("1", "2")),), "closing.py"),
    12: Lab("Report files", "Export the summary to two formats and read both files back. Creating the same destination twice is refused and preserves the first export.",
            "What is the cash total in both files?",
            (Field("format", "Preview format", "both", ("both", "csv", "json")),), "export_day.py"),
    13: Lab("Modules", "Conversion, pricing, and formatting live in separate modules. Importing the helpers does not produce a receipt.",
            "What is the quoted price?", (Field("adults", "Adults", "2"), Field("children", "Children", "1"), Field("voucher", "Apply $5 voucher", "yes", ("no", "yes")), Field("show", "Performance", "M", ("M", "E"))), "quote.py"),
    14: Lab("Report comparison", "Compare the nine decisions and all three total lines. Moving the voucher moves money between performances even though the day total stays fixed.",
            "Does the complete report match? Enter yes or no.",
            (Field("scenario", "Voucher placement", "as supplied", ("as supplied", "move to matinee")),), "close_day.py"),
    15: Lab("Data modeling", "The booking checks its own field types and values. The room checks occupancy separately. A Boolean is not a valid adult count.",
            "Does the booking fit? Enter yes, no, or invalid.",
            (Field("adults", "Adults (try true to test the type)", "2"), Field("children", "Children", "1"), Field("taken", "Seats already taken", "5")), "model.py"),
    16: Lab("Boundary tests", "The application suite tests the booking model. The standalone comparison tests a separate one-expression example. A strict inequality removes the last valid seat.",
            "How many application tests will fail?",
            (Field("variant", "Capacity comparison", "inclusive", ("inclusive", "strict")),), "test_model.py"),
    17: Lab("SQLite persistence", "Write a booking, close the connection, and read it back from a fresh connection. The primary key prevents a second row with the same ID.",
            "Will reopening find the lookup ID? Enter yes or no.",
            (Field("key", "Look up a booking ID", "A1"), Field("duplicate", "Try inserting A1 again", "yes", ("yes", "no"))), "storage.py"),
    18: Lab("Transactions", "A booking can be accepted inside a transaction and still disappear when rolled back. Reopen the database before offering the last seat again.",
            "What are the matinee dollars just after reopening?",
            (Field("scenario", "Pending booking outcome", "interrupt", ("interrupt", "commit")),), "rollback_trial.py"),
    19: Lab("Command-line arguments", "The app builds an argument list for the chapter CLI. Exit 0 means a successful command or a repeat. Exit 1 is a booking refusal. Exit 2 is an argument or input error.",
            "What exit status will this command return?",
            (Field("job", "Command", "book", ("init", "book", "list", "report")),
             Field("seed", "Practice database", "one booking", ("new", "empty", "one booking", "matinee full")),
             Field("key", "Booking ID (book)", "A2"), Field("show", "Show (book)", "M"),
             Field("adults", "Adults (book)", "0"), Field("children", "Children (book)", "1"), VOUCHER), "desk.py"),
    20: Lab("Recovery and privacy", "A malformed file leaves the database empty. The operator gets a recovery instruction. The diagnostic log gets a category and leaves out the note.",
            "What is the matinee total after the selected recovery steps?",
            (Field("note", "Fictional note on the second row", "Orchid"), Field("scenario", "File sequence", "broken then corrected", ("broken then corrected", "broken only", "corrected only"))), "messages.py"),
    21: Lab("Putting it together", "The historical sales use their own database. The live demonstration uses another database. A read-only audit checks that the historical bookings survived the demonstration intact.",
            "What is the historical cash total after the demo?",
            (Field("children", "Children in the second demo booking", "1"),), "replay.py"),
}

GROUPS = ((1, 7, "Python fundamentals"), (8, 14, "From rows to reports"), (15, 21, "The working ticket desk"))


def title(number):
    heading = (CHAPTERS / f"{number:02d}" / "README.md").read_text(encoding="utf-8").splitlines()[0]
    return heading.split(" · ", 1)[1]


def default_fields(number):
    return {
        field.key: ((CHAPTERS / f"{number:02d}" / field.default[1:]).read_text(encoding="utf-8")
                    if field.default.startswith("@") else field.default)
        for field in LABS[number].fields
    }
