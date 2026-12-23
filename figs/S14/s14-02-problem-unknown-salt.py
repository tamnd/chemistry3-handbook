"""S14, Chapter 2, fig:giv-problem-unknown-salt. The two kinds of ions in a white salt."""

from _s14_02 import STRUT, atom, page

from chb.figlib import figure


@figure("s14-02-problem-unknown-salt", size=(4.75, 1.55), kind="particles",
        alt="Two ions. The first has 12 protons and the rings 2, 8. The second has 17 protons and the rings 2, 8, 8.")
def problem_unknown_salt(c):
    page(c, 4.75, 1.55)
    atom(c, 3.3, 2.3, "12+", (2, 8), first=0.55, step=0.42, r=0.09)
    atom(c, 8.4, 2.3, "17+", (2, 8, 8), first=0.55, step=0.42, r=0.09)
    c.text((3.3, 0.4), STRUT + "first ion")
    c.text((8.4, 0.4), STRUT + "second ion")
