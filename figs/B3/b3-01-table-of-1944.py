"""B3, Chapter 1, fig:tfp-table-of-1944. The tests in short form. Lines 1 to 4 after the page of an encyclopaedia, line 5 after the abstract of the paper."""

from _b3 import RIGHT, WRONG, cross, hook, page
from _b3_01 import words
from chb.figlib import FULL, figure

ROWS = (("enzymes that cut protein", "+", "the liquid still works", "protein is out"), ("an enzyme that cuts RNA", "+", "the liquid still works", "RNA is out"),
        ("an extract that cuts DNA", "-", "the liquid is dead", "points at DNA"), ("shares of C, H, N and P", "", "as in DNA", "points at DNA"),
        ("search for protein, fat, sugars", "", "none found", "not much of them"))


@figure("b3-01-table-of-1944", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A table with five tests. Enzymes for protein and for RNA leave the liquid at work, so protein and RNA are out. An extract that cuts DNA kills it, and this points at DNA. The shares of the elements are as in DNA. A search for protein, fat and sugars finds none.")
def table_of_1944(c):
    page(c, FULL, 2.2)
    top, line = 5.35, 0.85
    for x, t in ((0.3, "what was done"), (6.1, "what was seen"), (10.4, "what it says")):
        words(c, x, top, t, "right", "mutedtext")
    c.segment((0.2, top - 0.35), (13.4, top - 0.35), width=1.0)
    for j, (test, mark, seen, says) in enumerate(ROWS):
        y = top - (j + 0.95) * line
        words(c, 0.3, y, test, "right")
        if mark == "+":
            hook(c, 6.35, y, 0.17)
        elif mark:
            cross(c, 6.35, y, 0.14)
        words(c, 6.8 if mark else 6.1, y, seen, "right")
        words(c, 10.4, y, says, "right", {"+": RIGHT, "-": WRONG}.get(mark, "ink"))
        c.segment((0.2, y - line / 2), (13.4, y - line / 2), color="#D5D9DE", width=0.6)
