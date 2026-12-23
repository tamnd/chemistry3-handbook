"""B1, Chapter 1, fig:cel-copies. The concentration of N copies in a bacterium of 1 fL and in a human cell of 2000 fL."""

import math

from _b1 import STRUT, page
from _b1_numbers import NA

from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK

W = 0.9 * FULL
X0, Y0, DX, DY = 1.75, 1.05, 0.98, 0.42               # the corner is 1 copy and 10^-13 mol/L
SMALL, LARGE = 1e-15, 2000e-15                        # L


def at(n, v):
    return X0 + DX * math.log10(n), Y0 + DY * (13 + math.log10(n / NA / v))


assert abs(100 / NA / SMALL / 1.66e-7 - 1) < 0.01 and abs(100 / NA / LARGE / 8.3e-11 - 1) < 0.01


@figure("b1-01-copies-to-concentration", size=(W, 2.65), kind="graph",
        alt="A graph with powers of ten on both axes: concentration against the number of copies. The upper line is for a bacterium of 1 fL, the lower line for a human cell of 2000 fL. At 100 copies the upper line reads 0.17 micromole in a litre and the lower one 0.083 nanomole in a litre.")
def f(c):
    page(c, W, 2.65)
    right, top = X0 + 10 * DX, Y0 + 13 * DY
    for k in range(0, 11, 2):
        x = X0 + DX * k
        c.segment((x, Y0), (x, top), color="light", width=0.6, layer=BACK)
        c.label((x, Y0), rf"10^{{{k}}}" if k else "1", pos="below", tick=True)
    for e, words in ((-12, "1 pmol/L"), (-9, "1 nmol/L"), (-6, "1 µmol/L"), (-3, "1 mmol/L"), (0, "1 mol/L")):
        y = Y0 + DY * (13 + e)
        c.segment((X0, y), (right, y), color="light", width=0.6, layer=BACK)
        c.text((X0 - 0.1, y), STRUT + words, pos="left", gap=0, tick=True)
    c.segment((X0, Y0), (right, Y0), width=0.8)
    c.segment((X0, Y0), (X0, top), width=0.8)
    c.segment(at(1, SMALL), at(NA * SMALL, SMALL), color="series1", width=1.6)
    c.segment(at(1, LARGE), at(1e10, LARGE), color="series2", width=1.6, dash="dashed")
    for v, words, colour, pos in ((SMALL, "0.17 µmol/L", "series1", "above left"), (LARGE, "0.083 nmol/L", "series2", "below right")):
        p = at(100, v)
        c.circle(p, 0.1, fill=colour, color=None)
        c.text(p, STRUT + words, pos=pos, gap=4, halo=True)
    c.segment((at(100, SMALL)[0], Y0), at(100, SMALL), color="muted", width=0.8, dash="dotted")
    p, q = at(2e5, SMALL), at(1e7, LARGE)
    c.text((p[0] - 0.15, p[1] + 0.25), STRUT + "bacterium, 1 fL", pos="left", color="series1", gap=0, halo=True)
    c.text((q[0] + 0.3, q[1] - 0.2), STRUT + "human cell, 2000 fL", pos="right", color="series2", gap=0, halo=True)
    c.text(((X0 + right) / 2, 0.25), STRUT + "copies in the cell", color="mutedtext")
