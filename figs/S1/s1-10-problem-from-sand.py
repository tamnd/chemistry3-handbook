"""S1, Chapter 10, fig:frm-problem-from-sand. Problem: which thing began as sand?"""

from _s1 import page, thing
from _s1_10 import cards

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-10-problem-from-sand", size=(FULL, 2.1), kind="drawing",
        alt="Four cards with letters. A: a paper book. B: a drinking glass. C: a wooden spoon. D: a cup of clay.")
def problem_from_sand(c):
    page(c, FULL, 2.1)
    a, b, d, e = cards(c, 2.1, ("A", "B", "C", "D"))
    thing(a.sub((0, 0.2), 0.95), "book", "paper")
    thing(b.sub(s=1.3), "glass", "glass")
    thing(d.sub(s=1.05), "spoon", "wood")
    thing(e.sub((-0.15, 0.1), 1.05), "cup", "pottery")
