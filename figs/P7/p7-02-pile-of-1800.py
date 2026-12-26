"""P7, Chapter 2, fig:sit-pile-of-1800. One column, counted in two ways."""

from _p7 import STRUT, WATER, ZINC, page
from _p7_02 import slab

from chb.figlib import FULL, figure

COLOURS = "real"
SILVER = "#C9CED6"
H = 0.44


@figure("p7-02-pile-of-1800", size=(FULL, 2.2), kind="apparatus",
        alt="A column of eleven discs: silver, zinc, wet card, and again, with silver at the bottom and zinc at the top. Four "
            "brackets on the left take silver and zinc that touch. Three brackets on the right take zinc, wet card and silver. "
            "The lowest silver and the highest zinc are in no bracket on the right.")
def column(c):
    page(c, FULL, 2.2)
    x0, x1, y = 4.7, 8.7, 0.35
    order = ["silver", "zinc", "wet card"] * 3 + ["silver", "zinc"]
    paint = {"silver": (SILVER, 0.15), "zinc": (ZINC, 0.35), "wet card": (WATER, 0.72)}
    for k, name in enumerate(order):
        slab(c, x0, x1, y + k * H, y + (k + 1) * H, paint[name][0], name, light=paint[name][1])
    left = [k for k, name in enumerate(order) if name == "silver"]
    right = [k for k, name in enumerate(order[:-2]) if name == "zinc"]
    assert len(left) == 4 and len(right) == 3
    for k in left:
        c.brace((x0 - 0.12, y + k * H + 0.05), (x0 - 0.12, y + (k + 2) * H - 0.05))
    for k in right:
        c.brace((x1 + 0.12, y + (k + 3) * H - 0.05), (x1 + 0.12, y + k * H + 0.05))
    middle = y + 5.5 * H
    for k, words in enumerate(("Volta:", "four pairs", "of metals", "that touch")):
        c.text((3.8, middle + 0.7 - 0.46 * k), STRUT + words, pos="left", gap=0)
    for k, words in enumerate(("we:", "three pairs", "with a wet card", "between them")):
        c.text((9.6, middle + 0.7 - 0.46 * k), STRUT + words, pos="right", gap=0)
    c.text((x1 + 0.35, y + H / 2), STRUT + "does nothing", pos="right", color="mutedtext", gap=0)
    c.text((x1 + 0.35, y + 10.5 * H), STRUT + "does nothing", pos="right", color="mutedtext", gap=0)
