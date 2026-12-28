"""The numbers, the graph paper and the grains of P8, Chapter 10. Every number of the chapter that can be computed is computed here.

    fall(1e-6)                 the speed of a grain of quartz with this diameter in water, in m/s
    grains(c, spots, 0.1)      grey balls at the places (x, y)
    p = Paper(c, (1.6, 12.6), (1.2, 6.4), (0, 100), (1, 1000), ylog=True)
"""

import csv
import math
import os

from chb.figlib import BACK, FILL, LABEL, MAIN, MARK, tint

WATER, OIL, GRAIN, GOLD = "#1F6FB8", "#B7791F", "#6B7280", "#9A6B00"
BLUE, RED, ORANGE, VIOLET, TEAL = "#1D4ED8", "#B91C1C", "#C2410C", "#6D28D9", "#0F6868"
MILK = "#F3F0E6"
STRUT = r"\strut "                                                     # keeps the words of a row on one line
FIRST = ("measured", "computed", "invented", "counted", "simulated", "claimed", "modelled", "our")
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# ------------------------------------------------------------------------------------------------ the model grain in water at 25 °C
KB, G, T = 1.380649e-23, 9.80665, 298.15
KT = KB * T
ETA, RHO_W, QUARTZ = 8.90e-4, 997.05, 2650.0                           # Pa s and kg/m³ (iapws2011), and quartz
DAY, YEAR = 86400.0, 365.25 * 86400


def fall(d, gap=QUARTZ - RHO_W, eta=ETA):
    """The settling velocity in m/s of a ball with the diameter d in m. gap is the difference of the densities."""
    return gap * G * d * d / (18 * eta)


def spread(d, eta=ETA, t=T):
    """The diffusion coefficient in m²/s."""
    return KB * t / (3 * math.pi * eta * d)


def length(d, gap=QUARTZ - RHO_W, t=T):
    """The gravitational length in m."""
    return KB * t / (gap * G * math.pi * d ** 3 / 6)


def way(d, t, eta=ETA):
    """The root of the mean square of the way to one side in the time t, in m."""
    return math.sqrt(2 * spread(d, eta) * t)


SIZES = (10e-6, 1e-6, 100e-9, 10e-9)
_t = [0.1 / fall(d) for d in SIZES]
assert (round(_t[0] / 60, 1), round(_t[1] / 3600, 1), round(_t[2] / DAY), round(_t[3] / YEAR, 1)) == (16.5, 27.5, 114, 31.3)
assert [round(way(d, 1) * 1e6, 2) for d in SIZES] == [0.31, 0.99, 3.13, 9.91]
assert [float(f"{length(d):.3g}") for d in SIZES] == [4.85e-10, 4.85e-7, 4.85e-4, 0.485]


def equal(t, gap=QUARTZ - RHO_W, eta=ETA):
    """The diameter at which fall and dance bring a grain equally far in the time t."""
    a, b = 1e-10, 1e-3
    for _ in range(100):
        m = math.sqrt(a * b)
        a, b = (a, m) if fall(m, gap, eta) * t > way(m, t, eta) else (m, b)
    return a


assert [round(equal(t) * 1e6, 2) for t in (1, 3600, DAY)] == [0.99, 0.19, 0.10]
OWN = (6 * KT / (math.pi * (QUARTZ - RHO_W) * G)) ** 0.25                # the diameter that is as large as its own gravitational length
assert round(OWN * 1e6, 2) == 0.83

# ------------------------------------------------------------------------------------------------ light
INDEX, LASER = 1.332, 633e-9                                           # water, and the red of a helium-neon laser


def turn(theta):
    """The number q in 1/m for the angle theta in degrees."""
    return 4 * math.pi * INDEX / LASER * math.sin(math.radians(theta / 2))


def flicker(d, theta=90.0):
    """The time 1/(D q²) in s."""
    return 1 / (spread(d) * turn(theta) ** 2)


assert [round(flicker(d) * 1e3, 3) for d in (10e-9, 100e-9, 1e-6)] == [0.058, 0.583, 5.828]
assert round(1e9 / turn(90), 1) == 53.5
assert (round((650 / 450) ** 4, 2), round((700 / 400) ** 4, 1)) == (4.35, 9.4)


def means(mixture):
    """The three means of a mixture, a list of (number, size): by number, by mass and by the light of the flicker."""
    s = [sum(n * d ** k for n, d in mixture) for k in range(7)]
    return s[1] / s[0], s[4] / s[3], s[6] / s[5]


MIX = [(1000, 20.0), (1, 200.0)]
assert [round(v) for v in means(MIX)] == [20, 110, 198]

# ------------------------------------------------------------------------------------------------ air of 23 °C
AIR, FREE = 1.83e-5, 67.3e-9                                           # Pa s, and the mean free path in m (kim2005slip)


def slip(d):
    """How much faster a small grain falls because air is made of molecules (kim2005slip)."""
    k = 2 * FREE / d
    return 1 + k * (1.165 + 0.483 * math.exp(-0.997 / k))


def fall_in_air(d, rho=1000.0):
    return rho * G * d * d / (18 * AIR) * slip(d)


assert [round(2 / fall_in_air(d) / s, 1) for d, s in ((10e-6, 60), (2.5e-6, 3600), (1e-6, 3600), (0.1e-6, DAY))] == [11.0, 2.8, 16.1, 27.0]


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


def crowd(rng, n, x0, x1, y0, y1, scale=None, apart=0.0, tries=4000):
    """n places in a box. With `scale` the crowd thins out upward by the height law, with this length. No two are nearer than `apart`."""
    out = []
    for _ in range(tries):
        if len(out) == n:
            return out
        u = rng.random()
        y = y0 + (y1 - y0) * u if scale is None else y0 - scale * math.log(1 - u * (1 - math.exp(-(y1 - y0) / scale)))
        p = (x0 + (x1 - x0) * rng.random(), y)
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) >= apart for q in out):
            out.append(p)
    raise ValueError(f"only {len(out)} of {n} places found")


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
            c.text((p[0], p[1] - 0.12), STRUT + (names[i] if names else f"{t:g}"), pos="below", size="small", gap=0)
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
            c.text((p[0] - 0.14, p[1]), STRUT + (names[i] if names else f"{t:g}"), pos="left", size="small", gap=0)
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


__all__ = ["AIR", "BACK", "BLUE", "DAY", "ETA", "FILL", "FREE", "G", "GOLD", "GRAIN", "INDEX", "KB", "KT", "LABEL", "LASER", "MAIN", "MARK", "MILK", "MIX", "OIL", "ORANGE", "OWN", "QUARTZ", "Paper", "RED",
           "RHO_W", "SIZES", "STRUT", "T", "TEAL", "VIOLET", "WATER", "YEAR", "arrow", "cross", "crowd", "dot", "equal", "fall", "fall_in_air", "flicker", "grain", "grains", "hook", "length", "means", "page",
           "rows", "says", "slip", "spread", "tint", "turn", "vessel", "way", "words"]
