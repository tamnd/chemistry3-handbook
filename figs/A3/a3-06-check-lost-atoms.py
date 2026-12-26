"""A3, Chapter 6, fig:flm-check-lost. Two flames with the same calcium. In the right one phosphate keeps it in grains."""

from _a3 import ANALYTE, DISTURB, hatch, page
from _a3_06 import STEEL, atom, burner, flame, words

from chb.figlib import FULL, figure

H = 3.1
HEIGHTS = (2.15, 2.95, 3.75, 4.75, 5.7)
FREE = ((-0.25, 4.55), (0.2, 4.75), (-0.05, 5.0), (0.35, 4.35), (-0.4, 4.9), (0.1, 4.3))


@figure("a3-06-check-lost-atoms", size=(FULL, H), kind="particles",
        alt="Two flames over burners, with five heights marked 1 to 5. In the left flame, for calcium alone, there are six free atoms at height 4. In the right flame, for calcium with phosphate, "
            "there is one free atom at height 4, and two hatched grains with the other five atoms in them stand at the same height.")
def lost(c):
    page(c, FULL, H)
    for x, name in ((4.0, "calcium alone"), (9.6, "calcium with phosphate")):
        burner(c, x, 1.55, 0.6, 0.6)
        flame(c, x, 1.55, 2.6, 5.0, core=False)
        words(c, x, 0.35, name)
        c.circle((x, 2.1), 0.2, n=24, fill="white", color=ANALYTE, width=0.9)
        atom(c, x, 2.1, 0.08)
    for dx, y in FREE:
        atom(c, 4.0 + dx, y, 0.1)
    for x0, y0 in ((9.05, 4.3), (9.6, 4.75)):
        hatch(c, x0, y0, x0 + 0.62, y0 + 0.5, DISTURB, 0.16)
    for x, y in ((9.2, 4.45), (9.5, 4.65), (9.75, 4.9), (9.95, 5.1), (10.08, 4.87)):
        atom(c, x, y, 0.1)
    atom(c, 9.95, 4.45, 0.1)
    for k, y in enumerate(HEIGHTS):
        c.path([(0.9, y), (2.35, y)], color=STEEL, width=0.6, dash="dotted")
        words(c, 0.6, y, str(k + 1), color="mutedtext")
    words(c, 0.35, 6.9, "step", pos="right", color="mutedtext")
    c.arrow((13.1, 4.75), (11.2, 4.75), color="ink", width=1.0)
    words(c, 13.3, 5.25, "the light goes here", pos="left")
    atom(c, 6.0, 6.9, 0.1)
    words(c, 6.2, 6.9, "calcium", pos="right")
