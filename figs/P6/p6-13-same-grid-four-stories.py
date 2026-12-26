"""P6, Chapter 13, fig:nei-four-stories. A table of the four stories of the chapter."""

from _p6_13 import FULL, GREY, MANY, SMALL, STORE, cell, page, words
from chb.figlib import figure


@figure("p6-13-same-grid-four-stories", size=(FULL, 2.9), kind="drawing",
        alt="A table with four rows. Magnet: dark is up, light is down, the price is a turned neighbour, one sees a magnet up to "
            "one temperature. Fluid: a molecule, an empty place, the lost pull, a line in the tube. Surface: a molecule sits there, "
            "a free place, the bonus, a filling over a small range. Thread: wound, loose, the dear start, a helix that melts fast.")
def f(c):
    page(c, FULL, 2.9)
    xs = (2.75, 5.0, 7.0, 9.6)
    for x, s in zip(xs, ("dark", "light", "neighbours", "what one sees")):
        words(c, x, 6.85, s, pos="right", color=STORE)
    c.segment((0.2, 6.45), (13.3, 6.45), color=STORE, width=0.8)
    rows = (("magnet", "up", "down", "like each other", ("a magnet up to", "one temperature")),
            ("fluid", "molecule", "empty", "pull", ("a line in the tube", "up to the top")),
            ("surface", "molecule", "free place", "give a bonus $b$", ("it fills over a small", "range of pressure")),
            ("thread", "wound", "loose", "save a start $a$", ("the helix melts fast,", "but without a corner")))
    for i, (name, one, two, price, look) in enumerate(rows):
        y = 5.65 - 1.55 * i
        words(c, 0.2, y + 0.42, name, pos="right", color=MANY)
        for k in range(4):
            m = {0: "DDLD", 1: "DDDL", 2: "DLDD", 3: "LDDL"}[i][k] == "D"
            cell(c, 0.22 + 0.42 * k, y - 0.42, 0.42, m)
        for x, s in zip(xs, (one, two, price)):
            words(c, x, y, s, pos="right", size=SMALL)
        for k, s in enumerate(look):
            words(c, xs[3], y + 0.23 - 0.46 * k, s, pos="right", size=SMALL)
        if i < 3:
            c.segment((0.2, y - 0.77), (13.3, y - 0.77), color=GREY, width=0.3)
