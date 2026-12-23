"""O1, Chapter 8, fig:sub-make-it-leave. OH does not leave with the pair. With a proton on it, it leaves as water."""

from _o1 import both, cross
from _o1_08 import CENTRE, OUT, WRONG, mark, page, state, step, tint, words

from chb.figlib import FULL, figure

ACID = step("tertiary-alcohol-leaves-as-water")


@figure("o1-08-make-it-leave", size=(FULL, 2.75), kind="mechanism",
        alt="Above, with a red cross: 2-methylpropan-2-ol to a cation and a hydroxide ion, which does not happen. Below: a pair of the oxygen atom of the alcohol goes to a proton of an "
            "oxonium ion. Now the oxygen atom has a plus sign and two hydrogen atoms, and water leaves with the pair of the bond. The flat cation and water are left.")
def make_it_leave(c):
    page(c, FULL, 2.75)
    y = 6.1
    c.label((2.0, y), r"\mathrm{(CH_3)_3C{-}OH}", pos="center")
    c.path([(3.6, y), (5.2, y)], color="ink", width=0.8, arrow="->")
    cross(c, 4.35, y, 0.2)
    c.label((6.6, y), r"\mathrm{(CH_3)_3C^+}", pos="center", box=(2.0, 0.4))
    c.label((8.0, y), "+", pos="center")
    c.label((8.75, y), r"\mathrm{HO^-}", pos="center", color=OUT)
    words(c, 9.4, y, "a strong base goes out", WRONG, "right")
    c.segment((0.2, 5.3), (13.2, 5.3), color=tint("ink", 0.7), width=0.6)
    y = 2.9
    d, at = state(c, ACID, 1, 0.2, y)
    mark(c, at(6), OUT, 0.32)
    mark(c, at(2), CENTRE, 0.26)
    both(c, (4.75, y - 0.1), 0.6)
    d, at = state(c, ACID, 2, 5.75, y - 0.1)
    mark(c, at(6), OUT, 0.32)
    mark(c, at(2), CENTRE, 0.26)
    both(c, (8.55, y - 0.1), 0.6)
    d, at = state(c, ACID, 3, 9.6, y - 0.1)
    mark(c, at(6), OUT, 0.32)
    mark(c, at(2), CENTRE, 0.26)
    for x, t in ((2.3, "a proton comes to O"), (7.0, "water leaves"), (11.3, "a cation and water")):
        words(c, x, 0.55, t)
