"""P3, Chapter 13, fig:sqz-count-molecules. Four become two, and two become two."""

from _p3_13 import GREY, LEAF, page, words

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

COLOURS = "real"


@figure("p3-13-count-molecules", size=(FULL, 2.4), kind="particles",
        alt="On the left one molecule of nitrogen and three of hydrogen become two of ammonia: four become two, and the "
            "difference is minus two. On the right carbon monoxide and water become carbon dioxide and hydrogen: two become "
            "two, and the difference is zero.")
def count_molecules(c):
    page(c, FULL, 2.4)
    c.segment((6.75, 0.5), (6.75, 5.7), color="light", width=0.9)
    pt.molecule(c, (0.95, 4.6), "N2", r=0.3, show="none")
    for k in range(3):
        pt.molecule(c, (0.95, 3.7 - 0.72 * k), "H2", r=0.3, show="none")
    c.arrow((2.1, 3.4), (3.6, 3.4), color=LEAF, width=1.5)
    for y in (4.15, 2.75):
        pt.molecule(c, (5.0, y), "NH3", r=0.3, show="none")
    for x, a, b in ((0.95, "4", "2"), (7.75, "2", "2")):
        words(c, (x, 1.35), a, size="Large")
        words(c, (x + (4.05 if a == "4" else 4.4), 1.35), b, size="Large")
    c.text((2.85, 1.35), "$\\Delta\\nu = -2$", color=LEAF)
    c.text((10.0, 1.35), "$\\Delta\\nu = 0$", color=GREY)
    pt.molecule(c, (7.75, 4.15), "CO", r=0.3, show="none")
    pt.molecule(c, (7.75, 2.75), "H2O", r=0.3, show="none")
    c.arrow((9.1, 3.4), (10.6, 3.4), color=GREY, width=1.5)
    pt.molecule(c, (12.15, 4.15), "CO2", r=0.3, show="none")
    pt.molecule(c, (12.15, 2.75), "H2", r=0.3, show="none")
    words(c, (2.95, 0.6), "pressure moves it", color=LEAF)
    words(c, (10.0, 0.6), "pressure does not", color=GREY)
