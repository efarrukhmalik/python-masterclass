def ask_count(prompt):
    while True:
        text = input(prompt).strip()
        if text.lower() == "q":
            return None
        if text == "":
            print("Enter a count.")
            continue
        try:
            count = int(text)
        except ValueError:
            print("Use a whole number.")
            continue
        if count < 0:
            print("Use zero or more.")
            continue
        return count

adults = ask_count("Adults? ")
if adults is None:
    print("Desk closed")
else:
    children = ask_count("Children? ")
    if children is None:
        print("Desk closed")
    else:
        print("Guests", adults + children)
