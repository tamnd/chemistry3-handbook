"""Shared by the figures of T2, Chapter 4: vapour over water, the flux through a still film with and without the drift, the cold drop
and its life, a glass with water in it, a drop, and a crowd of molecules with a given profile.

Each number is computed here, and an `assert` compares it with the text.
"""

import csv
import math
import random
from pathlib import Path

from _t2 import FILL, GREY, MARK, MOLECULES, WATER, tint, words
from _t2_01 import BACK, glass, graph, person, rect, ten, under

ROOT = Path(__file__).resolve().parents[2]
GAS_R, MOLAR, RHO = 8.314, 0.018015, 998.0
D_AIR = 2.4e-5                                                     # m^2/s, water vapour in air of 20 °C
LAMBDA, L_VAP = 0.0257, 44500.0                                    # W/(m K) of air, J/mol of water
OPEN = 35e-4                                                       # m^2, the opening of the glass
DAY = 86400.0
ROOM = "#A16207"                                                   # the room and its dry air


# ---------------------------------------------------------------------------------------------- vapour
def pressure(t):
    """The vapour pressure of water in Pa at t in °C (Wagner and Pruss, as in Volume T1)."""
    kelvin = t + 273.15
    x = 1 - kelvin / 647.096
    a = (-7.85951783, 1.84408259, -11.7866497, 22.6807411, -15.9618719, 1.80122502)
    return 22.064e6 * math.exp(647.096 / kelvin * sum(k * x**p for k, p in zip(a, (1, 1.5, 3, 3.5, 4, 7.5), strict=True)))


def full(t):
    """The concentration of vapour over water in mol/m^3."""
    return pressure(t) / GAS_R / (t + 273.15)


def share(t):
    """The mole fraction of vapour over water at normal pressure."""
    return pressure(t) / 101325


assert round(full(20), 3) == 0.960 and round(share(60), 3) == 0.197


def drift(y1, y2=0.0):
    """The flux through a gas that stands still, divided by the simple flux."""
    return math.log((1 - y2) / (1 - y1)) / (y1 - y2)


assert [round(drift(share(t)), 2) for t in (20, 40, 60, 80, 90, 95)] == [1.01, 1.04, 1.11, 1.35, 1.70, 2.16]


def lost(depth_cm, moisture):
    """What the glass loses at 20 °C, in grams in a day, with the drift."""
    y = share(20)
    return D_AIR * full(20) * (1 - moisture) / (depth_cm / 100) * drift(y, moisture * y) * OPEN * DAY * MOLAR * 1000


assert [round(D_AIR * full(20) / 2 / (h / 100) * DAY * MOLAR / RHO * 1000, 2) for h in (1, 2, 5, 8)] == [1.80, 0.90, 0.36, 0.22]


# ---------------------------------------------------------------------------------------------- the drop
def cold(moisture, room=20.0):
    """The temperature at which a drop in still air comes to rest, and the rate b of its square in m^2/s."""
    low, high, far = -40.0, room, moisture * full(room)
    for _ in range(60):
        mid = (low + high) / 2
        if LAMBDA * (room - mid) > D_AIR * L_VAP * (full(mid) - far):
            low = mid
        else:
            high = mid
    return mid, 8 * D_AIR * MOLAR * (full(mid) - far) / RHO


def life(d, moisture=0.5):
    """The life of a cold drop in seconds; d in metres."""
    return d * d / cold(moisture)[1]


assert round(cold(0.5)[0], 1) == 13.3 and round(life(1e-3) / 60) == 30 and round(life(2e-3) / 3600, 1) == 2.0
assert round(8 * D_AIR * MOLAR * full(20) / 2 / RHO * 1e9, 2) == 1.66 and round(life(1e-4)) == 18


def fall(d, way=2.0):
    """The time in seconds for a fall by Stokes."""
    return way / (RHO * 9.81 * d * d / 18 / 1.8e-5)


assert round(fall(1e-4), 1) == 6.6 and round(fall(1e-5) / 60) == 11


def drop(c, x, y, r, layer=FILL):
    """A round drop of water with a light on it."""
    c.circle((x, y), r, color=WATER, width=1.0, fill=tint(WATER, 0.62), layer=layer)
    if r > 0.16:
        c.circle((x - 0.35 * r, y + 0.38 * r), 0.16 * r, color=tint(WATER, 0.95), width=0.3, fill=tint(WATER, 0.95), layer=layer)


# ---------------------------------------------------------------------------------------------- glasses and molecules
def filled(c, x, y, w, h, level, colour=WATER, k=0.72):
    """A glass that is open above, with a liquid up to the height `level`."""
    rect(c, x, y, x + w, y + level, colour=None, fill=colour, k=k, width=0, layer=BACK)
    c.segment((x, y + level), (x + w, y + level), color=colour, width=1.0)
    glass(c, x, y, w, h)


def crowd_of(c, rng, x0, y0, x1, y1, n, dense=None, colour=MOLECULES, r=0.05, apart=0.0, ring=False):
    """n molecules in a box. `dense` gives the profile from 0 to 1 at the place (u, v) with both parts from 0 to 1."""
    out = []
    while len(out) < n:
        u, v = rng.random(), rng.random()
        if dense and rng.random() > dense(u, v):
            continue
        p = (x0 + r + u * (x1 - x0 - 2 * r), y0 + r + v * (y1 - y0 - 2 * r))
        if apart and any(math.dist(p, q) < apart for q in out):
            continue
        out.append(p)
        c.circle(p, r, fill=None if ring else colour, color=colour, width=0.7 if ring else 0.3, layer=MARK)
    return out


def measure(c, p, q, text, side="right", gap=0.12, colour="ink"):
    """An arrow with two heads and its length beside it."""
    c.arrow(p, q, color=colour, width=0.7, both=True)
    x, y = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    words(c, x + (gap if side == "right" else -gap if side == "left" else 0), y + (0.25 if side == "above" else -0.25 if side == "below" else 0), text,
          pos={"right": "right", "left": "left"}.get(side, "center"), colour=colour)


def points():
    """The three floating drops: name -> list of (seconds, share of the square)."""
    out = {}
    with (ROOT / "data/T2/drops/extract/drops.csv").open() as f:
        for row in csv.DictReader(f):
            out.setdefault(row["drop"], []).append((float(row["t_s"]), float(row["surface_left"])))
    return out


__all__ = ["DAY", "D_AIR", "GREY", "ROOM", "cold", "crowd_of", "drift", "drop", "fall", "filled", "full", "glass", "graph", "life", "lost", "math",
           "measure", "person", "points", "pressure", "random", "rect", "share", "ten", "under"]
