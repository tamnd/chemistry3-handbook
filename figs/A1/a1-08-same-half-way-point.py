"""A1, Chapter 8, fig:rdx-half-way. Ethanoic acid with a strong base beside iron(II) with cerium(IV): the point at half of the way."""

import numpy as np
from _a1_08 import ANALYTE, CE, FE, INDICATOR, STRUT, curve, graph, page, volts
from _a1_numbers import PKA, PKW

from chb.figlib import FULL, figure

H = 2.35
PK = PKA["ethanoic acid"][0]


def ph(v, end=50.0, amount=0.100):
    """The pH of `end` mL of the acid with v mL of a strong base, both with the same concentration, by the balance of charge."""
    lo, hi = 0.0, 14.0
    for _ in range(60):
        m = (lo + hi) / 2
        h, whole = 10 ** -m, end + v
        plus = h + amount * v / whole
        minus = 10 ** (m - PKW) + amount * end / whole / (1 + h / 10 ** -PK)
        lo, hi = (m, hi) if plus > minus else (lo, m)
    return (lo + hi) / 2


assert abs(ph(25) - PK) < 0.01 and abs(ph(50) - 8.73) < 0.01 and abs(volts(25, 50, FE, CE) - FE) < 1e-6


@figure("a1-08-same-half-way-point", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two curves side by side with the same form. Left: the pH of ethanoic acid while a strong base comes in; at half of the way the pH is 4.76. Right: "
            "the potential of iron(II) while cerium(IV) comes in; at half of the way it is 0.767 volts.")
def half_way(c):
    page(c, FULL, H)
    f = graph(c, (0, 100), (2, 14), (1.0, 1.15, 6.1, 5.05), "strong base, mL", "pH", (0, 25, 50, 75, 100), (2, 4, 6, 8, 10, 12, 14))
    g = graph(c, (0, 100), (0.6, 1.8), (8.1, 1.15, 13.1, 5.05), "cerium(IV), mL", "potential, V", (0, 25, 50, 75, 100), (0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8),
              ylabels=["0.6", "0.8", "1.0", "1.2", "1.4", "1.6", "1.8"])
    xs, ys = curve(50, FE, CE, 100, 0.3)
    v = sorted({*np.linspace(0, 100, 160).tolist(), *(50 + s * 10 ** p for p in np.linspace(-4, 0.5, 30) for s in (-1, 1))})
    f.curve((v, [ph(x) for x in v]), color="ink", width=2.0)
    g.curve((xs, ys), color="ink", width=2.0)
    for k, y in ((f, PK), (g, FE)):
        low = k.yr[0]
        c.path([k(0, y), k(25, y), k(25, low)], color=ANALYTE, width=1.1, dash="dashed")
        c.circle(k(25, y), 0.1, n=24, fill=INDICATOR, color="white", width=0.6)
    c.text(f(27, PK), STRUT + r"$\mathrm{p}K_\mathrm{a} = 4.76$", pos="below right", color=ANALYTE, gap=4)
    c.text(g(27, FE), STRUT + "0.767 V", pos="below right", color=ANALYTE, gap=4)
    c.text(f(3, 12.8), STRUT + "gives protons", pos="right", color="mutedtext")
    c.text(g(3, 1.68), STRUT + "gives electrons", pos="right", color="mutedtext")
