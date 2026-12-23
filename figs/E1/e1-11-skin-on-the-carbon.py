"""E1, Chapter 11, fig:led-skin-on-the-carbon. The layer on the carbon side of a new cell and of an old one."""

from _e1 import METAL, page
from _e1_11 import LIQUID, box, carbon, lithium, words

from chb.figlib import FILL, FULL, figure, tint

SKIN = "#B45309"
TOTAL = 9
# the cell, the thickness of the skin, ions held in it, ions in the rooms
CELLS = (("a new cell", 0.28, 1, 7), ("an old cell", 0.85, 4, 4))
assert all(a + b + 1 == TOTAL for _, _, a, b in CELLS)


@figure("e1-11-skin-on-the-carbon", size=(FULL, 2.2), kind="particles",
        alt="Two pictures of the edge of the carbon side. New cell: a thin brown skin with one lithium ion caught in it, seven ions in the carbon and one "
            "that crosses. Old cell: a thick skin with four ions caught in it, only four in the carbon, and one that crosses.")
def skin(c):
    page(c, FULL, 2.2)
    for k, (name, thick, caught, free) in enumerate(CELLS):
        x, y0, y1 = 0.2 + 6.9 * k, 1.0, 4.75
        words(c, x + 3.05, 5.2, name)
        box(c, x + 2.9, y0, x + 6.1, y1, fill=LIQUID, color=None)
        rooms = carbon(c, x, y0, x + 2.9, y1, sheets=4)
        box(c, x + 2.9, y0, x + 2.9 + thick, y1, fill=tint(SKIN, 0.6), color=SKIN, width=0.8, layer=FILL)
        for i in range(free):
            lithium(c, (x + 0.6 + 1.15 * (i // 4) + 0.12 * (i % 2), rooms[i % 4]), 0.18)
        for i in range(caught):
            lithium(c, (x + 2.9 + thick * (0.5 if caught == 1 else 0.33 + 0.36 * (i % 2)), y0 + (1.0 if caught == 1 else (0.4, 1.15, 1.75, 3.3)[i])), 0.13)
        yy = rooms[2]
        lithium(c, (x + 5.45, yy), 0.18)
        c.arrow((x + 5.2, yy), (x + 2.35, yy), color=METAL, width=1.4)
        words(c, x + 1.45, 0.5, "carbon")
        words(c, x + 2.9 + thick / 2, 0.5, "skin")
        words(c, x + 5.2, 0.5, "liquid")
