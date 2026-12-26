"""B3, Chapter 12, fig:pcr-stands-heat. Two enzymes in the same wave of heat. Invented: the first keeps 1 percent of its work in each cycle, the second 97 percent."""

from _b3 import GREY, PROTEIN, WRONG, note
from _b3_01 import plot, words
from _b3_12 import page
from chb.figlib import FULL, figure


@figure("b3-12-enzyme-that-stands-heat", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="The work that is left of two enzymes against the cycle, from 0 to 30. One falls to zero after the first cycle. The other one falls slowly, and after thirty cycles about four tenths are left.")
def stands_heat(c):
    page(c, FULL, 2.3)
    at = plot(c, 2.0, 1.15, 8.6, 3.9, (0, 30), (0, 1.0), [0, 10, 20, 30], [0, 0.5, 1], "cycles behind it", "share of the enzyme that still works")
    for keep, ink in ((0.01, WRONG), (0.97, PROTEIN)):
        c.path([at(n, keep**n) for n in range(31)], color=ink, width=1.8)
        for n in range(0, 31, 1 if keep < 0.5 else 5):
            if n < 3 or keep > 0.5:
                c.circle(at(n, keep**n), 0.08, fill=ink, color=ink)
    words(c, 10.8, at(30, 0.97**30)[1], "from a hot spring", "right", PROTEIN)
    words(c, at(2, 0)[0] + 0.1, at(0, 0.1)[1], "from a place with mild warmth", "right", WRONG)
    note(c, 13.4, 5.4)
