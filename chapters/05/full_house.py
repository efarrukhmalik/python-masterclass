groups = [3, 6, 2, 3, 1]
free = 8
seated = 0
declined = 0
for group in groups:
    if group <= free:
        free = free - group
        seated = seated + group
        print("Admit", group)
    else:
        declined = declined + 1
        print("Decline", group)
    print("Free", free)
    if free == 0:
        break
print("Seated", seated)
print("Parties declined", declined)
