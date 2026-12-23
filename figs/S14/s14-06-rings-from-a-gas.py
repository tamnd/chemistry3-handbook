"""S14, Chapter 6, fig:shp-rings-from-a-gas. Electrons through a thin stream of gas, and the rings on the plate."""

import math

import numpy as np
from _s14 import MARK, page
from _s14_06 import ANGLE, elements

from chb.figlib import FILL, FULL, figure, tint

STEEL, BEAM = "#6B7280", "#7C3AED"
SO, OO = 143.2, 247.4                                              # pm, S to O and O to O in sulfur dioxide
assert abs(2 * math.degrees(math.asin(OO / 2 / SO)) - ANGLE["SO2"]) < 0.1


def rings(smin=0.035, smax=0.27):
    """The places s in 1/pm where the waves from the three pairs of atoms help each other most."""
    s = np.linspace(smin, smax, 4000)
    y = sum(n * z * np.sin(s * r) / r for n, z, r in ((2, 16 * 8, SO), (1, 8 * 8, OO)))
    top = (y[1:-1] > y[:-2]) & (y[1:-1] > y[2:])
    return s[1:-1][top]


def small(c, x, y, turn, s=0.17):
    """One molecule of sulfur dioxide with its middle at (x, y)."""
    a = [(0.0, 0.0)] + [(s * math.cos(math.radians(turn + k * ANGLE["SO2"] / 2)), s * math.sin(math.radians(turn + k * ANGLE["SO2"] / 2))) for k in (-1, 1)]
    for p in a[1:]:
        c.segment((x, y), (x + p[0], y + p[1]), color="ink", width=1.0)
    for p, e, r in zip(a, ("S", "O", "O"), (0.085, 0.07, 0.07)):
        c.circle((x + p[0], y + p[1]), r, color="ink", width=0.4, fill=elements.colour(e))


@figure("s14-06-rings-from-a-gas", size=(FULL, 2.75), kind="apparatus",
        alt="From the side: an electron gun on the left sends a thin beam to the right through a closed box without air. A nozzle on top lets a thin stream of gas fall through the "
            "beam into a cold trap at the bottom. Behind the gas the electrons spread out like a cone and hit a plate. On the right the plate from the front, with rings round a dark spot.")
def rings_from_a_gas(c):
    page(c, FULL, 2.75)
    y, x = 3.45, 4.15                                              # the height of the beam, and the place of the gas
    c.rounded_rect(2.05, 1.2, 8.6, 5.5, 0.12, color=STEEL, width=2.2, fill=tint(STEEL, 0.95), layer=FILL)
    # the gun: a hot wire and a plate with a hole
    c.rounded_rect(0.2, y - 0.55, 2.05, y + 0.55, 0.1, color=STEEL, width=1.6, fill="light")
    c.path([(0.2, y + 0.18), (0.55, y + 0.18), (0.75, y), (0.55, y - 0.18), (0.2, y - 0.18)], color="#B45309", width=1.6)
    for s in (-1, 1):
        c.segment((1.45, y + 0.09 * s), (1.45, y + 0.55 * s), color="ink", width=2.4)
    # the nozzle, the gas and the trap
    c.path([(x - 0.35, 6.35), (x - 0.35, 4.75), (x - 0.06, 4.35), (x + 0.06, 4.35), (x + 0.35, 4.75), (x + 0.35, 6.35)], color="ink", width=1.4, fill="#FFFFFF")
    c.path([(x - 0.75, 2.45), (x - 0.75, 1.55), (x + 0.75, 1.55), (x + 0.75, 2.45)], color="#1D4ED8", width=2.4, fill=tint("#1D4ED8", 0.85))
    rng = np.random.default_rng(4)
    for k in range(4):
        small(c, x + 0.12 * (-1) ** k, 6.15 - 0.42 * k, rng.uniform(0, 360))
    for k, v in enumerate((4.08, 3.72, 3.18, 2.8)):
        small(c, x + 0.05 * (-1) ** k * (k + 1), v, rng.uniform(0, 360))
    for u in (-0.45, 0.0, 0.42):
        small(c, x + u, 1.8, rng.uniform(0, 360))
    # the beam and the scattered electrons
    plate = 8.0
    s = rings()
    assert len(s) >= 4
    k = 1.55 / s[3]
    for r in k * s[:4]:
        for v in (-1, 1):
            c.segment((x, y), (plate, y + v * r), color=tint(BEAM, 0.45), width=0.8)
    c.segment((0.78, y), (plate, y), color=BEAM, width=1.8)
    c.path([(plate, 1.6), (plate + 0.16, 1.6), (plate + 0.16, 5.3), (plate, 5.3)], closed=True, color="ink", width=0.8, fill="#F6F1E7")
    # the plate from the front
    o = (11.3, y)
    c.path([(o[0] - 1.85, 1.6), (o[0] + 1.85, 1.6), (o[0] + 1.85, 5.3), (o[0] - 1.85, 5.3)], closed=True, color="ink", width=0.8, fill="#F6F1E7", layer=FILL)
    for i, r in enumerate(k * s[:4]):
        for j in range(-3, 4):
            c.circle(o, r + 0.022 * j, color=tint("#1F2328", 0.35 + 0.1 * i + 0.09 * abs(j)), width=0.9)
    c.circle(o, 0.16, color=None, fill="#1F2328")
    c.arrow((8.35, 5.75), (9.6, 5.75), color=MARK, width=1.2)
    for p, words, pos in (((1.1, y - 0.95), "electron gun", "center"), ((x + 0.5, 6.1), "gas, from a thin nozzle", "right"), ((x + 0.95, 1.75), "cold trap", "right"),
                          ((6.6, 5.1), "no air", "center"), ((8.05, 0.75), "plate", "center"), ((o[0], 0.75), "the plate from the front", "center")):
        c.text(p, r"\strut " + words, pos=pos)
