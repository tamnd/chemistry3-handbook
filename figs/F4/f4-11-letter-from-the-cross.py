"""F4, Chapter 11, fig:han-cross. L-alanine as a cross: hydrogen stands at the side and comes toward the reader."""

import numpy as np
from _f4_06 import cross
from _f4_11 import BAD, around, badge, order, page, turns

from chb.figlib import WIDE, figure

COLOURS = "real"
UP, DOWN, LEFT, RIGHT = (0, 1, -0.6), (0, -1, -0.6), (-1, 0, 0.6), (1, 0, 0.6)


@figure("f4-11-letter-from-the-cross", size=(WIDE, 1.85), aspect="auto", kind="drawing",
        alt="The Fischer cross of L-alanine with COOH above, CH3 below, NH2 at the left and H at the right. From 1 over 2 to 3 the way goes "
            "with the clock. H comes toward you, so the answer is turned round, and the letter is S.")
def from_the_cross(c):
    page(c, WIDE, 1.85)
    o = np.array([3.0, 2.45])
    where = {"COOH": UP, "CH3": DOWN, "NH2": LEFT, "H": RIGHT}
    names = order(tuple(where))
    assert names == ["NH2", "COOH", "CH3", "H"] and turns([where[k] for k in names]) == "S"
    cross(c, o, [("NH2", "H")], "COOH", "CH3", arm=1.15, step=1.15)
    for name, q in (("NH2", (-1.25, 0.36)), ("COOH", (-0.4, 1.17)), ("CH3", (-0.4, -1.17)), ("H", (1.15, 0.36))):
        badge(c, o + q, names.index(name) + 1)
    around(c, o, (180, 90, -90), True, 0.55, color="#64748B")
    for y, words, colour in ((3.75, "from 1 over 2 to 3: with the clock", "ink"), (2.95, "but 4 comes toward you", "ink"),
                             (2.15, "so turn the answer round", "ink")):
        c.text((4.9, y), words, pos="right", color=colour)
    c.text((4.9, 1.3), r"\emph{\textbf{S}}", pos="right", color=BAD)
