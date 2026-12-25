# Python Masterclass at Lantern Hall

**Farrukh Malik · 21 Hour Mastery Series**

Learn Python at the fictional Lantern Hall ticket desk. Each of the 21 interactive labs gives you a scenario, editable inputs, a prediction to check, the Python result, and the corresponding book source. Start with a receipt and work through CSV reports, tests, SQLite, and the capstone.

## Download and start

1. On the GitHub repository, choose **Code → Download ZIP**, then extract the entire archive.
2. Install [Python 3.10 or newer](https://www.python.org/downloads/) if needed. The app uses the standard library and works offline.
3. On **Windows**, double-click `Start-Masterclass.bat`. On **macOS** or **Linux**, open Terminal in the extracted folder and run `python3 -B app.py`.

The launcher opens the chapter index in your browser. If the browser stays closed, open the local address printed in the terminal. Choose any hour from the index, or open one directly from the terminal.

```sh
python -B app.py --chapter 21
```

Use `python3` on macOS and Linux. Press **Ctrl+C** in the terminal to stop the app. In a lab, use **Reset** to restore the supplied inputs. Each run uses a fresh temporary workspace. On Hour 12, use the download buttons to save your CSV and JSON reports.

## Try the original console examples

From the extracted project root on Windows PowerShell run

```sh
python run_chapter.py 1
python run_chapter.py 21
python run_chapter.py all
```

On macOS Terminal use

```sh
python3 run_chapter.py 1
python3 run_chapter.py 21
python3 run_chapter.py all
```

The runner uses temporary copies. It feeds sample answers to interactive scripts, compares the output with each DEMO.txt and removes its temporary data on exit. Typed responses are listed before the prompts because redirected input does not echo keystrokes. Test timing is omitted. Chapter 19 and 21 each deliberately exercise a refusal with status 1.

To edit code, keep data or enter your own answers, open a chapter and follow its README.md. Run commands from that chapter’s folder. Copy it first when trying a new database or changing sample inputs. The recipes folder contains four optional standalone programs from the back of the book.

## Chapter guide

| Hour | Lesson | Check |
| --- | --- | --- |
| [01](chapters/01/README.md) | Print Your First Receipt | Four adults and three children cost $66. Five and three with one voucher cost $73. |
| [02](chapters/02/README.md) | Give Your Numbers Names | Changing four adults to five adds $12. Changing a count must never change the voucher. |
| [03](chapters/03/README.md) | Ask the Person at the Desk | With 4 and 3, text joining gives 43 and arithmetic gives 7. The price is $66. |
| [04](chapters/04/README.md) | Decide Who Fits | Reject negative and empty groups. Seven and eight fit. Nine never receives a price. |
| [05](chapters/05/README.md) | Repeat Without Retyping | For 3,6,2,3,1 seat eight guests, turn away one party and leave the final slip uncalled. |
| [06](chapters/06/README.md) | Give One Job to a Function | Show $78 before the evening voucher, $73 after, and $139 combined with the first sale. |
| [07](chapters/07/README.md) | Recover from Bad Input | A bad child count never loses the adult count. Zero adults with two children costs $12. Quitting prints no price. |
| [08](chapters/08/README.md) | Organize a Performance | M has A1 and A2. E has B1. Each performance has eight guests. |
| [09](chapters/09/README.md) | Find a Booking Fast | Five arrivals give three accepted cards, one repeat and one conflict. Original A1 keeps four adults. |
| [10](chapters/10/README.md) | Read a Real CSV File | Read nine rows. Keep the quoted comma and Café. Six usable plus three rejected. Do not deduplicate yet. |
| [11](chapters/11/README.md) | Make the Numbers Reconcile | The original has 16 guests and $145. The two-child A2 trial leaves 15 guests and $139. |
| [12](chapters/12/README.md) | Write a Report You Can Reopen | CSV and JSON both match $72 and $73 by show. A repeated destination never overwrites. |
| [13](chapters/13/README.md) | Split the Program into Modules | The sample quote is $25. Preview includes an empty evening. Importing helpers emits nothing. |
| [14](chapters/14/README.md) | Build the Closing Report | A clean run matches expected.txt. A moved voucher fails the check even when the daily dollars agree. |
| [15](chapters/15/README.md) | Design the Ticket Desk | A group of three fits at five taken and fails at six. Boolean counts are invalid. |
| [16](chapters/16/README.md) | Test the Boundaries | The restored suite passes. A strict less-than comparison loses the final seat and the named test catches it. |
| [17](chapters/17/README.md) | Store Bookings in SQLite | A1 survives with $66. The missing Z9 lookup returns None. Never replace an earlier database. |
| [18](chapters/18/README.md) | Keep the Last Seat Safe | The interruption leaves A1 and $66. A2 then fills the last seat. The evening stays empty. |
| [19](chapters/19/README.md) | Build a Command-Line Interface | An accepted booking and repeat return 0. Capacity and conflict return 1. Invalid arguments return 2. Support filenames with spaces. |
| [20](chapters/20/README.md) | Make Failures Understandable | The failed input leaves zero bookings. The corrected file gives $72. The note Orchid stays out of the log. |
| [21](chapters/21/README.md) | Run Lantern Hall | Historical report matches twelve lines, three rows, 16 guests and $145. Demo has two bookings and $72. An audit after the demo must still pass. |

## Project files

- `app.py` and `apps/` contain the local browser application and its chapter labs.
- `chapters/` contains the original runnable examples, fictional fixtures, transcripts, and book panels. Panels include intentional errors and intermediate edits.
- `recipes/` contains standalone practice programs from the book.
- `run_chapter.py`, `test_integration.py`, and `tests/` check the supplied examples and the interactive application.

## Verify the examples and app

From the project root on Windows run

```sh
python -B run_chapter.py all
python -B test_integration.py
python -B -m unittest discover -s tests -v
```

Use `python3` on macOS and Linux. The first command compares all 21 console demos against the supplied transcripts. The integration checks cover the historical and live practice desks. The app tests start a local server, exercise all 21 labs through their browser routes, and check alternate inputs and recovery.
