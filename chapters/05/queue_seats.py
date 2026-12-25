groups = [3, 6, 2]
free = 8
seated = 0
for group in groups:
    if group <= free:
        free = free - group
        seated = seated + group
        print("Admit", group)
    else:
        print("Decline", group)
    print("Free", free)
print("Seated", seated)
