"""B3, Chapter 14, fig:cpr-explanations. Three ideas for one pattern and what each of them foretells."""

from _b3 import page, table
from chb.figlib import FULL, figure

ROWS = [["", "an accident", "a handle", "a memory"],
        ["equal distances", "no reason", "yes, a row", "yes, a frame"],
        ["the repeats", "the remains", "a protein sits here", "mark the pieces"],
        ["the texts between", "mean nothing", "any letters will do", "come from outside"],
        ["take one piece out", "no change", "no change", "one thing forgotten"]]


@figure("b3-14-three-explanations", size=(FULL, 1.55), aspect="auto", kind="drawing",
        alt="A table with three ideas in the columns: an accident, a handle, a memory. In the rows stand what each of them says about equal distances, about the repeats, about the texts between them, and about what happens when one piece is taken out. Only the memory foretells that the texts come from outside and that one thing is forgotten.")
def explanations(c):
    page(c, FULL, 1.55)
    table(c, 0.15, 3.7, [3.4, 2.75, 3.45, 3.55], ROWS, line=0.68)
