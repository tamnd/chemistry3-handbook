"""E1, Chapter 8, fig:lau-dose. The dose of an invented powder for three kinds of water, with the part for the dirt and the part for the water."""

from _e1 import page, tint
from _e1_08 import STRUT

from chb.figlib import FULL, figure

DIRT = 40
DOSE = (("soft water", 55), ("medium water", 75), ("hard water", 100))
assert [d - DIRT for _, d in DOSE] == [15, 35, 60] and DIRT > 55 / 2


@figure("e1-08-dose-by-water", size=(FULL, 1.75), kind="graph",
        alt="Three bars of an invented dose table: 55 grams for soft, 75 for medium and 100 for hard water. In each, 40 grams are for the dirt. The rest, "
            "15, 35 and 60 grams, is for the calcium of the water.")
def dose(c):
    page(c, FULL, 1.75)
    x0, k = 2.7, 0.087
    c.text((x0 + k * DIRT / 2, 4.1), STRUT + "for the dirt")
    c.text((x0 + k * (DIRT + 30), 4.1), STRUT + "for the water")
    for i, (name, d) in enumerate(DOSE):
        y = 3.35 - 1.12 * i
        c.text((x0 - 0.15, y), STRUT + name, pos="left", gap=0)
        for a, b, colour in ((0, DIRT, "#0F6868"), (DIRT, d, "#1D4ED8")):
            c.path([(x0 + k * a, y - 0.33), (x0 + k * b, y - 0.33), (x0 + k * b, y + 0.33), (x0 + k * a, y + 0.33)], closed=True, color=colour, width=0.9,
                   fill=tint(colour, 0.7))
            c.text((x0 + k * (a + b) / 2, y), STRUT + f"{b - a} g")
        c.text((x0 + k * d + 0.15, y), STRUT + f"{d} g", pos="right", gap=0)
