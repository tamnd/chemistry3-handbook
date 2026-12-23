"""E1, Chapter 6, fig:pan-soap. Soap takes the free oil from an old iron pan, and the net of old oil stays."""

from _e1 import fat_drop, page, surfactant, water
from _e1_06 import IRON, polar, quad, tint

from chb.figlib import FILL, FULL, MARK, figure

NET = "#3B2A1E"


@figure("e1-06-soap-and-the-old-pan", size=(FULL, 2.2), kind="drawing",
        alt="A cut through the floor of an iron pan under water. On the grey iron lies a dark brown band with a mesh of pale lines, the net of old oil. "
            "One pale brown drop of free oil sits on it with soap molecules around its upper side. Two more drops float in the water, each with a "
            "full ring of soap molecules, tails inside and blue heads outside. Arrows lead them up.")
def soap(c):
    page(c, FULL, 2.2)
    x0, x1 = 0.1, 9.3
    water(c, x0, 1.6, x1, 5.4)
    quad(c, x0, 0.25, x1, 0.95, color=None, fill=tint(IRON, 0.45), layer=FILL)
    quad(c, x0, 0.95, x1, 1.6, color=None, fill=NET, layer=FILL)
    n = 23
    step = (x1 - x0) / n
    for k in range(n):
        a = x0 + k * step
        for s in (0, 1):
            c.segment((a + s * step, 0.98), (a + (1 - s) * step, 1.57), color="#D9B48F", width=0.8, layer=MARK)
    for (x, y), r, first, last in (((1.9, 1.95), 0.42, -12, 192), ((4.6, 3.3), 0.46, 0, 330), ((7.4, 4.1), 0.46, 0, 330)):
        if y < 2:
            pts = [polar((x, y), a, r) for a in range(-57, 238, 5)]
            c.path(pts, closed=True, color="#B45309", width=0.8, fill=tint("#B45309", 0.72), layer=FILL)
        else:
            fat_drop(c, (x, y), r)
        m = 7 if y < 2 else 12
        for k in range(m):
            a = first + (last - first) * k / (m - 1)
            surfactant(c, polar((x, y), a, r + 0.22), a + 180, -1, 0.42, 0.11)
    for x, y in ((5.6, 4.9), (8.6, 2.5)):
        surfactant(c, (x, y), 40, -1, 0.42, 0.11)
    c.arrow((2.75, 2.45), (3.7, 2.9), color="mutedtext", width=1.1)
    c.arrow((5.5, 3.55), (6.4, 3.85), color="mutedtext", width=1.1)
    for y, words in ((4.3, "the soap wraps free oil"), (3.85, "and carries it away"), (1.5, "the net: every piece is"), (1.05, "tied to all the others"), (0.5, "iron")):
        c.text((9.55, y), words, pos="right", gap=0)
