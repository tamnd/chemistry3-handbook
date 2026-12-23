"""S14, Chapter 5, fig:une-slope-not-a-step. A road that climbs from equal sharing to ions, with three towns and no wall."""

import numpy as np
from _s14_05 import CHI, MARK, page, words
from chb.figlib import FILL, FULL, figure, tint

TOWNS = [("Cl", "Cl", "$\\mathrm{Cl_2}$", "shared equally", 0), ("H", "Cl", "HCl", "the pair leans", 18), ("Na", "Cl", "NaCl", "nearly given", 79)]


def x_of(d):
    return 1.35 + 3.52 * d


def y_of(d):
    return 1.7 + 2.2 * float(1 - np.exp(-0.32 * d * d))


def house(c, x, y, colour, k=1.0):
    c.polygon([(x - 0.28 * k, y), (x + 0.28 * k, y), (x + 0.28 * k, y + 0.42 * k), (x - 0.28 * k, y + 0.42 * k)], fill=tint(colour, 0.55), color="ink", width=0.8)
    c.polygon([(x - 0.37 * k, y + 0.42 * k), (x + 0.37 * k, y + 0.42 * k), (x, y + 0.76 * k)], fill=colour, color="ink", width=0.8)


@figure("s14-05-slope-not-a-step", size=(FULL, 2.45), kind="drawing",
        alt="A road that climbs from the lower left to the upper right without a step. Three towns stand at it: chlorine at the left end, with the difference 0, "
            "hydrogen chloride at 0.96 and sodium chloride at 2.23. A ruler for the difference runs from 0 to 3 below the road.")
def road(c):
    page(c, FULL, 2.45)
    ds = np.linspace(-0.27, 3.32, 120)
    way = [(x_of(d), y_of(d)) for d in ds]
    c.path([*way, (way[-1][0], 0.95), (way[0][0], 0.95)], closed=True, fill=tint("#6A994E", 0.75), color=None, layer=FILL)
    c.path(way, color="#4B5563", width=8.0)
    c.path(way, color="white", width=1.0, dash="dashed")
    for k, (a, b, name, what, _) in enumerate(TOWNS):
        d = round(CHI[b] - CHI[a], 2)
        x, y = x_of(d), y_of(d) + 0.17
        ink = (MARK, "#7C3AED", "#B45309")[k]
        for s, z in ((-0.42, 0.8), (0.4, 0.85), (0, 1.0)):
            house(c, x + s, y + 0.02, ink, z)
        words(c, (x, y + 1.5), name)
        words(c, (x, y + 1.08), what, size="footnotesize", colour=ink)
    y = 0.95
    c.segment((x_of(-0.27), y), (x_of(3.32), y), color="ink", width=1.0)
    for d in np.arange(0, 3.01, 0.5):
        c.segment((x_of(d), y), (x_of(d), y - 0.13), width=0.8)
        c.label((x_of(d), y - 0.13), f"{d:g}", pos="below", size="footnotesize", gap=1.5, tick=True)
    words(c, (x_of(1.5), 0.2), "difference of the electronegativities", size="footnotesize")
