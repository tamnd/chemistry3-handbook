"""P7, Chapter 8, fig:wal-wrong-cell-fills-up. The inside after one signal: wrong, full of sodium, and right."""

from _p7 import STRUT, WATER, page, tint
from _p7_08 import FAT, cross, places, potassium, sodium, tick

from chb.figlib import FULL, figure


@figure("p7-08-wrong-cell-fills-up", size=(FULL, 2.8), kind="drawing",
        alt="Two pieces of a fibre with a wall above and below. Left, with a cross: the inside is full of sodium ions and only three potassium ions are left. "
            "Right, with a tick: the inside is full of potassium, a few sodium ions are spread in it as before, and three new sodium ions are close to the wall.")
def wrong(c):
    page(c, FULL, 2.8)
    low, high = 1.9, 5.9
    for x0, right in ((0.4, False), (6.95, True)):
        x1 = x0 + 6.1
        c.path([(x0, low), (x1, low), (x1, high), (x0, high)], closed=True, color=None, fill=tint(WATER, 0.9))
        for y in (low - 0.25, high):
            c.path([(x0, y), (x1, y), (x1, y + 0.25), (x0, y + 0.25)], closed=True, color=None, fill=tint(FAT, 0.4))
        edge = [(x0 + 1.3, high - 0.25), (x0 + 3.4, low + 0.25), (x0 + 5.0, high - 0.25)] if right else []
        pts = places(28, x0 + 0.3, low + (0.6 if right else 0.3), x1 - 0.3, high - (0.6 if right else 0.3), 0.6, 4, edge)
        few = {5, 14, 22}
        for k, p in enumerate(pts):
            (potassium if (k in few) != right else sodium)(c, *p, 0.16)
        for p in edge:
            sodium(c, *p, 0.16)
        (tick if right else cross)(c, x0 + 0.6, 1.05)
        c.text((x0 + 1.0, 1.05), STRUT + ("only the voltage is new" if right else "the cell fills with sodium"), pos="right", gap=0)
        c.text((x0 + 3.05, high + 0.25), STRUT + "inside, after one signal", pos="above", gap=0)
    potassium(c, 4.0, 0.4, 0.15)
    c.text((4.25, 0.4), STRUT + "potassium", pos="right", gap=0)
    sodium(c, 7.2, 0.4, 0.15)
    c.text((7.45, 0.4), STRUT + "sodium", pos="right", gap=0)
