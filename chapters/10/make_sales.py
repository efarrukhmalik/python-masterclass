from pathlib import Path
text = """
id,show,adults,children,voucher,note
A1,M,4,3,no,"Lee, Sam"
B1,E,5,3,yes,Balcony
A1,M,4,3,no,"Lee, Sam"
A1,M,4,3,yes,"Lee, Sam"
B2,E,1,0,no,Late
A2,M,0,1,no,Café
C1,M,two,0,no,Call
C2,E,1,0,maybe,Check
C3,M,0,0,no,Blank
""".strip()
path = Path(__file__).with_name("sales.csv")
with path.open("x", encoding="utf-8") as f:
    print(text, file=f)
