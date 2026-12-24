"""P7, Chapter 2, fig:sit-silver-chloride-cut. A silver chloride electrode as three stores."""

from _p7 import METAL, STRUT, WATER, page, tint
from _p7_numbers import F

from chb.figlib import BACK, FULL, figure

COLOURS = "real"
N = 1e-6 * 3600 / F                                    # mol of electrons in one hour of one microampere
CHLORIDE = 5e-3 * 3.0                                  # mol
assert round(N * 1e8, 1) == 3.7 and round(N * 143.32 * 1e6) == 5 and round(N * 107.87 * 1e6) == 4
assert round(1e6 * N / CHLORIDE, 1) == 2.5
ROWS = (("silver wire", "gains 4 µg", 4.95), ("silver chloride, 1 mg", "loses 5 µg", 3.45), ("chloride, 15 mmol", "grows by 2.5 millionths", 1.95))


@figure("p7-02-silver-chloride-cut", size=(FULL, 2.7), kind="apparatus",
        alt="A glass tube cut open. A silver wire hangs in it, its lower part has a dark coat of silver chloride, and the tube is full of "
            "potassium chloride solution with a porous plug at its lower end. Three lines lead to the changes in one hour of one "
            "microampere: the wire gains 4 micrograms, the coat of 1 milligram loses 5 micrograms, the chloride grows by 2.5 "
            "millionths.")
def cut(c):
    page(c, FULL, 2.7)
    x0, x1, y0, y1 = 1.6, 4.4, 0.75, 6.0
    m = (x0 + x1) / 2
    c.path([(x0, y0 + 0.4), (x0 + 0.8, y0), (x1 - 0.8, y0), (x1, y0 + 0.4), (x1, 5.1), (x0, 5.1)], closed=True, color=None,
           fill=tint(WATER, 0.84), layer=BACK)
    c.segment((x0, 5.1), (x1, 5.1), color=WATER, width=0.7)
    c.path([(m - 0.3, y0), (x0 + 0.8, y0), (x0, y0 + 0.4), (x0, y1)], width=1.2)
    c.path([(m + 0.3, y0), (x1 - 0.8, y0), (x1, y0 + 0.4), (x1, y1)], width=1.2)
    c.path([(m - 0.3, y0 - 0.12), (m + 0.3, y0 - 0.12), (m + 0.3, y0 + 0.25), (m - 0.3, y0 + 0.25)], closed=True, width=0.7,
           fill=tint("#B08D57", 0.5))
    c.path([(m - 0.36, 2.0), (m + 0.36, 2.0), (m + 0.36, 4.1), (m - 0.36, 4.1)], closed=True, width=0.6, fill=tint("#5B4A6B", 0.35))
    c.path([(m - 0.15, 1.75), (m + 0.15, 1.75), (m + 0.15, 6.6), (m - 0.15, 6.6)], closed=True, width=0.7, fill=tint(METAL, 0.7))
    c.text((m - 0.4, y0 - 0.05), STRUT + "porous plug", pos="below left", gap=1)
    starts = ((m + 0.18, 5.45), (m + 0.4, 3.45), (x1 - 0.5, 1.95))
    for (name, change, y), p in zip(ROWS, starts, strict=True):
        c.circle(p, 0.06, width=0.5, fill="ink")
        c.path([p, (5.3, y), (5.7, y)], width=0.6)
        c.text((5.8, y + 0.22), STRUT + name, pos="right", gap=0)
        c.text((5.8, y - 0.24), STRUT + change, pos="right", color="accent", gap=0)
    c.text((5.8, 6.15), STRUT + "one microampere for one hour:", pos="right", gap=0)
