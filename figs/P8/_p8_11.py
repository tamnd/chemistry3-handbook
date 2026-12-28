"""The numbers, the graph paper and the grains of P8, Chapter 11. Every number of the chapter that can be computed is computed here.

    debye(0.1)                 the Debye length in nm for this ionic strength in mol/L
    total(1.0, 0.1)            the energy in kT of two model grains with this gap in nm in this salt
    grains(c, spots, 0.1)      grey balls at the places (x, y)
    p = Paper(c, (1.6, 12.6), (1.2, 6.4), (0, 100), (1, 1000), ylog=True)
"""

import csv
import math
import os

from chb.figlib import BACK, FILL, LABEL, MAIN, MARK, tint

WATER, OIL, GRAIN, GOLD = "#1F6FB8", "#B7791F", "#6B7280", "#9A6B00"
BLUE, RED, ORANGE, VIOLET, TEAL = "#1D4ED8", "#B91C1C", "#C2410C", "#6D28D9", "#0F6868"
MUD = "#8A6A3B"
STRUT = r"\strut "                                                     # keeps the words of a row on one line
FIRST = ("measured", "computed", "invented", "counted", "simulated", "claimed", "modelled", "our")
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# ------------------------------------------------------------------------------------------------ the model grain in water at 25 °C
KB, E, NA, T = 1.380649e-23, 1.602176634e-19, 6.02214076e23, 298.15
KT = KB * T
EPS, ETA = 78.4 * 8.8541878128e-12, 8.90e-4                            # F/m, and Pa s (iapws2011)
R, A, PHI = 100e-9, 1.0e-20, 0.030                                     # m, J and V: the model grain


def debye(i):
    """The Debye length in nm for the ionic strength i in mol/L."""
    return 1e9 * math.sqrt(EPS * KT / (2000 * NA * E * E * i))


def seen(phi, z=1):
    """The potential in V that a strongly charged wall seems to have from outside."""
    u = 4 * KT / (z * E)
    return u * math.tanh(phi / u)


def push(h, i, r=R, phi=PHI):
    """The energy of the clouds in kT for the gap h in nm."""
    return 2 * math.pi * EPS * r * seen(phi) ** 2 * math.exp(-h / debye(i)) / KT


def pull(h, r=R, a=A):
    """The energy of the attraction in kT for the gap h in nm. It is negative."""
    return -a * r / (12 * h * 1e-9) / KT


def total(h, i, r=R, phi=PHI, a=A):
    return push(h, i, r, phi) + pull(h, r, a)


def hill(i, **kw):
    """The height of the hill in kT and its gap in nm."""
    return max((total(k / 100, i, **kw), k / 100) for k in range(20, 600))


def hole(i, **kw):
    """The depth of the second hole in kT and its gap in nm."""
    return min((total(k / 20, i, **kw), k / 20) for k in range(20, 1200))


assert [round(debye(i), 2) for i in (0.001, 0.01, 0.1, 0.7)] == [9.61, 3.04, 0.96, 0.36]
assert [round(hill(i)[0], 1) for i in (0.001, 0.01, 0.05, 0.1, 0.2)] == [63.7, 44.7, 25.0, 14.7, 3.6]
assert hill(0.3, )[0] < 0 and round(hole(0.1)[0], 1) == -3.7
CORNER = math.e * A / (24 * math.pi * EPS * seen(PHI) ** 2) * 1e9      # the Debye length of the corner in nm
assert (round(CORNER, 2), round((debye(1) / CORNER) ** 2, 2)) == (0.61, 0.25)

FAST = 8 * KT / (3 * ETA)                                              # m³/s, how often equal balls meet
assert round(FAST * 1e17, 2) == 1.23 and round(2 / (FAST * 1e16), 1) == 16.2


def ratio(i, r=R):
    """The stability ratio, by the sum of exp(V/kT)/(h + 2r)² over the gap, against the pull by itself."""
    up = down = 0.0
    n, a, b = 6000, math.log(0.01), math.log(1e5)
    for k in range(n):
        h = math.exp(a + (b - a) * (k + 0.5) / n)
        w = h / (h + 2e9 * r) ** 2
        up += w * math.exp(min(total(h, i, r), 500))
        down += w * math.exp(max(pull(h, r), -500))
    return up / down


assert [float(f"{ratio(i):.2g}") for i in (0.05, 0.1, 0.12, 0.15, 0.2)] == [1.3e8, 4100, 230, 7.5, 1.1]


# ------------------------------------------------------------------------------------------------ data
def rows(path):
    """The rows of a table under data/."""
    with open(os.path.join(ROOT, "data", path), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# ------------------------------------------------------------------------------------------------ the page and its words
def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def words(c, x, y, lines, pos="center", colour="ink", line=0.4, **kw):
    """One line or a list of lines, with the middle of the block at (x, y). A line that starts with $ is math."""
    lines = [lines] if isinstance(lines, str) else list(lines)
    for k, t in enumerate(lines):
        c.text((x, y + line * ((len(lines) - 1) / 2 - k)), t if t.startswith("$") else STRUT + t, pos=pos, color=colour, **{"gap": 0, **kw})


def says(c, x, y, what, pos="left"):
    """Where the numbers of a figure come from, with the right end of the words at (x, y)."""
    if what.split()[0] not in FIRST:
        raise ValueError(f"{what}: the first word is one of {', '.join(FIRST)}")
    c.text((x, y), STRUT + what, pos=pos, color="mutedtext", gap=0, size="small")


def cross(c, x, y, r=0.16, colour="#BE123C", width=1.6):
    """The mark of a wrong thing."""
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width)


def hook(c, x, y, r=0.2, colour=TEAL, width=1.8):
    """The mark of a right thing."""
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=colour, width=width)


def arrow(c, p, q, colour="ink", width=1.4, **kw):
    c.path([p, q], color=colour, width=width, arrow="->", **kw)


# ------------------------------------------------------------------------------------------------ things
def grain(c, x, y, r, colour=GRAIN, light=0.45, width=0.7, **kw):
    """One grain: a ball with a rim."""
    c.circle((x, y), r, fill=tint(colour, light), color=colour, width=width, **kw)


def grains(c, spots, r, colour=GRAIN, light=0.45, width=0.6):
    for x, y in spots:
        grain(c, x, y, r, colour, light, width)


def vessel(c, x, y, w, h, level, colour=WATER, light=0.86, rim="ink"):
    """An open glass with its floor from x to x + w at the height y. The liquid stands up to `level` over the floor."""
    c.polygon([(x, y), (x + w, y), (x + w, y + level), (x, y + level)], fill=tint(colour, light), color=None, width=0, layer=BACK)
    c.segment((x, y + level), (x + w, y + level), color=colour, width=1.0)
    c.path([(x, y + h), (x, y), (x + w, y), (x + w, y + h)], color=rim, width=1.5)


# ------------------------------------------------------------------------------------------------ charges and clouds
def sign(c, x, y, s, r=0.11, colour=None, width=1.1):
    """A plus or a minus, drawn with strokes."""
    k = colour or (RED if s > 0 else BLUE)
    c.segment((x - 0.6 * r, y), (x + 0.6 * r, y), color=k, width=width)
    if s > 0:
        c.segment((x, y - 0.6 * r), (x, y + 0.6 * r), color=k, width=width)


def ion(c, x, y, s, r=0.12, **kw):
    """A small ion: a ring with its sign."""
    c.circle((x, y), r, fill=tint(RED if s > 0 else BLUE, 0.85), color=RED if s > 0 else BLUE, width=0.7, **kw)
    sign(c, x, y, s, r)


def clouded(c, x, y, r, reach, s=-1, n=8, colour=GRAIN, cloud=None):
    """A grain with n charges on its skin and its cloud, which goes out by `reach`."""
    k = cloud or (RED if s < 0 else BLUE)
    for q, t in ((1.0, 0.92), (0.62, 0.84), (0.3, 0.74)):
        c.circle((x, y), r + q * reach, fill=tint(k, t), color=None, width=0, layer=BACK)
    c.circle((x, y), r, fill=tint(colour, 0.6), color=colour, width=0.8)
    for j in range(n):
        a = 2 * math.pi * (j + 0.5) / n
        sign(c, x + (r - 0.15) * math.cos(a), y + (r - 0.15) * math.sin(a), s, 0.12)


class Paper:
    """The frame of a graph: x and y in centimetres of the page, the ranges, and log scales on wish."""

    def __init__(self, c, x, y, xr, yr, xlog=False, ylog=False):
        self.c, self.x, self.y, self.xr, self.yr, self.xlog, self.ylog = c, x, y, xr, yr, xlog, ylog

    @staticmethod
    def _part(v, r, log):
        return (math.log10(v) - math.log10(r[0])) / (math.log10(r[1]) - math.log10(r[0])) if log else (v - r[0]) / (r[1] - r[0])

    def at(self, u, v):
        return (self.x[0] + self._part(u, self.xr, self.xlog) * (self.x[1] - self.x[0]), self.y[0] + self._part(v, self.yr, self.ylog) * (self.y[1] - self.y[0]))

    def bottom(self, ticks, says="", names=None, grid=False):
        c = self.c
        c.segment((self.x[0], self.y[0]), (self.x[1], self.y[0]), width=0.8)
        for i, t in enumerate(ticks):
            p = self.at(t, self.yr[0])
            c.segment(p, (p[0], p[1] - 0.1), width=0.8)
            if grid:
                c.segment(p, (p[0], self.y[1]), color="light", width=0.5)
            c.text((p[0], p[1] - 0.12), STRUT + (names[i] if names else f"{t:g}".replace("-", "−")), pos="below", size="small", gap=0)
        if says:
            c.text(((self.x[0] + self.x[1]) / 2, self.y[0] - 0.55), STRUT + says, pos="below", size="small", gap=0)

    def left(self, ticks, says="", names=None, grid=False):
        c = self.c
        c.segment((self.x[0], self.y[0]), (self.x[0], self.y[1]), width=0.8)
        for i, t in enumerate(ticks):
            p = self.at(self.xr[0], t)
            c.segment(p, (p[0] - 0.1, p[1]), width=0.8)
            if grid:
                c.segment(p, (self.x[1], p[1]), color="light", width=0.5)
            c.text((p[0] - 0.14, p[1]), STRUT + (names[i] if names else f"{t:g}".replace("-", "−")), pos="left", size="small", gap=0)
        if says:
            c.text((self.x[0] - 0.1, self.y[1] + 0.3), STRUT + says, pos="right", size="small", gap=0)

    def curve(self, f, u0, u1, n=80, **kw):
        """The line of f from u0 to u1, cut where it leaves the frame at the top or at the bottom."""
        run = []
        for i in range(n + 1):
            s = i / n
            u = u0 * (u1 / u0) ** s if self.xlog else u0 + (u1 - u0) * s
            v = f(u)
            if self.yr[0] <= v <= self.yr[1]:
                run.append(self.at(u, v))
        self.c.path(run, **kw)


def dot(c, p, mark="dot", colour="ink", r=0.09):
    """A mark on a map that reads without colour."""
    if mark == "square":
        c.polygon([(p[0] - r, p[1] - r), (p[0] + r, p[1] - r), (p[0] + r, p[1] + r), (p[0] - r, p[1] + r)], fill=colour, color=colour, width=0.6)
    elif mark == "ring":
        c.circle(p, r, fill="white", color=colour, width=1.2)
    else:
        c.circle(p, r, fill=colour, color=colour, width=0.6)


__all__ = ["A", "BACK", "BLUE", "CORNER", "E", "EPS", "ETA", "FAST", "FILL", "GOLD", "GRAIN", "KT", "LABEL", "MAIN", "MARK", "MUD", "NA", "OIL", "ORANGE", "PHI", "Paper", "R", "RED", "STRUT", "T", "TEAL", "VIOLET", "WATER",
           "arrow", "clouded", "cross", "debye", "dot", "grain", "grains", "hill", "hole", "hook", "ion", "page", "pull", "push", "ratio", "rows", "says", "seen", "sign", "tint", "total", "vessel", "words"]
