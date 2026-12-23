"""A1, Chapter 13, fig:ubg-box-and-bell. A box, a triangle and a bell with the same standard uncertainty."""

import math

from _a1_13 import END, IODINE, REPEATS, STRUT, W, graph, page, tint
from chb.figlib import FULL, figure

H = 2.75
BOX, TRI = math.sqrt(3), math.sqrt(6)
assert (f"{BOX:.2f}", f"{TRI:.2f}") == ("1.73", "2.45")


@figure("a1-13-flat-hill-and-bell", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three curves over one axis in units of u. The box is flat between minus 1.73 and plus 1.73. The triangle reaches from minus 2.45 to plus 2.45. The bell runs on beyond both. A band shows one u to each side.")
def shapes(c):
    page(c, FULL, H)
    f = graph(c, (-3.6, 3.6), (0, 0.46), (0.4, 1.35, W - 0.3, 5.75), "distance from the middle, in standard uncertainties", "",
              [-TRI, -BOX, -1, 0, 1, BOX, TRI], [], ["$-2.45$", "$-1.73$", "$-1$", "$0$", "$1$", "$1.73$", "$2.45$"], [], grid=False)
    c.polygon([f(-1, 0), f(1, 0), f(1, 0.46), f(-1, 0.46)], fill=tint("#6B7280", 0.88), color=None, layer=0)
    h = 1 / (2 * BOX)
    c.path([f(-3.6, 0), f(-BOX, 0), f(-BOX, h), f(BOX, h), f(BOX, 0), f(3.6, 0)], color=END, width=2.0)
    c.path([f(-TRI, 0), f(0, 1 / TRI), f(TRI, 0)], color=IODINE, width=2.0, dash="dashed")
    f.curve(lambda x: math.exp(-x * x / 2) / math.sqrt(2 * math.pi), -3.6, 3.6, color=REPEATS, width=2.0)
    for y, t, colour, dash in ((0.42, "box", END, "solid"), (0.375, "triangle", IODINE, "dashed"), (0.33, "bell", REPEATS, "solid")):
        c.segment(f(2.15, y), f(2.6, y), color=colour, width=2.0, dash=dash)
        c.text(f(2.68, y), STRUT + t, pos="right")
    c.text(f(-1.1, 0.43), STRUT + "one $u$ to each side", pos="left", color="mutedtext")
    c.arrow(f(-2.0, 0.40), f(-1.03, 0.40), color="muted", width=0.8)
