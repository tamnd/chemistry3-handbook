"""B1, Chapter 7, fig:enz-deeper. One top and two valleys before it. Drawn, not measured; the difference is the 12 kJ/mol of the text."""

from _b1 import RIGHT, STRUT, WRONG, page
from _b1_07 import frame, way
from chb.figlib import FULL, figure

TOP, SHALLOW, MORE = 45, -8, 12
DEEP = SHALLOW - MORE


@figure("b1-07-deeper-hole-is-no-help", size=(FULL, 2.6), kind="graph",
        alt="Two profiles that begin at the same height, go through a valley and then over the same top. The green one has the shallower valley. The red "
            "one has a valley that is deeper by 12 kilojoules per mole, and its climb to the top is longer by the same amount.")
def draw(c):
    page(c, FULL, 2.6)
    def at(x, e):
        return 1.3 + x, 2.95 + 0.06 * e
    frame(c, 0.5, 0.75, 12.6, 5.55)
    for e, colour, width in ((DEEP, WRONG, 2.2), (SHALLOW, RIGHT, 2.2)):
        c.path(way([(0.5, 0), (3.4, e), (6.6, TOP), (10.6, -18)], at), color=colour, width=width)
    c.segment(at(0, 0), at(0.5, 0), color="ink", width=1.6)
    c.label(at(0.25, 0), r"\mathrm{E + S}", pos="above", gap=4)
    c.segment(at(6.6, TOP), at(11.5, TOP), color="muted", width=0.7, dash="dotted")
    for x, e, colour, words in ((8.9, SHALLOW, RIGHT, "the hill"), (10.95, DEEP, WRONG, "the longer hill")):
        c.segment(at(3.4, e), at(x + 0.2, e), color="muted", width=0.7, dash="dotted")
        c.arrow(at(x, e), at(x, TOP), color=colour, width=1.3, both=True)
    c.text(at(9.0, 24), STRUT + "the hill", pos="right", color=RIGHT, gap=2)
    c.text(at(11.05, 24), STRUT + "longer", pos="right", color=WRONG, gap=2)
    c.arrow(at(3.4, SHALLOW), at(3.4, DEEP), color="ink", width=1.1, both=True)
    c.text(at(3.3, DEEP - 1), STRUT + "12 kJ/mol", pos="below", gap=3)
    c.text(at(6.6, TOP), STRUT + "the same top", pos="above", gap=4)
