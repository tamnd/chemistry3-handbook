"""Shared by the figures of T2, Chapter 10: the wash from 2 to 0.1 percent with its line, its stages and its transfer units, the
share in the gas against the height, a tower with rings in it, and the model of a wet packing that floods.

Each number is computed here, and an `assert` compares it with the text.
"""

import csv
import math
import random
from pathlib import Path

from _t2 import FILL, GREY, MARK, MOLECULES, WATER, tint, words
from _t2_01 import BACK, graph, person, rect, ten, under

ROOT = Path(__file__).resolve().parents[2]
K = 1.2                                                            # the grip of the wash: y* = K x
Y_IN, Y_OUT = 0.020, 0.001
LEAST = (Y_IN - Y_OUT) / (Y_IN / K)
PHI = 1.5 * LEAST / K                                              # the wash with 1.5 times the least water
UNIT = 0.6                                                         # m, the height of one transfer unit
PURPLE, LINE = "#6D28D9", "#D9480F"                                # what goes round in a loop, and the dotted line of an account (as in T1)
CLAY = "#8A7B6B"                                                   # the rings
assert round(LEAST, 2) == 1.14 and round(PHI, 3) == 1.425


def left(phi, n):
    """The share that stays after n stages in counter-flow with clean liquid."""
    return 1 / sum(phi**i for i in range(n + 1))


def _log(phi, ratio):
    return math.log((1 - 1 / phi) * ratio + 1 / phi)


def stages(phi, ratio=20.0):
    """The number of stages for a fall by `ratio`."""
    return ratio - 1 if abs(phi - 1) < 1e-9 else _log(phi, ratio) / math.log(phi)


def units(phi, ratio=20.0):
    """The number of transfer units for a fall by `ratio`."""
    return ratio - 1 if abs(phi - 1) < 1e-9 else _log(phi, ratio) / (1 - 1 / phi)


assert [round(stages(m * LEAST / K), 1) for m in (1.05, 1.1, 1.2, 1.5, 2, 3)] == [19.5, 13.6, 9.2, 5.4, 3.6, 2.5]
assert [round(units(m * LEAST / K), 1) for m in (1.05, 1.1, 1.2, 1.5, 2, 3)] == [19.5, 13.9, 9.8, 6.4, 4.9, 4.0]


def fall(phi, n):
    """By which factor the share falls in n transfer units."""
    return 1 + n if abs(phi - 1) < 1e-9 else (math.exp((1 - 1 / phi) * n) - 1 / phi) / (1 - 1 / phi)


assert abs(fall(PHI, units(PHI)) - 20) < 1e-9


def profile(phi, height, unit=UNIT, y_in=Y_IN, n=100):
    """The height over the bottom in m, the share y in the gas and the share y* of a gas at rest with the water beside it."""
    top = y_in / fall(phi, height / unit)
    out = []
    for i in range(n + 1):
        z = height * i / n
        y = top * fall(phi, (height - z) / unit)
        out.append((z, y, (y - top) / phi))
    return out


# ---------------------------------------------------------------------------------------------- the tower
def ring(c, x, y, r, turn, wet=True, colour=CLAY, window=False, layer=FILL, skin=2.6):
    """A piece of tube, as long as it is wide, with its middle at (x, y)."""
    co, si = math.cos(turn), math.sin(turn)
    at = lambda a, b: (x + r * (a * co - b * si), y + r * (a * si + b * co))                     # noqa: E731
    e = 0.30
    bow = [at(0.8 * math.cos(t), 0.8 + e * math.sin(t)) for t in [math.pi * i / 12 for i in range(25)]]
    low = [at(0.8 * math.cos(t), -0.8 + e * math.sin(t)) for t in [math.pi + math.pi * i / 12 for i in range(13)]]
    body = [at(-0.8, 0.8), *low, at(0.8, 0.8), *bow[:13]]
    if wet:
        c.path(body, closed=True, color=tint(WATER, 0.35), width=skin, layer=layer)
    c.path(body, closed=True, color=colour, width=0.8, fill=tint(colour, 0.66), layer=layer)
    c.path(bow, closed=True, color=colour, width=0.8, fill=tint(colour, 0.3), layer=layer)
    if window:
        for a in (-0.42, 0.12):
            c.polygon([at(a, -0.55), at(a + 0.3, -0.58), at(a + 0.3, 0.1), at(a, 0.13)], fill="#FFFFFF", color=colour, width=0.7, layer=layer)


def heap(c, rng, x0, y0, x1, y1, r=0.27, wet=True, colour=CLAY, skin=2.6):
    """Rings that were poured into a tower."""
    dx, dy = 2.15 * r, 1.95 * r
    rows = int((y1 - y0 - 2 * r) / dy) + 1
    for j in range(rows):
        cols = int((x1 - x0 - 2.3 * r - (j % 2) * dx / 2) / dx) + 1
        for i in range(cols):
            x = x0 + 1.15 * r + (j % 2) * dx / 2 + i * dx
            y = y0 + 1.05 * r + j * (y1 - y0 - 2.1 * r) / max(rows - 1, 1)
            ring(c, x + rng.uniform(-0.08, 0.08) * r, y + rng.uniform(-0.08, 0.08) * r, r * 0.92, rng.uniform(0, math.pi), wet, colour, skin=skin)


def shell(c, x0, y0, x1, y1, fill="#F3F6F9", width=1.6):
    """The wall of a tower with a round top and bottom."""
    c.rounded_rect(x0, y0, x1, y1, min(0.45, (x1 - x0) / 2.2), color="ink", width=width, fill=fill, layer=BACK)


def shower(c, x0, x1, y, n=9, deep=0.35):
    """A pipe with holes, and the drops below it."""
    c.segment((x0, y), (x1, y), color=WATER, width=3.0)
    for i in range(n):
        x = x0 + (x1 - x0) * (i + 0.5) / n
        c.segment((x, y - 0.12), (x, y - 0.12 - deep), color=WATER, width=0.9, dash="dashed")


def dots(c, rng, box, n, colour=MOLECULES, r=0.06, apart=0.17, ring_=False):
    """n molecules in the box (x0, y0, x1, y1), not too near to each other."""
    x0, y0, x1, y1 = box
    out = []
    while len(out) < n:
        p = (rng.uniform(x0 + r, x1 - r), rng.uniform(y0 + r, y1 - r))
        if all(math.dist(p, q) >= apart for q in out):
            out.append(p)
            c.circle(p, r, fill="#FFFFFF" if ring_ else colour, color=colour, width=0.8 if ring_ else 0.3, layer=MARK)
    return out


# ---------------------------------------------------------------------------------------------- a wet packing
RHO, ETA, GRAV, GAS = 998.0, 1.0e-3, 9.81, 1.2                     # water of 20 °C, and air


def wet(u_water, a=200.0, empty=0.95, n=8000):
    """The gas speed in m/s and the pressure loss in Pa/m, with the thickness of the skin as the parameter. The skin runs down on a
    wall, the gas rubs on it with the part of the Ergun equation that goes with the square of the speed, and it takes room away."""
    flow, out = u_water / a, []
    thin = (3 * ETA * flow / (RHO * GRAV)) ** (1 / 3)
    for i in range(n):
        d = thin * (1 + 15.0 * i / n)
        room = empty - a * d
        if room <= 0:
            break
        loss = (RHO * GRAV * d**3 / (3 * ETA) - flow) / (d**3 / (3 * ETA) + room / a * d * d / (2 * ETA))
        out.append((math.sqrt(loss * room**3 / (0.29 * a * GAS)), loss, d))
    return out


def dry(u, a=200.0, empty=0.95):
    return 0.29 * a * GAS * u * u / empty**3


def flood(u_water=0.01, a=200.0):
    return max(wet(u_water, a))


assert round(flood()[0], 1) == 3.0 and [round(flood(a=a)[0], 1) for a in (100, 200, 400)] == [4.3, 3.0, 2.1]


def henry():
    """The constants of Henry at 25 °C in mol/(m^3 Pa)."""
    with (ROOT / "data/E2/henry-constants/extract/henry.csv").open(encoding="utf-8") as f:
        return {row["substance"]: float(row["hcp_mol_per_m3_Pa"]) for row in csv.DictReader(f)}


__all__ = ["CLAY", "GREY", "K", "LEAST", "LINE", "PHI", "PURPLE", "UNIT", "Y_IN", "Y_OUT", "dots", "dry", "fall", "flood", "graph", "heap",
           "henry", "left", "math", "person", "profile", "random", "rect", "ring", "shell", "shower", "stages", "ten", "under", "units",
           "wet", "words"]
