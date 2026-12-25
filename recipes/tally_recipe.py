counts = {}
for code in ["M", "E", "M"]:
    counts[code] = counts.get(code, 0) + 1
print(counts)
