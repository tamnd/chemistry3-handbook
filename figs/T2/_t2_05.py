"""Shared by the figures of T2, Chapter 5: axes in powers of ten, eddies drawn by hand, the layers at the wall of a pipe by a common
model, the points of Stanton and Pannell, a stirred tank, a thermometer, the wet cloth, and the rules for a tank that grows.

The profiles come from the mixing length of Prandtl with the damping of van Driest (constants 0.41 and 26, turbulent Prandtl number
0.85). This is a model, and the chapter says so. Each number is compared with the text by an `assert`.
"""

import csv
import math
import random
from functools import lru_cache
from pathlib import Path

from _t2 import BACK, FILL, GREY, HEAT, MAIN, MARK, MOLECULES, MOMENTUM, STILL, WATER, page, tint, words
from _t2_01 import graph, person, rect, ten
from _t2_numbers import AIR, D_SUGAR, D_VAPOUR, F_PIPE, H_PIPE, J_PIPE, NU_PIPE, PIPE, PR, RE_PIPE, SYRUP, friction
from _t2_numbers import WATER as LIQUID

ROOT = Path(__file__).resolve().parents[2]
SPEED = 0.80                                                        # m/s in the pipe of the example
NU = LIQUID["eta"] / LIQUID["rho"]                                  # m^2/s
FRICTION = F_PIPE / 8 * LIQUID["rho"] * SPEED**2                    # Pa
DRAG_SPEED = math.sqrt(FRICTION / LIQUID["rho"])                    # m/s
FILM = 1000 * LIQUID["lam"] / H_PIPE                                # mm
assert round(FRICTION, 1) == 2.1 and round(DRAG_SPEED, 4) == 0.0461 and round(FILM, 2) == 0.21


# ---------------------------------------------------------------------------------------------- axes in powers of ten
def logs(c, where, xr, yr, xname, yname, xs=None, ys=None, xword=ten, yword=ten, low=0.95, high=0.42):
    """A graph on which both axes go in powers of ten. xr and yr are exponents. Gives the function from two numbers to the page."""
    f = graph(c, where, xr, yr, [], [], xname, yname, low=low, high=high)
    for k in xs if xs is not None else range(math.ceil(xr[0]), math.floor(xr[1]) + 1):
        c.segment(f(k, yr[0]), f(k, yr[1]), color=tint(GREY, 0.65), width=0.5, layer=BACK)
        words(c, f(k, 0)[0], where[1] - 0.3, xword(k))
    for k in ys if ys is not None else range(math.ceil(yr[0]), math.floor(yr[1]) + 1):
        c.segment(f(xr[0], k), f(xr[1], k), color=tint(GREY, 0.65), width=0.5, layer=BACK)
        words(c, where[0] - 0.12, f(0, k)[1], yword(k), pos="left")
    return lambda x, y: f(math.log10(x), math.log10(y))


def mark(c, p, shape, colour, r=0.085):
    """A point of a graph: a circle, a square, a triangle, a triangle upside down, a diamond or a cross."""
    x, y = p
    if shape == "circle":
        c.circle(p, r, fill=colour, color=colour, width=0.4, layer=MARK)
        return
    if shape == "cross":
        for s in (1, -1):
            c.segment((x - r, y - s * r), (x + r, y + s * r), color=colour, width=1.2, layer=MARK)
        return
    ways = {"square": (45, 135, 225, 315), "up": (90, 210, 330), "down": (270, 30, 150), "diamond": (0, 90, 180, 270)}[shape]
    c.polygon([(x + 1.25 * r * math.cos(math.radians(a)), y + 1.25 * r * math.sin(math.radians(a))) for a in ways], fill=colour, color=colour,
              width=0.4, layer=MARK)


# ---------------------------------------------------------------------------------------------- eddies
def eddy(c, x, y, r, colour=WATER, turn=1, start=0.0, width=1.0, turns=1.45, arrow=True):
    """A curl: a line that winds outwards round (x, y), with an arrow at its end. turn is 1 or -1."""
    n = max(int(40 * turns), 12)
    pts = []
    for i in range(n + 1):
        a, s = start + turn * 2 * math.pi * turns * i / n, r * (0.12 + 0.88 * i / n)
        pts.append((x + s * math.cos(a), y + s * math.sin(a)))
    c.path(pts, color=colour, width=width, arrow="->" if arrow else "", layer=MAIN)


def stream(c, p, q, colour=WATER, width=1.1):
    c.arrow(p, q, color=colour, width=width)


# ---------------------------------------------------------------------------------------------- the layers at the wall
def mixing(y):
    """How many times the eddies help the viscosity at the distance y, counted in lengths of the wall."""
    way = 0.41 * y * (1 - math.exp(-y / 26))
    return 0.5 * (math.sqrt(1 + 4 * way * way) - 1)


@lru_cache(maxsize=None)
def layers(pr, end, n=6000):
    """(distance, speed, temperature) in units of the wall, from the wall to the distance `end`, with steps that grow."""
    out, u, t, before = [(0.0, 0.0, 0.0)], 0.0, 0.0, 0.0
    for i in range(1, n + 1):
        y = end * (i / n) ** 2.5
        m, dy = mixing((y + before) / 2), y - before
        u += dy / (1 + m)
        t += dy / (1 / pr + m / 0.85)
        out.append((y, u, t))
        before = y
    return out


WALL = NU / DRAG_SPEED                                              # m, the length of the wall in the pipe of the example
HALF = PIPE / 2 / WALL                                              # the middle of the pipe in units of the wall
assert round(5000 * WALL, 2) == 0.11 and 560 < HALF < 590


def warm(mm):
    """The temperature at a distance from the wall as a share of the whole difference: 1 at the wall and 0 in the middle of the pipe."""
    table = layers(PR["water"], HALF)
    y = mm / 1000 / WALL
    if y >= HALF:
        return 0.0
    for a, b in zip(table, table[1:]):
        if b[0] >= y:
            s = (y - a[0]) / (b[0] - a[0])
            return 1 - (a[2] + s * (b[2] - a[2])) / table[-1][2]
    return 0.0


FILM_MODEL = 1000 * WALL * layers(PR["water"], HALF)[-1][2] / PR["water"]      # mm
assert round(FILM_MODEL, 2) == 0.16                               # the correlation has 0.21, the newer formula 0.17


def wild(n=160):
    """The speed across the pipe in turbulent flow, as (distance from the middle from 0 to 1, speed divided by the mean speed)."""
    table = layers(PR["water"], HALF)
    pts = [(1 - y / HALF, u) for y, u, _ in table]
    mean = sum(0.5 * (a[1] + b[1]) * (a[0] ** 2 - b[0] ** 2) for a, b in zip(pts, pts[1:]))
    return [(r, u / mean) for r, u in pts[:: max(len(pts) // n, 1)]] + [(0.0, pts[-1][1] / mean)]


assert 1.15 < wild()[-1][1] < 1.30


def nusselt(re, pr):
    """The common correlation for heat in a smooth pipe."""
    return 0.023 * re**0.8 * pr ** (1 / 3)


def newer(re, pr):
    """The formula of Gnielinski, from lienhard2024, with the friction factor of a smooth pipe."""
    f = friction(re)
    return f / 8 * (re - 1000) * pr / (1 + 12.7 * math.sqrt(f / 8) * (pr ** (2 / 3) - 1))


assert round(nusselt(2e4, PR["water"])) == 121 and round(newer(2e4, PR["water"])) == 147


# ---------------------------------------------------------------------------------------------- the points of 1914
INK = {"water": WATER, "air": MOLECULES, "oil": STILL}
SHAPE = {3.61: "cross", 7.125: "diamond", 12.55: "circle", 28.55: "square", 126.2: "up", 101.3: "down"}


@lru_cache(maxsize=None)
def points():
    """(fluid, diameter in mm, speed in m/s, friction in Pa, Reynolds number, friction factor) for the 74 points of stantonpannell1914."""
    out = []
    with open(ROOT / "data/T2/smooth-pipes/extract/friction.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            out.append((r["fluid"], round(10 * float(r["diameter_cm"]), 3), float(r["mean_speed_cm_s"]) / 100, float(r["wall_friction_dyn_cm2"]) / 10,
                        float(r["reynolds"]), 8 * float(r["ratio_times_100"]) / 100))
    return out


assert len(points()) == 74 and {p[1] for p in points()} == set(SHAPE)


# ---------------------------------------------------------------------------------------------- the wet cloth
def pressure(t):
    """The vapour pressure of water in kPa at t °C (formula of Buck; it agrees with iapws2012 within 0.1 percent here)."""
    return 0.61121 * math.exp((18.678 - t / 234.5) * t / (257.14 + t))


def humidity(p):
    return 0.622 * p / (101.325 - p)


FACTOR = round((AIR["eta"] / AIR["rho"] / D_VAPOUR / PR["air"]) ** (2 / 3), 3)
assert round(FACTOR, 2) == 0.90


def heat_in(t, tw, h=40.0):
    """The heat in W/m^2 that comes from the air to the cloth."""
    return h * (t - tw)


def heat_out(tw, t, rh, h=40.0):
    """The heat in W/m^2 that the vapour takes away."""
    return h / (AIR["cp"] * FACTOR) * (2.501e6 - 2360 * tw) * (humidity(pressure(tw)) - humidity(rh * pressure(t)))


def wet(t, rh):
    lo, hi = -10.0, t
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if heat_in(t, m) > heat_out(m, t, rh) else (lo, m)
    return m


assert [round(wet(*a), 1) for a in ((25, 0.5), (35, 0.2), (35, 0.8))] == [17.6, 18.2, 31.7]


def thermometer(c, x, y, h, level, cloth=False, r=0.17):
    """A thermometer with its bulb at (x, y). level goes from 0 to 1."""
    c.rounded_rect(x - 0.11, y, x + 0.11, y + h, 0.1, color="ink", width=0.9, fill="white", layer=FILL)
    c.circle((x, y), r, fill=HEAT, color="ink", width=0.9, layer=MAIN)
    c.segment((x, y), (x, y + 0.25 + level * (h - 0.4)), color=HEAT, width=2.4, layer=MAIN)
    for k in range(1, 9):
        z = y + 0.25 + k / 9 * (h - 0.4)
        c.segment((x + 0.11, z), (x + 0.2, z), color="ink", width=0.5)
    if cloth:
        c.rounded_rect(x - 0.25, y - 0.27, x + 0.25, y + 0.5, 0.14, color=WATER, width=1.1, fill=tint(WATER, 0.7), layer=MARK)
        for i in range(4):
            for j in range(2):
                c.segment((x - 0.17 + 0.2 * j, y - 0.13 + 0.17 * i), (x - 0.03 + 0.2 * j, y - 0.13 + 0.17 * i), color=WATER, width=0.6, layer=MARK)


# ---------------------------------------------------------------------------------------------- tanks
def tank(c, x, y, w, h=None, full=0.82, colour=WATER, stirrer=True, width=1.4, blade=1 / 3):
    """A tank that is open above, with a stirrer. (x, y) is the lower left corner, w the width, h the height, full the level."""
    h = w * 1.18 if h is None else h
    rect(c, x, y, x + w, y + full * h, colour=None, fill=colour, k=0.82, width=0, layer=BACK)
    c.segment((x, y + full * h), (x + w, y + full * h), color=colour, width=0.7)
    c.path([(x, y + h), (x, y), (x + w, y), (x + w, y + h)], color="ink", width=width)
    if stirrer:
        m, b, z = x + w / 2, w * blade, y + 0.27 * h
        c.segment((m, y + 1.12 * h), (m, z), color="ink", width=max(0.7, 0.8 * width))
        t = max(0.035 * w, 0.02)
        c.polygon([(m - b / 2, z - t), (m + b / 2, z - t), (m + b / 2, z + t), (m - b / 2, z + t)], fill="ink", color="ink", width=0.5)


WIDE = 10 * (4 / math.pi) ** (1 / 3)                                # cm, the tank of 1 L that is as high as it is wide
TURNS, BLADE, POWER_NUMBER = 10.0, WIDE / 300, 5.0                  # turns in a second, m, a round number
SMALL = {"power": POWER_NUMBER * 1000 * TURNS**3 * BLADE**5, "tip": math.pi * TURNS * BLADE,
         "time": 5.2 / POWER_NUMBER ** (1 / 3) * 9 / TURNS}
assert round(WIDE, 1) == 10.8 and [round(SMALL[k], 2) for k in ("power", "tip", "time")] == [0.31, 1.14, 2.74]


def grow(keep, k=10.0):
    """The factors for a tank with k times the length, when one thing stays: 'power', 'tip', 'number' or 'time'."""
    n = {"power": k ** (-2 / 3), "tip": 1 / k, "number": k**-2, "time": 1.0}[keep]
    return {"turns": n, "power": n**3 * k**2, "tip": n * k, "time": 1 / n, "number": n * k**2, "wall": 1 / k}


assert [round(grow("power")[s], 2) for s in ("turns", "tip", "time", "number")] == [0.22, 2.15, 4.64, 21.54]


__all__ = ["AIR", "BACK", "BLADE", "D_SUGAR", "D_VAPOUR", "DRAG_SPEED", "FACTOR", "FILL", "FILM", "FILM_MODEL", "FRICTION", "F_PIPE", "GREY", "HALF", "HEAT",
           "H_PIPE", "INK", "J_PIPE", "LIQUID", "MAIN", "MARK", "MOLECULES", "MOMENTUM", "NU", "NU_PIPE", "PIPE", "PR", "RE_PIPE", "SHAPE", "SMALL", "SPEED",
           "STILL", "SYRUP", "TURNS", "WALL", "WATER", "WIDE", "eddy", "friction", "graph", "grow", "heat_in", "heat_out", "humidity", "layers", "logs", "mark", "math",
           "mixing", "newer", "nusselt", "page", "person", "points", "pressure", "random", "rect", "stream", "tank", "ten", "thermometer", "tint",
           "warm", "wet", "wild", "words"]
