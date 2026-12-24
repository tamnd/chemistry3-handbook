"""T1, Chapter 4, Section 1. fig:rxb-atoms-stay. N2 + 3 H2 -> 2 NH3, counted by molecules and by atoms."""

from _t1 import GREY, arrow, page, words
from _t1_04 import card, same, tick

from chb.figlib import FULL, figure
from chb.figlib import elements
from chb.figlib import particles as pt

H = 3.3
IN, OUT = {"N2": 1, "H2": 3}, {"NH3": 2}
ATOMS = same(IN, OUT)
assert ATOMS == {"N": 2, "H": 6}


@figure("t1-04-atoms-stay", size=(FULL, H), kind="particles",
        alt="Above, the molecules: one of nitrogen and three of hydrogen on the left, four in all, an arrow, and two of ammonia on the right. Below, the atoms: two of nitrogen and six of hydrogen on the left, and the same atoms on the right, with a tick.")
def way(c):
    page(c, FULL, H)
    card(c, 0.15, 4.35, 13.3, 8.2)
    card(c, 0.15, 0.15, 13.3, 4.05)
    words(c, 0.4, 7.8, "the molecules", pos="right")
    words(c, 0.4, 3.65, "the atoms", pos="right")
    r = 0.36
    pt.molecule(c, (1.4, 6.3), "N2", r=r, turn=90)
    for k in range(3):
        pt.molecule(c, (2.75 + 0.95 * k, 6.3), "H2", r=r, turn=90)
    for k in range(2):
        pt.molecule(c, (8.7 + 1.9 * k, 6.35), "NH3", r=r)
    arrow(c, [(5.6, 6.3), (7.4, 6.3)], width=1.6)
    words(c, 2.9, 4.85, "4 molecules")
    words(c, 9.65, 4.85, "2 molecules")
    words(c, 12.4, 6.3, ["not the", "same"], colour="mutedtext")
    for x in (0.85, 7.35):
        for k in range(2):
            elements.atom(c, (x + 0.8 * k, 2.35), "N", r=r, show="mark")
        for k in range(6):
            elements.atom(c, (x + 1.55 + 0.58 * k, 2.35), "H", r=0.72 * r, show="mark")
        words(c, x + 1.9, 1.05, "2 of nitrogen, 6 of hydrogen")
    c.segment((6.0, 2.22), (6.6, 2.22), width=1.4, color=GREY)
    c.segment((6.0, 2.48), (6.6, 2.48), width=1.4, color=GREY)
    tick(c, 12.75, 2.35, 0.2)
