"""P6, Chapter 7, fig:keq-zero-points. The lowest level of three hydrogens in one well."""

from _p6_07 import CONSTANTS, ENERGY, FLOORS, FULL, GREY, MANY, MASS, SMALL, WAVE, WAY, curve, exp, graph, log, page, pi, sqrt, words
from _p6_numbers import C_CM, DALTON, H

from chb.figlib import figure

WE, _, BE, _ = CONSTANTS["H2"]
HALF_MASS = MASS["H"] * DALTON / 2                                                  # kg, the reduced mass
DEPTH = 432070 / WAVE + FLOORS["H2"]                                                # 1/cm, from the energy of the bond at 0 K
RE = 1e12 * sqrt(H / (8 * pi**2 * C_CM * HALF_MASS * BE))                           # pm, from the constant of the turning
A = 1e-12 * 2 * pi * C_CM * WE * sqrt(HALF_MASS / (2 * DEPTH * H * C_CM))           # 1/pm, from the constant of the shaking
assert abs(RE - 74.1) < 0.1 and abs(A - 0.0194) < 2e-4, (RE, A)


def well(r):
    return DEPTH * (1 - exp(-A * (r - RE))) ** 2


def ends(e):
    """The two distances at which the well has the height e."""
    s = sqrt(e / DEPTH)
    return RE - log(1 + s) / A, RE - log(1 - s) / A


@figure("p6-07-zero-points-of-three", size=(FULL, 2.9), kind="graph",
        alt="Distance of the nuclei from 50 to 110 picometres, energy above the bottom of the well from 0 to 5000 per centimetre. One curve like a "
            "bowl with three level lines: H2 at 2170, HD at 1884 and D2 at 1542.")
def f(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.75, 1.35, 8.9, 6.45), (50, 110), (0, 5000), [50, 60, 70, 80, 90, 100, 110], [0, 1000, 2000, 3000, 4000, 5000],
              "distance of the nuclei / pm", "energy above the bottom / cm$^{-1}$")
    lo, hi = ends(4950)
    curve(c, g, well, lo, hi, "ink", width=1.6)
    for n, color, name, dy in (("H2", WAY, "H$_2$", 0.22), ("HD", ENERGY, "HD", 0), ("D2", MANY, "D$_2$", -0.22)):
        e = FLOORS[n]
        a, b = ends(e)
        c.segment(g(a, e), g(b, e), color=color, width=1.8)
        x, y = g(110, e)
        c.segment(g(b, e), (x - 0.1, y), color=color, width=0.5, dash="dashed")
        c.segment((x - 0.1, y), (x + 0.35, y + dy), color=color, width=0.5)
        words(c, x + 0.5, y + dy, f"{name}: {e:.0f} cm$^{{-1}}$", pos="right", color=color)
    words(c, 9.4, 1.5, "one well for all three:", pos="right", size=SMALL, color=GREY)
    words(c, 9.4, 1.1, "the same electrons", pos="right", size=SMALL, color=GREY)
