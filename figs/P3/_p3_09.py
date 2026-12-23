"""Shared by the figures of P3, Chapter 9 "Ice, Water, Steam": the lines of water and of other substances from data/P3/vapour-lines, the
potentials of ice, water and steam near 0 degrees, and a few things that come back: small molecules of water, a pot, a flame.

    vapour(323.15)                            # 0.1235 bar, water
    boiling(0.337)                            # the kelvin at which water has this pressure
    melting(268.15)                           # Pa, the pressure at which ice melts there
    gap(263.15)                               # 213 J/mol, water above ice

Ice is blue, water is green and steam is brown on each page of the chapter, and a word stands beside each colour. The canvas is in centimetres.
"""

import csv
import math

from _p3 import ENTROPY, GIBBS, GREY, HEAT, MATTER, STOCK, STRUT, WORK, page, tint
from _p3_03 import flame, grey, note, rect, thermo, words
from _p3_05 import ball, curve, dot, draw, spring, top, under

from chb.figlib import physics

R = 8.314462618
ATM = 101325.0
ICE, WATER, STEAM = "#1D4ED8", "#0D7C72", "#B45309"
BLUE, POOL, STEEL, GLASS = "#DCE8FB", "#D5EDEA", "#B4BBC4", "#EAF0F5"
SOLID, LIQUID, GAS = tint(ICE, 0.86), tint(WATER, 0.86), tint(STEAM, 0.86)
OXYGEN, HYDROGEN = "#DC2626", "#F3F4F6"
T0, TB = 273.15, 373.12

# --------------------------------------------------------------------------------------------- the tables
LINES = {}
with open("data/P3/vapour-lines/extract/lines.csv", encoding="utf-8") as _f:
    for _r in csv.DictReader(_f):
        LINES.setdefault(_r["substance"], []).append(tuple(float(_r[k]) for k in (
            "T_K", "p_bar", "V_liquid_L_per_mol", "V_vapour_L_per_mol", "H_liquid_kJ_per_mol", "H_vapour_kJ_per_mol")))
with open("data/P3/vapour-lines/extract/ice-line-coefficients.csv", encoding="utf-8") as _f:
    _C = {(r["equation"], r["symbol"]): float(r["value"]) for r in csv.DictReader(_f)}


def vapour(T, name="water"):
    """The pressure in bar at which the liquid and its vapour stand side by side: ln p straight in 1/T between two rows of the table."""
    rows = LINES[name]
    for a, b in zip(rows, rows[1:]):
        if a[0] <= T <= b[0]:
            x = (1 / T - 1 / a[0]) / (1 / b[0] - 1 / a[0])
            return math.exp((1 - x) * math.log(a[1]) + x * math.log(b[1]))
    raise ValueError(f"the table of {name} goes from {rows[0][0]:g} to {rows[-1][0]:g} K")


def boiling(p, name="water"):
    """The temperature in K at which the vapour pressure is p bar."""
    lo, hi = LINES[name][0][0], LINES[name][-1][0]
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if vapour(mid, name) < p else (lo, mid)
    return lo


def melting(T):
    """The pressure in Pa at which ice melts at T, from 251.165 to 273.16 K."""
    x = T / _C["melting", "T"]
    return _C["melting", "p"] * (1 + sum(_C["melting", f"a{i}"] * (1 - x ** _C["melting", f"b{i}"]) for i in (1, 2, 3)))


def melting_dense(T):
    """The pressure in Pa at which ice III, V or VI melts at T, from 251.165 to 355 K."""
    name = "melting-iii" if T < _C["melting-v", "T"] else "melting-v" if T < _C["melting-vi", "T"] else "melting-vi"
    return 1e6 * _C[name, "p_MPa"] * (1 - _C[name, "a"] * (1 - (T / _C[name, "T"]) ** _C[name, "b"]))


def ice_vapour(T):
    """The pressure in Pa of the vapour of ice at T."""
    x = T / _C["sublimation", "T"]
    return _C["sublimation", "p"] * math.exp(sum(_C["sublimation", f"a{i}"] * x ** _C["sublimation", f"b{i}"] for i in (1, 2, 3)) / x)


# --------------------------------------------------------------------------------------------- the potentials
CP_ICE, CP_WATER, CP_STEAM = 37.6, 75.3, 37.0     # J/(mol K)
S_ICE, S_WATER, S_STEAM = 41.3, 63.3, 196.2       # ice and water at 273.15 K, steam at 373.12 K


def _fall(T, S, Tr, cp):
    """How far a potential goes from Tr to T, if the entropy is S at Tr and the heat capacity is constant."""
    return -(S - cp) * (T - Tr) - cp * (T * math.log(T / Tr))


def mu(phase, T):
    """The potential in J/mol at 1 atm, zero for ice and water at 273.15 K."""
    if phase == "ice":
        return _fall(T, S_ICE, T0, CP_ICE)
    if phase == "water":
        return _fall(T, S_WATER, T0, CP_WATER)
    return mu("water", TB) + _fall(T, S_STEAM, TB, CP_STEAM)


def gap(T):
    """Water minus ice in J/mol at 1 atm."""
    return mu("water", T) - mu("ice", T)


assert [round(gap(273.15 + t)) for t in (-4, -10, -20)] == [87, 213, 412], [gap(273.15 + t) for t in (-4, -10, -20)]
assert abs(vapour(323.15) - 0.1235) < 1e-4 and abs(melting(268.15) / 1e6 - 60.0) < 0.1


# --------------------------------------------------------------------------------------------- things
def water(c, x, y, r=0.16, turn=0.0, colour=OXYGEN):
    """One molecule of water: an oxygen with two hydrogens. turn in degrees is where the opening looks."""
    for d in (-52, 52):
        a = math.radians(turn + d)
        c.circle((x + 1.05 * r * math.cos(a), y + 1.05 * r * math.sin(a)), 0.58 * r, n=24, fill=HYDROGEN, color="ink", width=0.5)
    c.circle((x, y), r, n=32, fill=colour, color="ink", width=0.6)


def bubble(c, x, y, r, colour="white"):
    c.circle((x, y), r, n=48, fill=colour, color=WATER, width=0.8)


def panel(c, x0, y0, x1, y1, title="", colour="muted", fill="white"):
    """A frame with a title in its upper edge."""
    rect(c, x0, y0, x1, y1, fill, colour, 0.8)
    if title:
        words(c, (x0 + x1) / 2, y1 - 0.35, title)


def pot(c, x, y, w, h, level=0.6, fill=POOL):
    """An open pot with water, (x, y) the middle of its floor."""
    rect(c, x - w / 2, y, x + w / 2, y + level * h, fill, None)
    c.segment((x - w / 2, y + level * h), (x + w / 2, y + level * h), color=WATER, width=0.8)
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], color="ink", width=1.8)


def graph(c, xr, yr, box, xt, yt, xname, yname, down=0.85, up=0.45, left=1.0, **kw):
    """A plot with its axes: the name of the lower axis stands under it, that of the upright axis over it."""
    f = physics.Frame(c, xr, yr, box=box)
    f.axes("", "", "", "", xticks=xt, yticks=yt, over=0.12, **kw)
    if xname:
        words(c, (box[0] + box[2]) / 2, box[1] - down, xname, "mutedtext")
    if yname:
        top(c, box[3] + up, yname, box[0] - left)
    return f


def fluid(c, f, T0, T1, line, high, end):
    """The colour of the liquid turns into that of the gas over the end of the vapour line: from T0 to T1 there is no border. line is
    the vapour line up to its end point, high the upper edge of the frame, end the pressure of the end point, both as drawn."""
    n = 40
    a, b = [tuple(int(s[i:i + 2], 16) for i in (1, 3, 5)) for s in (WATER, STEAM)]
    a, b = [tuple(255 - 0.14 * (255 - v) for v in q) for q in (a, b)]
    for k in range(n):
        x0, x1 = T0 + (T1 - T0) * k / n, T0 + (T1 - T0) * (k + 1) / n
        ys = []
        for x in (x0, x1):
            y = end if x >= line[-1][0] else next(p[1] + (q[1] - p[1]) * (x - p[0]) / (q[0] - p[0]) for p, q in zip(line, line[1:]) if p[0] <= x <= q[0])
            ys.append(y)
        shade = "#" + "".join(f"{round(p + (q - p) * (k + 0.5) / n):02X}" for p, q in zip(a, b))
        c.path([tuple(f(x0, ys[0])), tuple(f(x0, high)), tuple(f(x1, high)), tuple(f(x1, ys[1]))], closed=True, fill=shade, color=None)


def syringe(c, x, y, s, mark, pool, bubbles=(), cap=True, fill=POOL):
    """A syringe of 20 mL that stands with its tip up. (x, y) is the middle of its upper inner end, 1 mL is 0.2 s high. The piston
    stands at `mark` mL and `pool` mL of water lie on it. bubbles are places (dx, dy) in the water from 0 to 1."""
    r, u = 0.5 * s, 0.2 * s
    yp = y - mark * u
    rect(c, x - r, yp, x + r, yp + pool * u, fill, None)
    c.segment((x - r, yp + pool * u), (x + r, yp + pool * u), color=WATER, width=0.8)
    for dx, dy, q in bubbles:
        bubble(c, x + dx * r, yp + dy * pool * u, q * s)
    rect(c, x - r, yp - 0.22 * s, x + r, yp, STOCK, "ink", 0.8)
    end = y - 20.5 * u
    foot = min(end - 0.35 * s, yp - 0.22 * s - 1.2 * s)
    rect(c, x - 0.1 * s, foot, x + 0.1 * s, yp - 0.22 * s, STEEL, "ink", 0.7)
    rect(c, x - 0.45 * s, foot - 0.12 * s, x + 0.45 * s, foot, STEEL, "ink", 0.8)
    c.path([(x - 0.75 * s, end), (x - r, end), (x - r, y), (x - 0.13 * s, y + 0.12 * s), (x - 0.13 * s, y + 0.45 * s)], color="ink", width=1.4)
    c.path([(x + 0.75 * s, end), (x + r, end), (x + r, y), (x + 0.13 * s, y + 0.12 * s), (x + 0.13 * s, y + 0.45 * s)], color="ink", width=1.4)
    for m in range(0, 21, 5):
        c.segment((x + r - 0.18 * s, y - m * u), (x + r, y - m * u), color="ink", width=0.8)
    if cap:
        rect(c, x - 0.2 * s, y + 0.3 * s, x + 0.2 * s, y + 0.62 * s, HEAT, "ink", 0.8)
    return {"piston": yp, "surface": yp + pool * u, "foot": foot, "end": end}


def arrowhead(c, p, q, colour="ink", width=1.4, **kw):
    c.arrow(p, q, color=colour, width=width, **kw)


__all__ = ["ATM", "BLUE", "CP_ICE", "CP_STEAM", "CP_WATER", "ENTROPY", "GAS", "GIBBS", "GLASS", "GREY", "HEAT", "HYDROGEN", "ICE", "LINES", "LIQUID",
           "MATTER", "OXYGEN", "POOL", "R", "SOLID", "STEAM", "STEEL", "STOCK", "STRUT", "S_ICE", "S_STEAM", "S_WATER", "T0", "TB", "WATER", "WORK",
           "arrowhead", "ball", "boiling", "bubble", "curve", "dot", "draw", "flame", "fluid", "gap", "graph", "grey", "ice_vapour", "melting", "melting_dense", "mu", "note", "page",
           "panel", "physics", "pot", "rect", "spring", "syringe", "thermo", "tint", "top", "under", "vapour", "water", "words"]
