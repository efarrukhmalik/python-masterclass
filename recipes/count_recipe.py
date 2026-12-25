def read_count():
    while True:
        text = input("Count or Enter to stop? ").strip()
        if not text:
            return None
        try:
            value = int(text)
        except ValueError:
            print("Use digits.")
            continue
        if value >= 0:
            return value
        print("Use zero or more.")

print(read_count())
