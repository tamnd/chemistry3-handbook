"""S13, Chapter 1, fig:ray-one-gram. How many things of one kind are in one gram, on a scale with steps of a factor 1000."""

import math

from _s13_01 import WIDE, figure, page, tint

U, ME = 1.66053906892e-24, 9.1093837139e-28            # g
THINGS = (("grain of rice", 0.02, "#B45309"), ("grain of sand", 1e-4, "#B45309"), ("atom of iron", 55.845 * U, "#6B7280"),
          ("atom of hydrogen", 1.008 * U, "#6B7280"), ("electron", ME, "#1D4ED8"))
assert [f"{1 / m:.1g}" for _, m, _ in THINGS] == ["5e+01", "1e+04", "1e+22", "6e+23", "1e+27"]


@figure("s13-01-how-many-electrons-one-gram", size=(WIDE, 1.95), kind="graph",
        alt="A scale from 1 to ten to the 27 with steps of a factor 1000, and one bar for each thing. In one gram are about 50 grains of "
            "rice, ten thousand grains of sand, ten to the 22 atoms of iron, 6 times ten to the 23 atoms of hydrogen and ten to the 27 "
            "electrons.")
def onegram(c):
    page(c, WIDE, 1.95)
    x0, one = 3.3, 0.255
    for k in range(0, 28, 3):
        c.segment((x0 + one * k, 0.75), (x0 + one * k, 4.55), color="light", width=0.6)
        c.label((x0 + one * k, 0.65), "1" if k == 0 else f"10^{{{k}}}", pos="below", gap=1)
    for i, (name, m, colour) in enumerate(THINGS):
        y = 4.15 - 0.72 * i
        c.text((x0 - 0.15, y), name, pos="left", gap=0)
        c.path([(x0, y - 0.2), (x0 + one * math.log10(1 / m), y - 0.2), (x0 + one * math.log10(1 / m), y + 0.2), (x0, y + 0.2)], closed=True, color=colour,
               width=0.7, fill=tint(colour, 0.55))
    c.text((x0 + 13.5 * one, 4.6), "how many are in one gram", pos="above", gap=0)
