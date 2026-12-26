"""Shared by the figures of P6, Chapter 6: the sums over the even and the odd levels of hydrogen, the heats of its four gases, the
measured points of 1948, and the things that come back on the pages: a molecule with the spins of its two nuclei, the two ladders.

All numbers are computed here from the temperatures of `_p6_numbers.py`, for a molecule that does not stretch, and an `assert`
compares them with the text. Para and even J are blue, open and solid; ortho and odd J are red, filled and dashed.
"""

import csv
from pathlib import Path

from _p6 import EVEN, ODD
from _p6_05 import (BACK, ENERGY, FACTOR, FILL, FULL, GREY, MANY, MARK, MEASURED, R, SMALL, STORE, THETA_R, WAY, arrow, card, cos, exp,
                    graph, hatch, measured, page, pi, places, radians, random, rect, sin, spin_arrow, sqrt, tint, words)

TH = THETA_R["H2"]
STEP = 2 * R * TH                 # J/mol, from J = 1 to J = 0
BOIL = 903                        # J/mol, woolley1948
SPEED = 0.0114                    # 1/h, the change in the liquid, woolley1948


# ---------------------------------------------------------------------------------------------- sums and heats
def level(j, t, theta=TH):
    """The term of a level, without the spins."""
    return (2 * j + 1) * exp(-j * (j + 1) * theta / t)


def heat(weights, t, theta=TH):
    """The sum, the mean energy in kelvin and the heat in R of the levels J with weights(J) for the spins, in one sum."""
    top = int(6 * sqrt(t / theta)) + 12
    w = [weights(j) * level(j, t, theta) for j in range(top)]
    e = [j * (j + 1) * theta for j in range(top)]
    q = sum(w)
    m = sum(a * b for a, b in zip(w, e)) / q
    return q, m, (sum(a * b * b for a, b in zip(w, e)) / q - m * m) / t**2


def even(t):
    return heat(lambda j: 1 - j % 2, t)


def odd(t):
    return heat(lambda j: j % 2, t)


def one_kind(t, theta=TH):
    return heat(lambda j: 1, t, theta)[2]


def follows(t):
    return heat(lambda j: 1 + 2 * (j % 2), t)[2]


def mixed(t, p=0.25, theta=TH):
    """The heat in R of a mixture with the share p of para that does not change."""
    return p * heat(lambda j: 1 - j % 2, t, theta)[2] + (1 - p) * heat(lambda j: j % 2, t, theta)[2]


def share(t):
    """The share of para after a long rest."""
    a, b = even(t)[0], 3 * odd(t)[0]
    return a / (a + b)


def set_free(t):
    """The heat in J/mol that normal hydrogen sets free when it rests at t."""
    return R * (share(t) - 0.25) * (odd(t)[1] - even(t)[1])


def ortho_left(hours):
    """The share of ortho in the liquid after some hours."""
    return 1 / (1 / 0.75 + SPEED * hours)


def liquid_left(x):
    """The part of the liquid that is left in a perfect bottle when the share of ortho has come down to x."""
    return exp(-STEP * (0.75 - x) / BOIL)


assert [f"{v:.3f}" for v in (even(100)[2], odd(100)[2], mixed(100), follows(100), one_kind(100))] == ["0.738", "0.033", "0.210", "0.885", "1.047"]
assert [round(100 * share(t), 2) for t in (20.39, 50, 77.36, 100, 150, 200, 298.15)] == [99.79, 77.15, 50.40, 38.67, 28.60, 25.96, 25.07]
assert round(STEP) == 1419 and [round(set_free(t)) for t in (100, 200, 298)] == [178, 4, 0]
assert [round(100 * liquid_left(ortho_left(24 * d)), 1) for d in (1, 3, 10, 30)] == [81.8, 63.8, 45.3, 36.3]

CAL = 1.98714                     # cal/(mol K), the gas constant of the authors
POINTS = [(float(r["T_K"]), float(r["cp"]) / CAL - 2.5) for r in csv.DictReader(
    l for l in (Path(__file__).parents[2] / "data/P6/hydrogen-1948/extract/figure-3-cold-points.csv").open() if not l.startswith("#"))]
assert len(POINTS) == 27


# ---------------------------------------------------------------------------------------------- drawing
def spin(c, x, y, up, h=0.3, color="ink", width=1.2):
    """The spin of a nucleus as an arrow with its middle at (x, y)."""
    k = 1 if up else -1
    c.segment((x, y - k * h / 2), (x, y + k * h / 2), color=color, width=width, arrow="->")


def h2(c, x, y, ortho, turn=0.0, r=0.3, up=(True, None), names=None, arrows=True):
    """A molecule of hydrogen with its middle at (x, y). Ortho is filled red with both spins up, para is open blue with opposed
    spins. `up` gives other spins, and names writes a letter under each nucleus."""
    color = ODD if ortho else EVEN
    a = up[0]
    b = up[1] if up[1] is not None else (a if ortho else not a)
    dx, dy = 0.85 * r * cos(radians(turn)), 0.85 * r * sin(radians(turn))
    for i, (k, u) in enumerate(((-1, a), (1, b))):
        p = (x + k * dx, y + k * dy)
        c.circle(p, r, color=color, width=1.0, fill=tint(color, 0.62) if ortho else "white", layer=MARK)
        if arrows:
            c.segment((p[0], p[1] - (0.62 * r if u else -0.62 * r)), (p[0], p[1] + (0.62 * r if u else -0.62 * r)), width=1.2, arrow="->",
                      layer=MARK)
        if names:
            words(c, p[0], p[1] - r - 0.24, names[i], size=SMALL)


def rung(c, x, y, n, color, gap=0.2, wide=0.14, width=1.6, dash=None):
    """A level as n short lines side by side, with the middle at x."""
    for i in range(n):
        m = x + gap * (i - (n - 1) / 2)
        c.segment((m - wide / 2, y), (m + wide / 2, y), color=color, width=width)


def ladder(c, x, y0, k, js, weight, color, gap=0.2, wide=0.14, width=1.6):
    """The levels js of a ladder, each with (2J + 1) times weight(J) short lines. k is the height of one theta."""
    for j in js:
        rung(c, x, y0 + k * j * (j + 1), (2 * j + 1) * weight, color, gap, wide, width)


def electron(c, x, y, h=0.5):
    """An unpaired electron at a surface: a small dark disc with a long arrow."""
    c.circle((x, y), 0.1, color=FACTOR, fill=FACTOR, width=0.8, layer=MARK)
    c.segment((x, y - h / 2), (x, y + h / 2 + 0.05), color=FACTOR, width=2.0, arrow="->", layer=MARK)


def lobes(c, x, y, j, r, turn=0.0, steps=72, width=1.4):
    """The function of J = 0, 1 or 2 as a line around the middle: the distance is its size in that direction. Plus is blue and
    solid, minus is red and dashed. turn is in degrees."""
    def f(a):
        s = cos(a)
        return (0.62, s, (3 * s * s - 1) / 2)[j]
    runs, run, sign = [], [], None
    for i in range(4 * steps + 1):
        a = 2 * pi * i / (4 * steps) + 1e-9
        v = f(a)
        if sign is not None and (v > 0) != sign:
            runs.append((sign, [*run, (x, y)]))
            run = [(x, y)]
        sign = v > 0
        d = a + radians(90 + turn)
        run.append((x + r * abs(v) * cos(d), y + r * abs(v) * sin(d)))
    runs.append((sign, run))
    if len(runs) > 1 and runs[0][0] == runs[-1][0]:                      # join the piece over the start
        last = runs.pop()
        runs[0] = (runs[0][0], last[1][:-1] + runs[0][1])
    for s, pts in runs:
        color = EVEN if s else ODD
        c.path(pts, closed=True, color=color, width=width, dash="solid" if s else "dashed", fill=tint(color, 0.85))


def points(c, g, r=0.06, low=0, high=400):
    """The measured points of 1948 between two temperatures."""
    measured(c, [g(*p) for p in POINTS if low <= p[0] <= high], r=r)


def curve(c, g, f, a, b, color, name=None, at=None, dash=None, width=1.6, pos="right", size=None):
    """A computed line with its name at (T, heat)."""
    g.curve(f, a, b, color=color, width=width, **({"dash": dash} if dash else {}))
    if name:
        words(c, *g(*at), name, pos=pos, color=color, **({"size": size} if size else {}))


__all__ = ["BACK", "BOIL", "ENERGY", "EVEN", "FACTOR", "FILL", "FULL", "GREY", "MANY", "MARK", "MEASURED", "ODD", "POINTS", "R", "SMALL",
           "SPEED", "STEP", "STORE", "TH", "THETA_R", "WAY", "arrow", "card", "cos", "curve", "electron", "even", "exp", "follows", "graph",
           "h2", "hatch", "heat", "ladder", "level", "liquid_left", "lobes", "measured", "mixed", "odd", "one_kind", "ortho_left", "page",
           "pi", "places", "points", "radians", "random", "rect", "rung", "set_free", "share", "sin", "spin", "spin_arrow", "sqrt", "tint",
           "words"]
