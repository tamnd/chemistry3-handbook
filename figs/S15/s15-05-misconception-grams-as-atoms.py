"""S15, Chapter 5, fig:pct-grams-as-atoms. The formula from the numbers of grams has another slip than the dish."""

from _s15 import COUNTS, MARK, page
from _s15_05 import slip, slip_of, words

from chb.figlib import FULL, figure

WRONG, RIGHT = slip_of({"C": 6, "H": 1, "O": 8}), slip_of({"C": 1, "H": 2, "O": 1})
assert [p for _, p in WRONG + RIGHT] == ["35.8", "0.5", "63.7", "40.0", "6.7", "53.3"]


@figure("s15-05-misconception-grams-as-atoms", size=(FULL, 1.9), kind="drawing",
        alt="Three slips. Left, the slip of C6HO8: C 35.8, H 0.5, O 63.7 percent. Middle, the slip of dish A: C 40.0, H 6.7, O 53.3 percent. Right, the slip of CH2O: C 40.0, H 6.7, O 53.3 percent. "
            "Left and middle are not equal, middle and right are.")
def f(c):
    page(c, FULL, 1.9)
    for x, rows, tex, below in ((2.0, WRONG, r"\mathrm{C_6HO_8}", "from the grams"), (11.3, RIGHT, r"\mathrm{CH_2O}", "from the moles")):
        c.label((x, 4.35), tex, pos="center", size="large")
        slip(c, x, 3.85, rows, w=2.7)
        words(c, x, 1.55, below)
    words(c, 6.65, 4.35, "dish A")
    slip(c, 6.65, 3.85, RIGHT, w=2.7)
    c.label((4.33, 2.9), r"\neq", pos="center", color=COUNTS, size="Large")
    c.label((8.98, 2.9), "=", pos="center", color=MARK, size="Large")
    words(c, 4.33, 0.75, "not the same slip", color=COUNTS)
    words(c, 8.98, 0.75, "the same slip", color=MARK)
