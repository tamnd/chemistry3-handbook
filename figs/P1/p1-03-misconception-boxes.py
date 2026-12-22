"""P1, Chapter 3, fig:lim-misconception-boxes. One box before the reaction, and four offers for the box after it."""

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"

LEFT, RIGHT = {"H2": 2, "O2": 1}, {"H2O": 2}
BEFORE = {"H2": 4, "O2": 3}
ONCE = {"H2O": 2, "H2": 2, "O2": 2}
PEROXIDE = {"H2O2": [("O", -0.42, 0), ("O", 0.42, 0), ("H", -0.85, 0.62), ("H", 0.85, -0.62)]}
OFFERS = (("A", {"H2O": 4}, 4), ("B", ONCE, 9), ("C", {"H2O": 4, "O2": 1}, 12), ("D", {"H2O2": 3, "H2": 1}, 7))
assert ch.react(BEFORE, LEFT, RIGHT) == OFFERS[2][1]
for _offer in (ONCE, OFFERS[2][1], OFFERS[3][1]):
    ch.conserved(BEFORE, _offer)
assert 2 * BEFORE["O2"] - 4 == 2                                        # box A has lost two atoms of oxygen

ALT = ("Five boxes. Before: four molecules of hydrogen and three of oxygen. After, box A: four molecules of water. Box B: "
       "two of water, two of hydrogen and two of oxygen. Box C: four of water and one of oxygen. Box D: three molecules with "
       "two atoms of hydrogen and two of oxygen each, and one of hydrogen.")


@figure("p1-03-misconception-boxes", size=(FULL, 2.7), alt=ALT, kind="particles")
def misconception_boxes(c):
    r, w, h = 0.32, 4.3, 2.7
    ch.fill(c, ch.box(c, 0, 1.2, 4.0, 5.0), BEFORE, r=r, seed=3, gap=0.25)
    c.text((2.0, 5.35), "before")
    c.arrow((4.15, 3.1), (4.95, 3.1), width=1.2)
    for i, (name, contents, seed) in enumerate(OFFERS):
        x, y = 5.6 + (i % 2) * (w + 0.75), 3.35 * (1 - i // 2)
        ch.fill(c, ch.box(c, x, y, x + w, y + h), contents, r=r, seed=seed, gap=0.25, shapes=PEROXIDE)
        c.text((x - 0.3, y + h - 0.2), f"\\textbf{{{name}}}")
