"""Shared by the figures of T2, Chapter 9: the steps of a whole column with a feed, the frame of its two lines, and a tower cut open
with its trays, its condenser and its boiler. Vapour is blue and liquid is ochre, as in Chapter 8.

Each number is computed here from the constants of _t2_numbers.py, and an `assert` compares it with the text.
"""

import csv
import math

from _t2 import GREY, HEAT, MOLECULES, STILL, WATER, WRONG, cross, flux, hook, page, words
from _t2_01 import graph, person, rect
from _t2_08 import ROOT, TICKS, boils, curve, dot, shade, square, table
from _t2_numbers import ALPHA, X_B, X_D, X_F, boiling_pressure, liquid, minimum_reflux, minimum_stages, steps, vapour

from chb.figlib import BACK, FILL, FULL, MAIN, MARK, tint

VAPOUR, LIQUID = WATER, STILL
R0 = 1.65                                                           # the reflux ratio of our column
UPPER, LOWER = "#465B73", "#9D174D"                                 # the two operating lines
FEED = MOLECULES
TENTHS = [i / 10 for i in range(11)]


# ---------------------------------------------------------------------------------------------- the steps
class Column:
    """The steps from the top: n (with a decimal part, None when they never end), floors as pairs (x, y), feed, meet, slope."""

    def __init__(self, reflux=R0, xd=X_D, xb=X_B, xf=X_F, alpha=ALPHA, q=1.0, feed=None, most=400, balance=None):
        self.r, self.xd, self.xb, self.xf, self.alpha = reflux, xd, xb, xf, alpha
        f = balance or (lambda x: vapour(x, alpha))
        k = reflux / (reflux + 1)
        if abs(q - 1) < 1e-12:
            xm = xf
        else:
            xm = (xf / (q - 1) + xd / (reflux + 1)) / (q / (q - 1) - k)
        self.meet = (xm, k * xm + xd / (reflux + 1))
        self.slope = (self.meet[1] - xb) / (xm - xb)
        self.n, self.floors, self.feed = None, [], None
        y, before = xd, xd
        while len(self.floors) < most:
            a, b = 0.0, 1.0
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if f(m) < y else (a, m)
            x = a
            self.floors.append((x, y))
            if x <= xb:
                self.n = len(self.floors) - 1 + (before - xb) / (before - x)
                return
            if self.feed is None and (len(self.floors) == feed if feed else x <= xm):
                self.feed = len(self.floors)
            y, before = (self.low(x) if self.feed else self.top(x)), x

    def top(self, x):
        return (self.r * x + self.xd) / (self.r + 1)

    def low(self, x):
        return self.xb + self.slope * (x - self.xb)

    def passes(self, i):
        """The share in the vapour that comes up to floor i from below, with i from 1."""
        x = self.floors[i - 1][0]
        return self.low(x) if self.feed and i >= self.feed else self.top(x)

    def path(self, n=None, last=True):
        """The corners of the first n steps, each across and down. The last one ends on the diagonal."""
        out = [(self.xd, self.xd)]
        n = n or len(self.floors)
        for i, (x, y) in enumerate(self.floors[:n], 1):
            out.append((x, y))
            end = i == len(self.floors)
            out.append((x, max(x, 0) if end else self.passes(i)))
        return out if last else out[:-1]


def least(q=1.0, xd=X_D, xf=X_F, alpha=ALPHA):
    """The least reflux, and the place where the feed line meets the curve."""
    if abs(q - 1) < 1e-12:
        x = xf
    else:
        g = lambda v: vapour(v, alpha) - (q * v - xf) / (q - 1)                                   # noqa: E731
        a, b = (0.0, xf) if q < 1 else (xf, 1.0)
        for _ in range(80):
            m = (a + b) / 2
            a, b = (a, m) if g(a) * g(m) <= 0 else (m, b)
        x = (a + b) / 2
    y = vapour(x, alpha)
    return (xd - y) / (y - x), x, y


OUR = Column()
assert round(OUR.n, 1) == 11.7 and OUR.feed == 6 and [round(v, 2) for v in OUR.meet] == [0.5, 0.67] and round(OUR.slope, 2) == 1.38
assert [round(x, 3) for x, _ in OUR.floors] == [0.884, 0.799, 0.704, 0.611, 0.531, 0.470, 0.403, 0.317, 0.223, 0.139, 0.077, 0.037]
assert abs(steps(R0)[0] - OUR.n) < 1e-9
TEMPERATURES = [boils(x)[0] for x, _ in OUR.floors]
assert [round(t, 1) for t in TEMPERATURES] == [82.5, 84.4, 86.7, 89.0, 91.2, 93.0, 95.0, 97.9, 101.2, 104.5, 107.1, 108.9]
assert [round(least(q)[0], 2) for q in (1.2, 1, 0.5, 0, -0.2)] == [0.99, 1.10, 1.50, 2.10, 2.39]
STATES = ((1.2, "cold liquid"), (1.0, "boiling liquid"), (0.5, "half vapour"), (0.0, "vapour"), (-0.2, "hot vapour"))


def frame(c, g, col, feed=True, marks=True, width=1.7):
    """The two operating lines, the feed line as dashes, and the three points on the diagonal."""
    c.path([g(col.xd, col.xd), g(*col.meet)], color=UPPER, width=width)
    c.path([g(col.xb, col.xb), g(*col.meet)], color=LOWER, width=width)
    if feed:
        c.path([g(col.xf, col.xf), g(*col.meet)], color=FEED, width=1.2, dash="dashed")
    if marks:
        for x in (col.xd, col.xf, col.xb):
            dot(c, g(x, x), r=0.07)


def stairs(c, g, col, n=None, last=True, width=1.2, colour="ink"):
    c.path([g(*p) for p in col.path(n, last)], color=colour, width=width)


# ---------------------------------------------------------------------------------------------- the tower, cut open
def tray(c, x0, x1, y, down, right=True, lip=0.16, chan=0.22, fill=LIQUID, k=0.55, holes=None, drop=True):
    """One tray between the walls x0 and x1 with its plate at y. The liquid runs to the right or to the left, over a small wall, and
    into a channel of the width `chan` whose wall goes down by `down`."""
    a, b = (x0, x1 - chan) if right else (x0 + chan, x1)
    n = holes or max(int((b - a) / 0.17), 4)
    d = (b - a) / n
    for i in range(n):
        c.segment((a + d * i, y), (a + d * (i + 0.62), y), color="ink", width=1.6, layer=MARK)
    c.polygon([(a, y + 0.03), (b, y + 0.03), (b, y + lip), (a, y + lip)], fill=tint(fill, k) if k else fill, color=None, width=0, layer=FILL)
    e = b if right else a
    c.segment((e, y + lip + 0.02), (e, y - down), color="ink", width=1.1, layer=MARK)
    if drop:
        m = e + (chan / 2 if right else -chan / 2)
        c.arrow((m, y + lip - 0.02), (m, y - down + 0.02), color=LIQUID, width=1.0)


def shell(c, x, y, w, h, colour="ink", fill="#FFFFFF", width=1.4, cap=0.2):
    """The outline of a tower with round ends; (x, y) is the lower left corner of the straight part."""
    e = cap * w
    up = [(x + w / 2 + w / 2 * math.cos(t), y + h + e * math.sin(t)) for t in (math.pi * i / 24 for i in range(25))]
    lo = [(x + w / 2 - w / 2 * math.cos(t), y - e * math.sin(t)) for t in (math.pi * i / 24 for i in range(25))]
    c.path([*up, *lo], closed=True, color=colour, width=width, fill=fill, layer=FILL if fill else MAIN)
    return e


def tower(c, x, y, w, h, n, colours=None, vapours=True, sump=True, drop=True, chan=None, lip=0.16, fill="#FFFFFF"):
    """A tower with n trays. Gives the height of each plate from the top."""
    e = shell(c, x, y, w, h, fill=fill)
    gap = h / (n + 1.0)
    chan = chan or max(0.16, 0.12 * w)
    out = []
    for i in range(n):
        v = y + h - gap * (i + 0.80)
        col = shade(colours[i]) if colours else LIQUID
        tray(c, x + 0.03, x + w - 0.03, v, 0.62 * gap, right=i % 2 == 1, chan=chan, fill=col, k=0 if colours else 0.55, drop=drop, lip=lip)
        out.append(v)
        if vapours:
            for s in (0.36, 0.64):
                c.arrow((x + s * w, v + lip + 0.04), (x + s * w, v + 0.80 * gap), color=VAPOUR, width=1.0)
    if sump:
        ts = [math.pi * i / 24 for i in range(25)]
        m = [(x + w / 2 - (w / 2 - 0.02) * math.cos(t), y - (e - 0.02) * math.sin(t)) for t in ts]
        top = y + 0.2 * gap
        c.path([(x + 0.02, top), *m, (x + w - 0.02, top)], closed=True, color=None, fill=shade(colours[-1]) if colours else tint(LIQUID, 0.55),
               layer=FILL)
    return out


def head(c, x, y, w, h, out=2.0, high=0.75, box=(1.5, 0.55), back=0.55, name="condenser", heat=True, cap=0.2, down=0.1):
    """The condenser over a tower from `tower`: vapour out, heat out, a part back and a part as product. Gives the places for words."""
    top = y + h + cap * w
    m = x + w + out
    v = top + high
    c.path([(x + w / 2, top), (x + w / 2, v), (m - box[0] / 2, v)], color=VAPOUR, width=1.6, arrow="->")
    rect(c, m - box[0] / 2, v - box[1] / 2, m + box[0] / 2, v + box[1] / 2, colour="ink", fill=WATER, k=0.85, width=1.2)
    if name:
        words(c, m, v, name)
    if heat:
        flux(c, (m + box[0] / 2 + 0.08, v), (m + box[0] / 2 + 1.0, v), "heat")
    s = y + h - down
    c.path([(m, v - box[1] / 2), (m, s)], color=LIQUID, width=1.8)
    c.arrow((m, s), (x + w - 0.25, s), color=LIQUID, width=1.8)
    c.arrow((m, s), (m + 1.6, s), color=LIQUID, width=1.4)
    return {"condenser": (m, v), "heat": (m + box[0] / 2 + 1.1, v), "split": (m, s), "product": (m + 1.7, s), "back": ((m + x + w) / 2, s),
            "vapour": ((x + w / 2 + m) / 2, v)}


def foot(c, x, y, w, out=2.0, box=(1.6, 0.6), name="boiler", heat=True, cap=0.2, low=0.25, up=0.4):
    """The boiler under a tower from `tower`: liquid in, vapour back, the bottom product out, heat in from below."""
    base = y - cap * w
    m = x + w + out
    v = base - low
    top = v + box[1] / 2
    c.path([(x + w / 2, base), (x + w / 2, v), (m - box[0] / 2, v)], color=LIQUID, width=1.8, arrow="->")
    rect(c, m - box[0] / 2, v - box[1] / 2, m + box[0] / 2, top, colour="ink", fill=LIQUID, k=0.75, width=1.2)
    if name:
        words(c, m, v, name)
    c.path([(m, top), (m, y + up), (x + w - 0.3, y + up)], color=VAPOUR, width=1.6, arrow="->")
    c.arrow((m + box[0] / 2, v), (m + 1.9, v), color=LIQUID, width=1.4)
    if heat:
        for d in (-0.3, 0.3):
            flux(c, (m + d, v - box[1] / 2 - 0.85), (m + d, v - box[1] / 2 - 0.08), "heat")
    return {"boiler": (m, v), "heat": (m + 0.6, v - box[1] / 2 - 0.5), "product": (m + 2.0, v), "vapour": ((m + x + w) / 2, y + up),
            "liquid": ((x + w / 2 + m) / 2, v)}


def feeds(c, x, y, long=1.3, colour=FEED, width=1.8):
    """The arrow of the feed into the wall at x."""
    c.arrow((x - long, y), (x + 0.25, y), color=colour, width=width)


__all__ = ["ALPHA", "BACK", "Column", "FEED", "FILL", "FULL", "GREY", "HEAT", "LIQUID", "LOWER", "MAIN", "MARK", "MOLECULES", "OUR", "R0", "ROOT",
           "STATES", "STILL", "TEMPERATURES", "TENTHS", "TICKS", "UPPER", "VAPOUR", "WATER", "WRONG", "X_B", "X_D", "X_F", "boiling_pressure", "boils", "cross",
           "csv", "curve", "dot", "feeds", "flux", "foot", "frame", "graph", "head", "hook", "least", "liquid", "math", "minimum_reflux",
           "minimum_stages", "page", "person", "rect", "shade", "shell", "square", "stairs", "table", "tint", "tower", "tray", "vapour", "words"]
