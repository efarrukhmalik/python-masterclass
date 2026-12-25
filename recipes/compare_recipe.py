expected = ["A1", "B1", "A2"]
actual = ["A1", "B1"]
for i, pair in enumerate(zip(expected, actual), 1):
    left, right = pair
    if left != right:
        print("Different entry", i)
        break
else:
    if len(expected) != len(actual):
        print("Check length", len(expected), len(actual))
    else:
        print("Match")
