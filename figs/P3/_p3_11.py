"""Shared by the figures of P3, Chapter 11 "Salt on the Road": the tables of freezing points and of solubility from data/P3/freezing-lowerings-1928,
the activity of water beside ice, the map of salt and water, and a few things that come back: ions, sugar, a frame of ice, a bent tube.

    lowering("NaCl", 1.0)                     # 3.37 K
    strength("NaCl", 10)                      # 2.80 mol/kg, the brine that stands beside ice at -10 degrees
    lna(10)                                   # -0.0973, the logarithm of the activity of water beside ice at -10 degrees
    percent(2.80)                             # 14.1 percent of salt by mass

Ice is blue, pure water is green, salt water is brown and sugar is red on each page of the chapter, and a word stands beside each colour.
The canvas is in centimetres.
"""

import csv
import math
import random

from _p3_09 import (BLUE, GLASS, GREY, HEAT, ICE, POOL, R, STEEL, STRUT, T0, WATER, arrowhead, ball, curve, dot, draw, gap, graph, note, page, panel,
                    physics, rect, thermo, tint, top, under, water, words)

BRINE, SUGAR, SODIUM, CHLORIDE, HYDRATE, STEAM = "#B45309", "#BE123C", "#7C3AED", "#4D7C0F", "#6D28D9", "#475569"
SALT_WATER, SWEET = tint(BRINE, 0.84), tint(SUGAR, 0.88)
MW, MELT, STEP = 0.018015268, 6008.0, 38.07          # kg/mol, J/mol, J/(mol K): water minus ice
MASS = {"NaCl": 58.443, "CaCl2": 110.98, "MgCl2": 95.211, "MgSO4": 120.37, "sucrose": 342.30, "glucose": 180.16, "glycerol": 92.09, "ethanol": 46.07,
        "urea": 60.06}

# --------------------------------------------------------------------------------------------- the tables
LOWERINGS = {}
with open("data/P3/freezing-lowerings-1928/extract/lowerings.csv", encoding="utf-8") as _f:
    for _r in csv.DictReader(_f):
        LOWERINGS.setdefault(_r["solute"], []).append((float(_r["molality"]), float(_r["lowering_per_mole"])))
with open("data/P3/freezing-lowerings-1928/extract/salt-solubility.csv", encoding="utf-8") as _f:
    SOLUBLE = [(_r["solid"], float(_r["t_C"]), float(_r["molality"])) for _r in csv.DictReader(_f)]
MORSE = {}
with open("data/P3/morse-1914/extract/table-60.csv", encoding="utf-8") as _f:
    MORSE["pressure"] = [{k: float(v) for k, v in _r.items() if v} for _r in csv.DictReader(_f)]
with open("data/P3/morse-1914/extract/table-7.csv", encoding="utf-8") as _f:
    MORSE["volume"] = [float(_r["solution_cm3"]) for _r in csv.DictReader(_f)]
with open("data/P3/morse-1914/extract/table-8.csv", encoding="utf-8") as _f:
    MORSE["lowering"] = [float(_r["cane_sugar_K"]) for _r in csv.DictReader(_f)]


def lowering(solute, m):
    """How many kelvin a solution of m mol/kg freezes below pure water. The lowering for each mole is straight between two rows."""
    rows = LOWERINGS[solute]
    if m <= rows[0][0]:
        return m * rows[0][1]
    for a, b in zip(rows, rows[1:]):
        if a[0] <= m <= b[0]:
            return m * (a[1] + (m - a[0]) / (b[0] - a[0]) * (b[1] - a[1]))
    raise ValueError(f"the table of {solute} ends at {rows[-1][0]:g} mol/kg")


def strength(solute, below):
    """The molality of the solution that stands beside ice at `below` kelvin under 0 degrees."""
    lo, hi = 0.0, LOWERINGS[solute][-1][0]
    for _ in range(70):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if lowering(solute, mid) < below else (lo, mid)
    return lo


def percent(m, solute="NaCl"):
    g = m * MASS[solute]
    return 100 * g / (1000 + g)


def molality(w, solute="NaCl"):
    return 1000 * w / (100 - w) / MASS[solute]


def freezes(w, solute="NaCl"):
    """The temperature in degrees at which the first ice comes out of a mixture with w percent of the solute."""
    return -lowering(solute, molality(w, solute))


def lna(below):
    """The logarithm of the activity of water that stands beside ice at `below` kelvin under 0 degrees."""
    T = T0 - below
    return (MELT - STEP * T0) / R * (1 / T0 - 1 / T) + STEP / R * math.log(T / T0)


LOWEST = -21.1                                               # degrees, ice, brine and the hydrate side by side
HYDRATED = [(t, percent(m)) for s, t, m in SOLUBLE if "2H2O" in s]
PLAIN = [(t, percent(m)) for s, t, m in SOLUBLE if s.endswith("NaCl")]
EDGE = HYDRATED[0][1]                                        # percent of salt in the lowest liquid


def salty_side(t):
    """The most salt in percent that a brine can hold at t degrees."""
    rows = HYDRATED if t <= HYDRATED[-1][0] else sorted(PLAIN)
    for a, b in zip(rows, rows[1:]):
        if a[0] <= t <= b[0]:
            return a[1] + (t - a[0]) / (b[0] - a[0]) * (b[1] - a[1])
    raise ValueError(t)


assert round(EDGE, 1) == 23.3 and round(percent(strength("NaCl", 10)), 1) == 14.1 and round(freezes(10), 1) == -6.5
assert round(lowering("NaCl", 1.0), 2) == 3.37 and round(math.exp(lna(21.1)), 3) == 0.814 and round(-R * (T0 - 5) * lna(5)) == 108


def ice_curve(n=120, high=0.0):
    """The curve of the ice as (percent, degrees), from pure water to the lowest point."""
    return [(0.0, high)] + [(w := EDGE * k / n, freezes(w)) for k in range(1, n)] + [(EDGE, LOWEST)]


def salt_curve(high=10.0):
    """The curve of the salt as (percent, degrees), from the lowest point upward."""
    ts = [LOWEST, -20, -15, -10, -5, 0.15, *[t for t in (5, 10, 15, 20, 25, 30) if t <= high]]
    return [(salty_side(t), t) for t in ts]


def salt_map(c, box, xr=(0, 30), yr=(-30, 10), xt=(0, 5, 10, 15, 20, 25, 30), yt=(-30, -20, -10, 0, 10), names="all", size="", fills=True):
    """The map of salt and water with its fields. Gives the frame."""
    f = physics.Frame(c, xr, yr, box=box)
    ice, salt = ice_curve(), salt_curve(yr[1])
    if fills:
        c.path([tuple(f(*p)) for p in ice + salt + [(0, yr[1])]], closed=True, fill=tint(BRINE, 0.86), color=None)
        c.path([tuple(f(*p)) for p in ice + [(0, LOWEST)]], closed=True, fill=tint(ICE, 0.87), color=None)
        right = salt[:6] + [(xr[1], 0.15), (xr[1], LOWEST)]
        c.path([tuple(f(*p)) for p in right], closed=True, fill=tint(HYDRATE, 0.88), color=None)
        c.path([tuple(f(*p)) for p in salt[5:] + [(xr[1], yr[1]), (xr[1], 0.15)]], closed=True, fill=tint(GREY, 0.8), color=None)
        rect(c, *f(0, yr[0]), *f(xr[1], LOWEST), tint(STEAM, 0.86), None)
    f.axes("", "", "", "", xticks=list(xt), yticks=list(yt), over=0.12)
    draw(c, f, ice, ICE, 2.0)
    draw(c, f, salt, HYDRATE, 2.0)
    draw(c, f, [(0, LOWEST), (xr[1], LOWEST)], "ink", 1.4)
    draw(c, f, [(salt[5][0], 0.15), (xr[1], 0.15)], "ink", 0.9)
    dot(c, f(EDGE, LOWEST), "ink", 0.08)
    if names == "all":
        words(c, *f(13, 3.5), "brine", BRINE, size=size)
        words(c, *f(5.2, -14.5), "ice and brine", ICE, size=size)
        words(c, *f(12, -25.7), "ice and hydrate, both solid", STEAM, size=size)
    words(c, (box[0] + box[2]) / 2, box[1] - 0.85, "percent of salt in the whole cup", "mutedtext")
    top(c, box[3] + 0.42, "°C", box[0] - 0.7)
    return f


# --------------------------------------------------------------------------------------------- things
def sign(c, x, y, a, plus, colour="white", width=1.0):
    c.segment((x - a, y), (x + a, y), color=colour, width=width)
    if plus:
        c.segment((x, y - a), (x, y + a), color=colour, width=width)


def ion(c, x, y, r=0.16, plus=True, charge=1, colour=None):
    """An ion with its sign, twice if it carries two charges. The positive ions are violet and smaller, the negative ones green."""
    r = 0.82 * r if plus else 1.1 * r
    c.circle((x, y), r, n=36, fill=colour or (SODIUM if plus else CHLORIDE), color="ink", width=0.6)
    if charge == 1:
        sign(c, x, y, 0.5 * r, plus)
    else:
        for d in (-0.45, 0.45):
            sign(c, x + d * r, y, 0.32 * r, plus, width=0.9)


def sugar(c, x, y, r=0.2, turn=0.0, fill=None):
    """One molecule of sugar as two six-cornered rings."""
    for s in (-1, 1):
        a = math.radians(turn)
        mx, my = x + s * 0.86 * r * math.cos(a), y + s * 0.86 * r * math.sin(a)
        c.path([(mx + r * math.cos(a + math.radians(60 * k + 30)), my + r * math.sin(a + math.radians(60 * k + 30))) for k in range(6)], closed=True,
               fill=fill or tint(SUGAR, 0.35), color="ink", width=0.6)


def places(n, box, apart, seed=1, keep=None, taken=()):
    """n places in a box that keep a distance from each other and from the places taken."""
    rng, out = random.Random(seed), list(taken)
    first = len(out)
    for _ in range(60000):
        if len(out) - first == n:
            break
        x, y = rng.uniform(box[0], box[2]), rng.uniform(box[1], box[3])
        if (keep is None or keep(x, y)) and all((x - u) ** 2 + (y - v) ** 2 >= apart ** 2 for u, v in out):
            out.append((x, y))
    if len(out) - first < n:
        raise ValueError(f"only {len(out) - first} of {n} places are free")
    return out[first:]


def frame_of_ice(c, x0, y0, columns, rows, a=0.5, r=0.13, seed=3):
    """Ice as a flat frame of six-cornered rooms: a molecule of water at each corner. a is the side of a room. Gives the corners."""
    corners, lines = {}, set()
    w = a * math.sqrt(3)
    for j in range(rows):
        for i in range(columns):
            mx, my = x0 + w * (i + 0.5 * (j % 2) + 0.5), y0 + a * (1.5 * j + 1)
            ring = [(round(mx + a * math.sin(math.radians(60 * k)), 3), round(my + a * math.cos(math.radians(60 * k)), 3)) for k in range(6)]
            for p in ring:
                corners[p] = p
            lines |= {tuple(sorted((p, q))) for p, q in zip(ring, ring[1:] + ring[:1])}
    for p, q in sorted(lines):
        c.segment(p, q, color=ICE, width=0.9, dash="dotted")
    rng = random.Random(seed)
    for x, y in sorted(corners):
        water(c, x, y, r, 60 * rng.randint(0, 5) + 30)
    return sorted(corners)


def beaker(c, x, y, w, h, level=0.6, fill=POOL, colour=WATER, width=1.4):
    """An open beaker. (x, y) is the middle of its floor. Gives the height of the liquid."""
    top_ = y + level * h
    if level:
        rect(c, x - w / 2, y, x + w / 2, top_, fill, None)
        c.segment((x - w / 2, top_), (x + w / 2, top_), color=colour, width=0.9)
    c.path([(x - w / 2 - 0.08, y + h), (x - w / 2, y + h - 0.08), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h - 0.08), (x + w / 2 + 0.08, y + h)],
           color="ink", width=width)
    return top_


def tube(c, x, y, s=1.0, left=2.0, right=2.0, high=3.4, half=1.0, bore=0.7, fills=(POOL, SWEET), colours=(WATER, SUGAR), pores=5):
    """A tube bent to a U with a wall at its lowest place. (x, y) is the middle of the lower side, left and right are the levels.
    Gives the places of the two levels and of the wall."""
    a, b = half + bore / 2, half - bore / 2                  # the outer and the inner half width
    def bow(r, t0, t1, n=24):
        return [(x + s * r * math.sin(math.radians(t0 + (t1 - t0) * k / n)), y + s * (a - r * math.cos(math.radians(t0 + (t1 - t0) * k / n)))) for k in range(n + 1)]
    for sg, h, fill, col in ((-1, left, fills[0], colours[0]), (1, right, fills[1], colours[1])):
        c.path([(x + sg * s * a, y + s * h), *bow(a, sg * 90, 0), *bow(b, 0, sg * 90), (x + sg * s * b, y + s * h)], closed=True, fill=fill, color=None)
        c.segment((x + sg * s * a, y + s * h), (x + sg * s * b, y + s * h), color=col, width=1.4)
    c.path([(x - s * a, y + s * high), *bow(a, -90, 90, 48), (x + s * a, y + s * high)], color="ink", width=1.4)
    c.path([(x - s * b, y + s * high), *bow(b, -90, 90, 48), (x + s * b, y + s * high)], color="ink", width=1.4)
    step = s * bore / pores
    for k in range(pores):
        c.segment((x, y + step * (k + 0.2)), (x, y + step * (k + 0.8)), color="ink", width=2.6)
    return {"left": (x - s * half, y + s * left), "right": (x + s * half, y + s * right), "wall": (x, y + s * bore / 2), "a": s * a, "b": s * b}


def sieve(c, x, y0, y1, holes=6, width=3.4, share=0.62):
    """A wall with holes, seen from the side."""
    step = (y1 - y0) / holes
    for k in range(holes):
        c.segment((x, y0 + step * (k + (1 - share) / 2)), (x, y0 + step * (k + (1 + share) / 2)), color="ink", width=width)


def lines(c, x, y, rows, colour="ink", pos="center", drop=0.42, **kw):
    """Some lines of words, the first one at (x, y)."""
    for k, t in enumerate(rows):
        words(c, x, y - drop * k, t, colour, pos=pos, **kw)


def minus(v, digits=0):
    """A number with a true minus sign, for a label in words."""
    return ("−" if v < 0 else "") + f"{abs(v):.{digits}f}"


__all__ = ["BLUE", "BRINE", "CHLORIDE", "EDGE", "GLASS", "GREY", "HEAT", "HYDRATE", "HYDRATED", "ICE", "LOWERINGS", "LOWEST", "MASS", "MORSE", "MW", "PLAIN", "POOL", "R", "SALT_WATER",
           "SODIUM", "SOLUBLE", "STEAM", "STEEL", "STRUT", "SUGAR", "SWEET", "T0", "WATER", "arrowhead", "ball", "beaker", "curve", "dot", "draw", "frame_of_ice", "freezes", "gap",
           "graph", "ice_curve", "ion", "lines", "lna", "lowering", "minus", "molality", "note", "page", "panel", "percent", "physics", "places", "rect", "salt_curve",
           "salt_map", "salty_side", "sieve", "sign", "strength", "sugar", "thermo", "tint", "top", "tube", "under", "water", "words"]
