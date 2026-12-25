import csv
import logging
from intake import BadFile, load_day

log = logging.getLogger("lantern")

def attempt(db, path):
    try:
        return load_day(db, path)
    except FileNotFoundError:
        reason = "missing"
        action = "Check the input filename."
    except PermissionError:
        reason = "permission"
        action = "Choose a readable file."
    except UnicodeDecodeError:
        reason = "encoding"
        action = "Export a UTF-8 copy."
    except csv.Error:
        reason = "quoting"
        action = "Check the CSV quotes."
    except BadFile as problem:
        reason = str(problem)
        action = "Check the six columns."
    log.warning("input %s", reason)
    print(action)
    return None
