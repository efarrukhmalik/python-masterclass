# Hour 05 · Repeat Without Retyping

These are the teaching panels in reading order. Some intentionally fail. Use the assembled Python files for working versions.

## line_up.py   /   full file

```text
groups = [3, 6, 2]
for group in groups:
    print("Request", group)
print("End of line")
```

## Expected output

```text
Request 3
Request 6
Request 2
End of line
```

## Replacement line   /   no requests

```text
groups = []
```

## Expected output

```text
End of line
```

## queue_seats.py   /   full file

```text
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
```

## Expected output

```text
Admit 3
Free 5
Decline 6
Free 5
Admit 2
Free 3
Seated 5
```

## Deliberate mistake   /   insert inside else

```text
        free = free - group
```

## Expected output

```text
Admit 3
Free 5
Decline 6
Free -1
Decline 2
Free -3
Seated 3
```

## Excerpt   /   temporary check inside the loop

```text
    print("Room check", seated + free)
```

## Replacement line   /   one performance

```text
groups = [3, 6, 2, 3, 1]
```

## full_house.py   /   full answer

```text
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
```

## Expected output   /   final lines

```text
Seated 8
Parties declined 1
```
