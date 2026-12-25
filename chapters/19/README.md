# Hour 19 · Build a Command-Line Interface

Run from this directory in a fresh working copy. Use python3 on macOS.

```sh
python desk.py --help
python desk.py init
python desk.py book A1 M 4 3
python desk.py list
python desk.py report
```

Initialize only once per database. For another rehearsal choose a new --db name before the command.

## Application brief

Offer init, book, list and report through a guided command builder. Preview argument values without executing user-supplied shell strings.

## Acceptance check

An accepted booking and repeat return 0. Capacity and conflict return 1. Invalid arguments return 2. Support filenames with spaces.

DEMO.txt shows the automated demonstration with simulated replies. PANELS.md preserves the teaching examples, including intentional failures and intermediate edits. The runnable files here are assembled solutions.
