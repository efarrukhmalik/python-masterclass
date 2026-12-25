from pathlib import Path

home = Path(__file__).parent
path = home / "history_01" / "decisions.txt"
lines = path.read_text(encoding="utf-8").splitlines()
trial = lines.copy()
trial[9] = "M 8 seats $67"
trial[10] = "E 8 seats $78"
print("Same last line", trial[-1] == lines[-1])
for i, line in enumerate(trial):
    if line != lines[i]:
        print(i + 1, lines[i], "became", line)
