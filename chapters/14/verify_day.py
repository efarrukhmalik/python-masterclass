from pathlib import Path
from close_day import close

home = Path(__file__).parent
source = home / "sales.csv"
reference = home / "expected.txt"
text = reference.read_text(encoding="utf-8")
expected = text.splitlines()
actual = close(source)
print("Matches", actual == expected)
