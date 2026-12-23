"""Shared by the figures of P3, Chapter 12: the tables behind the chapter, the valleys, the map of two reactions, and tables
as pictures.

The Gibbs energy has the colour of the volume. A and the reactants are blue, B and the products are brown, and a letter or a
word repeats each colour. The canvas is in centimetres (_p3.page).
"""

import csv
import math
from functools import lru_cache
from pathlib import Path

import numpy as np
from _p3 import GIBBS, GREY, STOCK, STRUT, page, tint
from _p3_07 import cup, fluid, lines, minus, words
from _p3_numbers import R

from chb.figlib import BACK, MARK
from chb.figlib import physics as ph
from chb.figlib.particles import tex as _tex

LEFT, RIGHT = "#1F6FB8", "#A8601C"                          # A and the reactants; B and the products
GAS = {"CO": "#374151", "H2O": "#1F6FB8", "CO2": "#A8601C", "H2": "#15803D"}
BAD = "#BE123C"
RT = R * 298.15 / 1000                                      # kJ/mol at 25 °C
RT1000 = R
assert round(RT, 3) == 2.479 and round(RT1000, 3) == 8.314


def rt(kelvin):
    return R * kelvin / 1000


# ------------------------------------------------------------------------------- the tables
DATA = Path(__file__).parents[2] / "data" / "P3"


def _read(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


_g = {}
for _r in _read(DATA / "water-gas" / "extract" / "gibbs.csv"):
    _g.setdefault(_r["substance"], {})[float(_r["T_K"])] = float(_r["dfG_kJ_per_mol"])
KELVIN = sorted(_g["CO"])
OLD = {float(r["T_K"]): float(r["K_CO_H2O"]) for r in _read(DATA / "water-gas" / "extract" / "wagman1945.csv")}


def formed(substance, kelvin):
    """The Gibbs energy of formation in kJ/mol from the JANAF tables, with a straight line between two rows."""
    t = sorted(_g[substance])
    return float(np.interp(kelvin, t, [_g[substance][x] for x in t]))


def shift(kelvin):
    """Delta G° of CO + H2O = CO2 + H2, in kJ/mol."""
    return formed("CO2", kelvin) - formed("CO", kelvin) - formed("H2O", kelvin)


def on_carbon(kelvin):
    """Delta G° of C + H2O = CO + H2, in kJ/mol."""
    return formed("CO", kelvin) - formed("H2O", kelvin)


def constant(gibbs, kelvin):
    return math.exp(-gibbs / rt(kelvin))


def share(k):
    """The share that has reacted at balance, from one mole of each side of A + B = C + D."""
    return math.sqrt(k) / (1 + math.sqrt(k))


assert round(shift(1000), 3) == -3.021 and round(shift(298.15), 3) == -28.644
assert round(constant(shift(1000), 1000), 3) == 1.438 and round(share(constant(shift(1000), 1000)), 3) == 0.545


# ------------------------------------------------------------------------------- the roads
def xln(x):
    return x * math.log(x) if x > 0 else 0.0


def valley(x, gibbs, r=RT):
    """G of one mole of A and B in kJ, counted from pure A."""
    return x * gibbs + r * (xln(x) + xln(1 - x))


def bottom(gibbs, r=RT):
    """The share of B at the lowest point."""
    return 1 / (1 + math.exp(gibbs / r))


def road(x, kelvin=1000.0):
    """G of one mole of CO with one mole of steam after the extent x, in kJ from the four gases unmixed."""
    return x * shift(kelvin) + 2 * rt(kelvin) * (_mix(1 - x) + _mix(x))


def _mix(n):
    """n ln(n/2): the amount n of a gas, twice, in 2 mol."""
    return n * math.log(n / 2) if n > 0 else 0.0


def slope(x, kelvin=1000.0):
    return shift(kelvin) + 2 * rt(kelvin) * math.log(x / (1 - x))


assert (round(road(0), 2), round(road(1), 2), round(road(0.5453), 2)) == (-11.53, -14.55, -24.63)
assert round(slope(0.1), 2) == -39.56 and abs(slope(0.5453)) < 0.01


# ------------------------------------------------------------------------------- steam on carbon: two extents
def height(a, b, kelvin=1000.0):
    """G in kJ of one mole of steam over carbon after the extents a (C + H2O) and b (CO + H2O), from pure steam at 1 bar."""
    n = {"H2O": 1 - a - b, "CO": a - b, "CO2": b, "H2": a + b}
    if min(n.values()) < -1e-12:
        return math.inf
    total, r = 1 + a, rt(kelvin)
    return a * on_carbon(kelvin) + b * shift(kelvin) + r * sum(v * math.log(v / total) for v in n.values() if v > 0)


@lru_cache(maxsize=None)
def at_rest(kelvin):
    """The two extents at the lowest point, from the ratio r = p(H2O)/p(H2)."""
    k1, k2 = constant(on_carbon(kelvin), kelvin), constant(shift(kelvin), kelvin)

    def gas(r):
        co, co2 = k1 * r, k1 * k2 * r * r
        h2 = co + 2 * co2
        return {"H2": h2, "CO": co, "CO2": co2, "H2O": r * h2}

    lo, hi = 1e-9, 1e3
    for _ in range(200):
        m = math.sqrt(lo * hi)
        lo, hi = (m, hi) if sum(gas(m).values()) < 1 else (lo, m)
    p = gas(lo)
    steam = p["H2O"] + p["H2"]                               # all of it came in as steam
    return (p["CO"] + p["CO2"]) / steam, p["CO2"] / steam, p


A0, B0, P0 = at_rest(1000.0)
assert (round(A0, 4), round(B0, 4), round(height(A0, B0), 2)) == (0.7496, 0.1266, -22.02)
assert [round(P0[g], 4) for g in ("H2", "CO", "CO2", "H2O")] == [0.5008, 0.3561, 0.0724, 0.0708]


def ring(level, fn=height, at=(A0, B0), n=360):
    """The pieces of the line where fn has this level: rays from the lowest point, cut where the map ends. Along each ray fn
    climbs, because the map is one bowl, so halving the interval finds the place."""
    def cut(u, below):
        lo, hi = 0.0, 3.0
        for _ in range(50):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if below(at[0] + m * u[0], at[1] + m * u[1]) else (lo, m)
        return lo

    pieces, now = [], []
    for k in range(n + 1):
        u = (math.cos(2 * math.pi * k / n), math.sin(2 * math.pi * k / n))
        end = cut(u, lambda x, y: math.isfinite(fn(x, y)))
        d = cut(u, lambda x, y: fn(x, y) < level)
        if d < end - 1e-9:
            now.append((at[0] + d * u[0], at[1] + d * u[1]))
        elif now:
            pieces.append(now)
            now = []
    if now:
        pieces.append(now)
    if len(pieces) > 1 and math.dist(pieces[0][0], pieces[-1][-1]) < 0.03:
        pieces[0] = pieces.pop() + pieces[0]
    return [p for p in pieces if len(p) > 1]


def _inside(piece, window):
    """The parts of a line of points inside the window."""
    if not window:
        return [piece]
    parts, now = [], []
    for q in piece:
        if window[0] <= q[0] <= window[1] and window[2] <= q[1] <= window[3]:
            now.append(q)
        elif now:
            parts.append(now)
            now = []
    return [p for p in (*parts, now) if len(p) > 1]


def land(c, f, levels, kelvin=1000.0, window=None):
    """The map of steam on carbon in the frame f: its border and its lines of equal height. window = (x0, x1, y0, y1) shows
    only this part."""
    if window:
        x0, x1, y0, y1 = window
        border = [f(x0, y0), f(x0, y1), f(1 - y1, y1), f(x1, 1 - x1), f(x1, y0)]
    else:
        border = [f(0, 0), f(0.5, 0.5), f(1, 0)]
    c.path(border, closed=True, color=None, fill=tint(GIBBS, 0.93), layer=BACK)
    a, b, _ = at_rest(kelvin)
    for v in levels:
        for piece in ring(v, lambda x, y: height(x, y, kelvin), (a, b)):
            for part in _inside(piece, window):
                c.path([f(*q) for q in part], color=GIBBS, width=0.8)
    if window:
        c.path([f(1 - y1, y1), f(x1, 1 - x1)], color="ink", width=0.9)
    else:
        c.path(border, closed=True, color="ink", width=0.9)


# ------------------------------------------------------------------------------- drawing
def dot(c, p, colour="ink", r=0.09, open_=False):
    c.circle(p, r, color=colour if open_ else None, fill="white" if open_ else colour, width=1.1 if open_ else 0.8, layer=MARK)


def grid(c, x, top, widths, rows, head=None, row=0.62, colours=None, align=None, first=None):
    """A table as a picture with its upper left corner at (x, top). A cell that starts with $ is math. colours paints a
    column, first is the width of the line under the head. Gives the middle height of each row."""
    n, out = len(rows), []
    align = align or ["center"] * len(widths)
    xs = [x + sum(widths[:k]) for k in range(len(widths) + 1)]
    y = top
    if head:
        for k, t in enumerate(head):
            _cell(c, xs[k], xs[k + 1], y - row / 2, t, align[k], (colours or {}).get(k, "mutedtext"))
        y -= row
        c.segment((x, y), (xs[-1], y), color="ink", width=first or 0.9)
    for j, r in enumerate(rows):
        if j % 2 == 0:
            c.path([(x, y), (xs[-1], y), (xs[-1], y - row), (x, y - row)], closed=True, color=None, fill="#F3F4F6", layer=BACK)
        for k, t in enumerate(r):
            _cell(c, xs[k], xs[k + 1], y - row / 2, t, align[k], (colours or {}).get(k, "ink"))
        out.append(y - row / 2)
        y -= row
    c.segment((x, y), (xs[-1], y), color="ink", width=0.9)
    assert len(out) == n
    return out


def _cell(c, x0, x1, y, t, align, colour):
    if not t:
        return
    t = t if t.startswith("$") else STRUT + t
    if align == "left":
        c.text((x0 + 0.08, y), t, pos="right", color=colour, gap=1)
    else:
        c.text(((x0 + x1) / 2, y), t, color=colour)


def tex(species):
    """A formula as math."""
    return f"${_tex(species)}$"


def signed(v, digits=1):
    """A number with its sign, and a true minus."""
    return ("+" if v > 0 else "") + minus(v, digits)


def cross(c, p, r=0.28, colour=BAD, width=2.2):
    for s in (-1, 1):
        c.segment((p[0] - r, p[1] - s * r), (p[0] + r, p[1] + s * r), color=colour, width=width)


__all__ = ["A0", "B0", "BACK", "BAD", "DATA", "GAS", "GIBBS", "GREY", "KELVIN", "LEFT", "MARK", "OLD", "P0", "R", "RIGHT", "RT",
           "STOCK", "at_rest", "bottom", "constant", "cross", "cup", "dot", "fluid", "formed", "grid", "height", "land", "lines",
           "minus", "on_carbon", "page", "ph", "ring", "road", "rt", "share", "shift", "signed", "slope", "tex", "tint", "valley",
           "words", "xln"]
