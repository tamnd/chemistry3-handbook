"""A1, Chapter 8, fig:rdx-triiodide. An iodine molecule, an iodide ion, and the straight ion that they form."""

from _a1_08 import STRUT, equation, page

from chb.figlib import WIDE, figure
from chb.figlib import elements as el
from chb.figlib import molecules

H = 1.45
FULL_EQUATION = equation({"I2": 1, "I^-": 1}, {"I3^-": 1})


@figure("a1-08-triiodide-holds-iodine", size=(WIDE, H), aspect="auto", kind="structure",
        alt="A molecule of two iodine atoms and one iodide ion, a double arrow, and the triiodide ion: three iodine atoms in a straight row, with one minus charge "
            "for the whole ion.")
def triiodide(c):
    page(c, WIDE, H)
    y, r = 2.35, 0.42
    for xs in ((0.75, 1.75), (6.9, 8.05, 9.2)):
        c.segment((xs[0], y), (xs[-1], y), color="ink", width=3.0)
        for x in xs:
            el.atom(c, (x, y), "I", r, "symbol")
    c.text((2.75, y), "+")
    el.atom(c, (3.7, y), "I", r, "symbol")
    c.text((4.2, y + 0.5), "$-$")
    molecules.reaction_arrow(c, (4.75, y), "<=>", 1.2)
    c.path([(6.4, y + 0.75), (6.25, y + 0.75), (6.25, y - 0.75), (6.4, y - 0.75)], width=0.9)
    c.path([(9.7, y + 0.75), (9.85, y + 0.75), (9.85, y - 0.75), (9.7, y - 0.75)], width=0.9)
    c.text((10.1, y + 0.75), "$-$")
    for x, t in ((1.25, "iodine"), (3.7, "iodide"), (8.05, "triiodide")):
        c.text((x, 1.05), STRUT + t)
    c.text((1.25, 0.5), STRUT + "dissolves badly", color="mutedtext")
    c.text((8.05, 0.5), STRUT + "dissolves well", color="mutedtext")
