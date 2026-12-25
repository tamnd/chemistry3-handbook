"""Shared by the figures of M1, Chapter 13: folded chains and tangles, nets of strands that keep their length, heat-flow curves with peaks of a
given area, the scale of temperatures with its marks, and the ten plastics of the map.

    plate(c, 1.0, 2.0, 1.2, 0.18, 8)                          # a chain that is folded eight times
    net = Net(6, 3, 0.9, seed=4); net.draw(c, (1, 1), 2.0)    # a net at twice its length, with strands as long as before
    curve = flow(step=(75.2, 0.4), cold=(133.2, 27.6, 5, 4), melt=(248.2, 31.8, 8, 4))
"""

import math
import random

import numpy as np
from _m1 import CRYSTAL, brackets, chain, unit, walk
from _m1_04 import GREY, LOOSE, ONE, RIGHT, STRUT, THREE, TWO, WRONG, coil, cross, dot, graph, hook, lines, page, panel, tint, words

from chb.figlib import BACK, MARK, molecules
from chb.figlib.tikz import FILL

COLD, HOT, ROOM = "#1D4ED8", "#BE123C", "#0F6868"
STUFF, STUFF_EDGE = "#F4E3BE", "#A16207"
W = 13.589                                               # the width of a full figure in cm

# Name, glass transition, melting (from, to), all in degrees Celsius; the sources stand in the caption of fig:hrd-map-of-two-temperatures
TEN = [("polyethylene (bag)", (-100, -100), (132, 132)), ("natural rubber (band)", (-72, -72), (6, 16)), ("polypropylene (box)", (0, 0), (160, 166)),
       ("nylon 6, dry", (47, 47), (215, 218)), ("PLA", (60, 65), (150, 160)), ("PET", (70, 70), (248, 250)), ("PVC (pipe)", (80, 80), None),
       ("polystyrene (cup)", (95, 95), None), ("acrylic glass (PMMA)", (105, 105), None), ("polycarbonate (PC)", (145, 145), None)]
assert [t for _, t, _ in TEN] == sorted(t for _, t, _ in TEN)

# Simulated readings of the lab: grams of paper, mm on the way up, mm on the way back
BAND = [(0, 81, 83), (20, 85, 86), (40, 89, 91), (60, 94, 96), (80, 97, 100), (100, 102, 106), (120, 107, 111), (140, 113, 118), (160, 120, 123)]


def share(rho, tangle, crystal):
    """The share of the mass that is crystal, from three densities."""
    return crystal / rho * (rho - tangle) / (crystal - tangle)


# ------------------------------------------------------------------------------------------ chains
def fold(x, y, high, gap, passes, up=True, sideways=False):
    """The line of a chain that goes up and down between the heights y and y + high, with a round turn between two passes."""
    out, r = [], gap / 2
    for k in range(passes):
        a, b = (y, y + high) if up == (k % 2 == 0) else (y + high, y)
        out += [(x + k * gap, a), (x + k * gap, b)]
        if k < passes - 1:
            s = 1 if b > a else -1
            out += [(x + k * gap + r - r * math.cos(t), b + s * r * math.sin(t)) for t in np.linspace(0.25, math.pi - 0.25, 7)]
    return [(q, p) for p, q in out] if sideways else out


def plate(c, x, y, high, gap, passes, colour=CRYSTAL, width=1.3, back=True, sideways=False, up=True):
    """A thin crystal: one folded chain, on a pale ground. sideways turns the plate by a quarter (x and y change their places)."""
    pts = fold(x, y, high, gap, passes, up, sideways)
    if back:
        a = [(x - gap / 2, y), (x + (passes - 0.5) * gap, y + high)]
        (x0, y0), (x1, y1) = [(q, p) for p, q in a] if sideways else a
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(CRYSTAL, 0.86), color=None, layer=FILL)
    c.path(pts, color=colour, width=width)
    return pts


def tangle(c, box, chains=5, length=60, seed=1, colour=LOOSE, width=1.0, step=0.1, turn=0.6):
    """Chains that bend by chance in a box."""
    dice = random.Random(seed)
    for _ in range(chains):
        c.path(coil(length, box, dice, step=step, turn=turn), color=colour, width=width)


def strand(p, q, long, seed=1, waves=3):
    """A bent line from p to q with the length `long`: a sum of waves whose height is found so that the length fits."""
    dice = random.Random(seed)
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = float(np.hypot(*(q - p)))
    if long < d:
        raise ValueError(f"a strand of {long:.2f} is too short for a way of {d:.2f}")
    u = (q - p) / d
    v = np.array([-u[1], u[0]])
    t = np.linspace(0, 1, 60)
    form = sum(dice.choice((-1, 1)) * dice.uniform(0.5, 1) / (k + 1) ** 0.6 * np.sin(math.pi * (k + 1) * t) for k in range(waves))
    lean = 0.25 * np.sin(2 * math.pi * t) * dice.choice((-1, 1))

    def line(a):
        return p + np.outer(d * t + a * lean, u) + np.outer(a * form, v)

    low, high = 0.0, 4 * long
    for _ in range(50):
        a = (low + high) / 2
        low, high = (a, high) if float(np.hypot(*np.diff(line(a), axis=0).T).sum()) < long else (low, a)
    return [tuple(r) for r in line(low)]


class Net:
    """Ties in rows, with strands of a fixed length between neighbours. At the stretch s the net is s times as long and thinner by the root of s."""

    def __init__(self, cols, rows, step=0.9, seed=1, slack=2.4, tied=True, reach=2.2):
        dice = random.Random(seed)
        self.p = {(i, j): (step * (i + dice.uniform(-0.15, 0.15)), step * (j + dice.uniform(-0.15, 0.15))) for i in range(cols) for j in range(rows)}
        self.pairs = [((i, j), (i + a, j + b)) for i in range(cols) for j in range(rows) for a, b in ((1, 0), (0, 1)) if (i + a, j + b) in self.p]
        self.long = {}
        for a, b in self.pairs:
            far = max(math.dist(self.at(a, s), self.at(b, s)) for s in (1.0, reach))
            self.long[a, b] = max(slack * 0.62 * math.dist(self.p[a], self.p[b]), 1.04 * far)
        self.seed, self.tied = seed, tied

    def at(self, k, s=1.0):
        x, y = self.p[k]
        return x * s, y / math.sqrt(s)

    def draw(self, c, o, s=1.0, colour=ONE, tie=TWO, width=1.1, r=0.1):
        for n, (a, b) in enumerate(self.pairs):
            pa, pb = self.at(a, s), self.at(b, s)
            c.path([(o[0] + x, o[1] + y) for x, y in strand(pa, pb, self.long[a, b], self.seed * 100 + n)], color=colour, width=width)
        for k in self.p:
            x, y = self.at(k, s)
            c.circle((o[0] + x, o[1] + y), r, fill=tie, color=tie, width=0.6, layer=MARK)


# ------------------------------------------------------------------------------------------ heat-flow curves
RATE = 10 / 60                                           # kelvin per second


def flow(step=None, cold=None, melt=None, base=0.12, drift=0.0004, wide=3.0):
    """The heat flow in W/g against the temperature in degrees Celsius. step is (temperature, change of the heat capacity in J/(g K)), and cold
    and melt are (temperature of the top, area in J/g, width to the left, width to the right)."""

    def bell(t, top, area, left, right):
        height = area * RATE / (math.sqrt(2 * math.pi) * (left + right) / 2)
        return height * math.exp(-0.5 * ((t - top) / (left if t < top else right)) ** 2)

    def value(t):
        y = base + drift * t
        if step:
            y += step[1] * RATE / (1 + math.exp(-(t - step[0]) / wide * 2.2))
        if cold:
            y -= bell(t, *cold)
        if melt:
            y += bell(t, *melt)
        return y

    return value


def area(fn, plain, a, b, n=4000):
    """The area between two curves in J/g."""
    h = (b - a) / n
    return sum(fn(a + (k + 0.5) * h) - plain(a + (k + 0.5) * h) for k in range(n)) * h / RATE


# ------------------------------------------------------------------------------------------ the scale of temperatures
class Scale:
    """A row of temperatures from left to right."""

    def __init__(self, x0, x1, a, b):
        self.x0, self.x1, self.a, self.b = x0, x1, a, b

    def __call__(self, t):
        return self.x0 + (self.x1 - self.x0) * (t - self.a) / (self.b - self.a)

    def axis(self, c, y, ticks, below=0.36, grid=None, name=""):
        c.segment((self.x0, y), (self.x1, y), color="ink", width=0.8)
        for t in ticks:
            c.segment((self(t), y - 0.07), (self(t), y + 0.07), color="ink", width=0.8)
            words(c, self(t), y - below, str(t).replace("-", "−"))
            if grid:
                c.segment((self(t), y), (self(t), grid), color="light", width=0.5, layer=BACK)
        if name:
            words(c, (self.x0 + self.x1) / 2, y - below - 0.45, name)

    def mark(self, c, y, glass, melt, r=0.13, high=0.13):
        """The open mark of the glass transition and the full mark of the melting, with the bar between them."""
        g = self((glass[0] + glass[1]) / 2)
        if melt:
            m = self((melt[0] + melt[1]) / 2)
            c.polygon([(g, y - high / 1.5), (m, y - high / 1.5), (m, y + high / 1.5), (g, y + high / 1.5)], fill=tint(CRYSTAL, 0.72), color=None, layer=FILL)
            for t in melt:
                c.circle((self(t), y), r, fill=HOT, color=HOT, width=1.0, layer=MARK)
        c.circle((g, y), r, fill="white", color=COLD, width=1.5, layer=MARK)


def minus(t):
    """A number with a true minus sign."""
    return str(t).replace("-", "−")


# ------------------------------------------------------------------------------------------ things
def cup(c, x, y, h=1.6, colour="#E8ECF3", edge="#475569", lip=True):
    """A yoghurt cup with the middle of its floor at (x, y)."""
    a, b = 0.36 * h, 0.5 * h
    c.polygon([(x - a, y), (x + a, y), (x + b, y + h), (x - b, y + h)], fill=colour, color=edge, width=1.2)
    if lip:
        c.segment((x - b - 0.07 * h, y + h), (x + b + 0.07 * h, y + h), color=edge, width=2.4)


def bag(c, x, y, h=1.3, handle=0.5, wide=1.3, colour="#DDE7F5", edge="#475569", waist=0.0, load=False):
    """A thin bag with two handles, with the middle of its floor at (x, y)."""
    a = wide / 2
    c.polygon([(x - a, y), (x + a, y), (x + a, y + h), (x - a, y + h)], fill=colour, color=edge, width=1.1)
    s = 0.17 - waist
    for side in (-1, 1):
        m = x + side * 0.55 * a
        c.path([(m - s, y + h), (m - s * 0.8, y + h + handle), (m + s * 0.8, y + h + handle), (m + s, y + h)], color=edge, width=1.6)
    if load:
        c.circle((x - 0.22, y + 0.24), 0.21, fill="#F6C9A8", color="#9A3412", width=0.9)
        c.circle((x + 0.22, y + 0.24), 0.21, fill="#F6C9A8", color="#9A3412", width=0.9)


def loop(c, x, y, a, b, colour=TWO, width=2.4):
    """A rubber band as a flat ring with half axes a and b round (x, y)."""
    c.path([(x + a * math.cos(t), y + b * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 61)], color=colour, width=width, closed=True)


__all__ = ["BACK", "BAND", "COLD", "CRYSTAL", "FILL", "GREY", "HOT", "LOOSE", "MARK", "Net", "ONE", "RATE", "RIGHT", "ROOM", "STRUT", "STUFF", "STUFF_EDGE", "Scale",
           "TEN", "THREE", "TWO", "W", "WRONG", "area", "bag", "brackets", "chain", "coil", "cross", "cup", "dot", "flow", "fold", "graph", "hook", "lines", "loop",
           "minus", "molecules", "page", "panel", "plate", "share", "strand", "tangle", "tint", "unit", "walk", "words"]
