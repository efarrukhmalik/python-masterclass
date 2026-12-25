def convert(row):
    if None in row or None in row.values():
        raise ValueError("width")
    key = row["id"].strip()
    show = row["show"].strip()
    if not key or show not in ("M", "E"):
        raise ValueError("identity")
    try:
        a = int(row["adults"])
        c = int(row["children"])
    except ValueError:
        raise ValueError("number") from None
    if a < 0 or c < 0 or a + c == 0:
        raise ValueError("count")
    flag = row["voucher"].strip().lower()
    if flag not in ("yes", "no"):
        raise ValueError("voucher")
    return {"id": key, "show": show,
            "adults": a, "children": c,
            "voucher": flag == "yes",
            "note": row["note"]}
