"""Shared by the figures of P4, Chapter 5: the constants of 1921 and of 1889, the fitted line with its band, small signs.

Warm is red and cold is blue on every page of the chapter, and a word stands beside the colour. The line of Arrhenius is green, and
what is "ready" is purple. The numbers of the text are checked here with an `assert`.
"""

import math
import os

import numpy as np
from _p4 import BACK, FORMED, FORWARD, GREY, HIDDEN, USED, page, tint
from _p4_01 import CM, WATER, card, dots, frame, lines, rings

from chb.figlib import FILL, FULL, WIDE
from chb.figlib import BACK as UNDER
from chb.figlib import physics as pl

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
WARM, COLD, LINE, READY, INK = BACK, USED, FORWARD, HIDDEN, "#334155"
R, ZERO = 8.314462618, 273.15
GLOW, NIGHT = "#84CC16", "#334155"


def factor(e, t1, t2):
    """How many times larger the constant is at t2 than at t1 (°C), for e in kJ/mol."""
    return math.exp(e * 1e3 / R * (1 / (t1 + ZERO) - 1 / (t2 + ZERO)))


class Line:
    """The least squares line of ln k against 1/T with equal weights, for t in °C."""

    def __init__(self, t, k):
        self.t, self.k = np.array(t, float), np.array(k, float)
        self.x, self.y = 1 / (self.t + ZERO), np.log(self.k)
        self.fit = pl.linear_fit(self.x, self.y)
        self.n, self.xm, self.ym = len(self.x), self.x.mean(), self.y.mean()
        self.sxx = ((self.x - self.xm) ** 2).sum()
        self.s = math.sqrt(self.fit.chi2 / self.fit.dof)
        self.e, self.ue = -self.fit.slope * R / 1e3, self.fit.slope_err * R / 1e3
        self.tm = 1 / self.xm

    def ln(self, x):
        return self.fit(x)

    def u(self, x):
        """The standard uncertainty of ln k of the line at x = 1/T."""
        return self.s * np.sqrt(1 / self.n + (np.asarray(x, float) - self.xm) ** 2 / self.sxx)


# --------------------------------------------------------------------- N2O5 in the gas, 1921, and the solid at 0 °C
_t = pl.read_table(os.path.join(ROOT, "data", "P2", "daniels-johnston-1921", "extract", "rate-constants.csv"))
_g = _t["solid"] == 0
N2O5 = Line(_t["T_C"][_g][::-1], _t["k_per_s"][_g][::-1])
SOLID = float(_t["k_per_s"][~_g][0])
assert (round(N2O5.e, 1), round(N2O5.ue, 1), round(N2O5.fit.intercept, 2), round(N2O5.fit.intercept_err, 2)) == (103.6, 1.0, 31.51, 0.39)
assert (round(N2O5.tm, 1), round(N2O5.ym, 3), round(N2O5.s, 3)) == (317.5, -7.728, 0.039)

# --------------------------------------------------------------------- the eight sets that Arrhenius printed in 1889, pages 227 to 230
SETS = (  # name, temperatures in °C, constants in the unit of each table
    ("iron and chlorate", (10, 12, 14, 16, 18, 20, 22, 24, 28, 30, 32), (1.00, 1.21, 1.46, 1.73, 2.11, 2.51, 2.96, 3.59, 5.08, 6.04, 7.15)),
    ("ester and lye", (3.6, 5.5, 7.2, 11.0, 12.7, 19.3, 20.9, 23.6, 27.0, 28.4, 30.4, 32.9, 34.0, 35.0, 37.7),
     (1.42, 1.68, 1.92, 2.56, 2.87, 4.57, 4.99, 6.01, 7.24, 8.03, 8.88, 9.87, 10.92, 11.69, 13.41)),
    # the paper prints 0.434 at 1 °C, but its own computed value there is 0.0491: a zero got lost in print
    ("sugar, Urech", (1, 10, 20, 30, 40), (0.0434, 0.217, 1.00, 4.3, 14.6)),
    ("sugar, Spohr", (25, 40, 45, 50, 55), (9.67, 73.4, 139, 268, 491)),
    ("methyl iodide", (0, 6, 12, 18, 24, 30), (168, 354, 735, 1463, 3010, 6250)),
    ("chloroacetic acid", (80, 90, 100, 110, 120, 130), (2.22, 6.03, 17.3, 43.6, 105, 237)),
    ("chloroacetate", (70, 80, 90, 100, 110, 120, 130), (8.22, 19.8, 49.9, 128, 305, 857, 2170)),
    # the page prints the first temperature as "15.?"
    ("dibromosuccinic acid", (15, 40, 50, 60, 70, 80, 89.4, 101), (4.2, 37.5, 108, 284, 734, 2000, 4540, 13800)),
)
SLOPES = [round(Line(t, k).e) for _, t, k in SETS]
assert SLOPES == [64, 47, 107, 106, 83, 111, 107, 85]
SUGAR = Line(*SETS[3][1:])


# --------------------------------------------------------------------- signs
def text(c, x, y, words, color="ink", pos="center", **kw):
    """Words at a point; "$...$" inside them is math."""
    c.text((x, y), words, pos=pos, color=color, **kw)


def tag(c, x, y, words, color="ink", size="", wide=None):
    """Words on a small white card with a coloured edge."""
    if wide:
        card(c, x - wide / 2, y - 0.3, x + wide / 2, y + 0.3, color=color, fill=tint(color, 0.9))
    c.text((x, y), words, pos="center", color=color, size=size)


def area(c, f, pts, color, k=0.85):
    """A filled piece of a graph, without an edge."""
    c.path([f(*p) for p in pts], closed=True, color=None, fill=tint(color, k), layer=FILL)


def stick(c, x, y, light, length=2.3, w=0.34, turn=0.0):
    """A bent glow stick with its middle at (x, y), for a dark ground. light goes from 0 (dark) to 1 (bright), turn is in degrees."""
    a, n, rad, q = math.radians(28), 24, length / math.radians(56), math.radians(turn)
    mid = []
    for i in range(n + 1):
        u, v = rad * math.sin(-a + 2 * a * i / n), 0.12 - rad * (1 - math.cos(-a + 2 * a * i / n))
        mid.append((x + u * math.cos(q) - v * math.sin(q), y + u * math.sin(q) + v * math.cos(q)))
    if light > 0:
        for k, g in ((2.6, 0.62), (1.7, 0.35)):
            c.path(_tube(mid, w * (1 + (k - 1) * light)), closed=True, color=None, fill=mix(NIGHT, GLOW, (1 - g) * light), layer=FILL)
    c.path(_tube(mid, w), closed=True, width=0.7, color="white", fill=mix("#5E8C1A", "#E3FBB0", light) if light > 0 else NIGHT)


def mix(a, b, k):
    """The colour between a (k = 0) and b (k = 1), as "#RRGGBB"."""
    p, q = ([int(h[i:i + 2], 16) for i in (1, 3, 5)] for h in (a, b))
    return "#" + "".join(f"{round(u + k * (v - u)):02X}" for u, v in zip(p, q, strict=True))


def _tube(mid, w):
    p = np.array(mid)
    d = np.gradient(p, axis=0)
    d /= np.hypot(d[:, 0], d[:, 1])[:, None]
    m = np.stack([-d[:, 1], d[:, 0]], axis=1) * w / 2
    up, down = p + m, p - m
    ang = np.linspace(math.pi / 2, -math.pi / 2, 9)[1:-1]
    def cap(q, t):
        n = np.array([-t[1], t[0]])
        return [q + w / 2 * (math.cos(a) * t + math.sin(a) * n) for a in ang]
    return [tuple(v) for v in [*up, *cap(p[-1], d[-1]), *down[::-1], *cap(p[0], -d[0])]]


def cup(c, x, y, w=1.1, h=1.15, level=0.72, color=WATER, edge="ink", k=0.8):
    """A glass with water. (x, y) is the middle of its foot. Gives back the height of the water."""
    top = y + level * h
    c.path([(x - w / 2, top), (x - w / 2, y), (x + w / 2, y), (x + w / 2, top)], closed=True, color=None, fill=tint(color, k) if edge == "ink" else mix(NIGHT, WATER, 0.55), layer=FILL)
    c.segment((x - w / 2, top), (x + w / 2, top), color=color, width=0.6)
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], width=1.0, color=edge)
    return top


def bar(c, x, y0, w, h, color, k=0.5):
    c.polygon([(x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y0 + h), (x - w / 2, y0 + h)], color=color, width=0.8, fill=tint(color, k))


def kelvin_top(c, f, temps, color="muted"):
    """A second scale above a frame whose x is 1000 K/T: ticks at the temperatures (°C)."""
    y = f.yr[1]
    c.segment(f(f.xr[0], y), f(f.xr[1], y), color=color, width=0.5)
    for t in temps:
        p = f(1000 / (t + ZERO), y)
        c.tick(p, (0, 1), color=color)
        c.text(p, f"{t}\\,°C", pos="above", gap=3, size="footnotesize", color=color)


__all__ = ["CM", "COLD", "FILL", "FORMED", "FULL", "GLOW", "GREY", "INK", "LINE", "N2O5", "NIGHT", "R", "READY", "SETS", "SLOPES", "SOLID", "SUGAR",
           "UNDER", "WARM", "WATER", "WIDE", "ZERO", "Line", "area", "bar", "card", "cup", "dots", "factor", "frame", "kelvin_top", "lines",
           "math", "mix", "np", "page", "pl", "rings", "stick", "tag", "text", "tint"]
