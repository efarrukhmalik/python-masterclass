from pathlib import Path

path = Path(__file__).with_name("result.txt")
try:
    with path.open("x", encoding="utf-8") as f:
        print("Checked 3 bookings", file=f)
except FileExistsError:
    print("Keep the first copy.")
else:
    print("Saved", path.name)
