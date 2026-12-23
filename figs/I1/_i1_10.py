"""Shared by the figures of I1, Chapter 10: the data of oxygen and sulfur, the ring of eight, the closed tubes and a tangle of chains.

Every energy comes from the data set oxygen-sulfur (data/I1/oxygen-sulfur). `say` stops the drawing when a printed number is not the
computed one.
"""

import math
import random

import numpy as np
from _i1_08 import DOWN, GOOD, MARK, STICK, UP, WRONG, _load, box, ce, cross, model, page, rect, say, seen, step
from chb.figlib import elements as el
from chb.figlib import tint

__all__ = ["DOWN", "GOOD", "MARK", "STICK", "UP", "WRONG", "box", "ce", "cross", "model", "page", "rect", "say", "seen", "step"]

DATA = _load("oxygen-sulfur")
N = DATA.numbers()
OXYGEN, SULFUR, FLUORINE = el.colour("O"), el.colour("S"), el.colour("F")
YELLOW, ORANGE, RED = "#F3CE36", "#DE8420", "#A5210F"          # the liquid at 120 to 160 °C, near 190 °C and above 300 °C
GLASS = "#5B6B7A"
ACID, BASE = "#B3261E", "#1D4ED8"                              # the two lines of the redox map
# Volts, a height is the oxidation number times the potential against the element (NBS 1982, computed for this chapter).
MAP_ACID = {-2: -0.288, 0: 0.0, 4: 1.799, 6: 2.114}
MAP_BASE = {-2: 0.953, 0: 0.0, 4: -2.637, 6: -4.509}
# The four particles with a bond between two oxygen atoms: distance in pm, electron pairs of one bond.
LENGTHS = {"O2": (120.8, 2.0), "O3": (127.8, 1.5), "O2^-": (135.0, 1.5), "H2O2": (145.2, 1.0)}
S8_BOND, S8_ANGLE, S8_TWIST = 205.9, 107.9, 98.9


def viscosity():
    """The points of the table, (°C, Pa s)."""
    return [(float(r["t_C"]), float(r["eta_poise"]) / 10) for r in DATA.read("viscosity.csv")]


def lengths_of_chains():
    """The mean number of rings in a chain, (K, number)."""
    return [(float(r["T_K"]), float(r["mean_S8_in_a_chain"])) for r in DATA.read("chains.csv")]


def crown():
    """The eight atoms of the ring in pm, built from the bond and the angle. The twist proves the shape."""
    across = 2 * S8_BOND * math.sin(math.radians(S8_ANGLE / 2))                    # from an atom to the next but one
    r = across / math.sqrt(2)
    h = math.sqrt(S8_BOND ** 2 - (2 * r * math.sin(math.pi / 8)) ** 2) / 2
    p = [np.array([r * math.cos(math.pi * i / 4), h if i % 2 == 0 else -h, r * math.sin(math.pi * i / 4)]) for i in range(8)]
    assert all(abs(np.linalg.norm(p[i] - p[i - 1]) - S8_BOND) < 0.01 for i in range(8))
    assert abs(twist(*p[:4]) - S8_TWIST) < 0.6, twist(*p[:4])
    return p


def twist(a, b, c, d):
    """The angle between the planes a b c and b c d, in degrees."""
    u, v, w = b - a, c - b, d - c
    n, m = np.cross(u, v), np.cross(v, w)
    return math.degrees(math.acos(np.dot(n, m) / np.linalg.norm(n) / np.linalg.norm(m)))


def beads(c, pts, r=0.075, fill=SULFUR, closed=False, width=1.1, free=(), stick=STICK):
    """A row of atoms on the page with sticks between them. `free` are the atoms with a free end, drawn with a dark dot."""
    for i in range(len(pts) - (0 if closed else 1)):
        c.segment(pts[i], pts[(i + 1) % len(pts)], color=stick, width=width)
    for i, p in enumerate(pts):
        c.circle(p, r, n=24, fill=fill, color="ink", width=0.4)
        if i in free:
            c.circle(p, 0.45 * r, n=12, fill="ink", color=None)


def small_ring(c, at, size=0.27, seed=0, r=0.075, fill=SULFUR, atoms=8):
    """One ring of eight as it lies somewhere in the liquid, turned by a random angle."""
    rng = random.Random(seed)
    turn, tilt, spin = rng.uniform(0, 45), rng.uniform(25, 75), math.radians(rng.uniform(0, 180))
    pts = []
    for p in crown():
        u = seen(p / 235.4, turn, tilt)
        x, y = size * u[0], size * u[1]
        pts.append((at[0] + x * math.cos(spin) - y * math.sin(spin), at[1] + x * math.sin(spin) + y * math.cos(spin)))
    if atoms < 8:
        pts = pts[:atoms]
    beads(c, pts, r, fill, closed=atoms == 8)
    return pts


def noodle(n, start, area, seed, step=0.16, bend=38.0, heading=None):
    """A chain of n atoms that wanders inside the area (x0, y0, x1, y1) and turns back at its walls."""
    rng = random.Random(seed)
    x0, y0, x1, y1 = area
    a = rng.uniform(0, 360) if heading is None else heading
    drift = rng.choice((-1, 1)) * 12
    pts = [np.array(start, float)]
    for i in range(n - 1):
        if rng.random() < 0.08:
            drift = -drift
        a += drift + rng.uniform(-bend, bend) * 0.5
        ahead = pts[-1] + 4.5 * step * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        if not (x0 < ahead[0] < x1 and y0 < ahead[1] < y1):                    # a wall is near: bend toward the middle
            to = math.degrees(math.atan2((y0 + y1) / 2 - pts[-1][1], (x0 + x1) / 2 - pts[-1][0]))
            a += 26 if (to - a) % 360 < 180 else -26
        for k in range(36):
            b = a + (k // 2 + 1) * 12 * (1 if k % 2 else -1) if k else a
            # a zigzag on top of the path, so that the row looks like atoms and not like a wire
            q = pts[-1] + step * np.array([math.cos(math.radians(b)), math.sin(math.radians(b))])
            if x0 < q[0] < x1 and y0 < q[1] < y1:
                a = b
                break
        pts.append(q)
    return [p + 0.028 * (1 if i % 2 else -1) * np.array([-math.sin(math.radians(35 * i)), math.cos(math.radians(35 * i))]) for i, p in enumerate(pts)]


def scatter(n, area, least, seed, keep=()):
    """n points in the area, at least `least` from each other and from the points in `keep`."""
    rng = random.Random(seed)
    x0, y0, x1, y1 = area
    out, tries = [], 0
    while len(out) < n:
        p = np.array([rng.uniform(x0, x1), rng.uniform(y0, y1)])
        tries += 1
        assert tries < 200000, "no room"
        if all(np.linalg.norm(p - q) > least for q in out) and all(np.linalg.norm(p - q) > 0.62 * least for q in keep):
            out.append(p)
    return out


def tube(c, x, y, length=4.2, r=0.42, liquid=(), colour=YELLOW):
    """A closed tube of glass with its lowest point at (x, y). `liquid` are pieces (low, high, width) above that point, where a
    width of 1 fills the tube and a smaller one is a stream in the middle or a film."""
    def outline(low, high, k):
        pts = []
        for i in range(61):
            z = low + (high - low) * i / 60
            half = r * k
            if z < r:
                half = min(half, math.sqrt(max(r * r - (r - z) ** 2, 0)))
            if z > length - r:
                half = min(half, math.sqrt(max(r * r - (z - length + r) ** 2, 0)))
            pts.append((half, z))
        return [(x + a, y + z) for a, z in pts] + [(x - a, y + z) for a, z in reversed(pts)]
    for low, high, k in liquid:
        c.path(outline(low, high, k), color=None, closed=True, fill=colour)
    c.rounded_rect(x - r, y, x + r, y + length, r, color=GLASS, width=1.5)
    c.segment((x - 0.55 * r, y + 1.2 * r), (x - 0.55 * r, y + length - 1.6 * r), color="white", width=1.0)


class Axes:
    """Two axes in a box (left, low, right, top) in cm. A log axis has the powers of ten as ticks. Call it with a point to get its place."""

    def __init__(self, c, place, xs, ys, xticks, yticks, xlog=False, ylog=False, grid=True, xsize="footnotesize", ysize="footnotesize"):
        self.place, self.xs, self.ys, self.xlog, self.ylog = place, xs, ys, xlog, ylog
        l, b, r, t = place
        for x, words in xticks:
            p = self(x, ys[0])[0]
            if grid:
                c.segment((p, b), (p, t), color="light", width=0.5)
            c.segment((p, b), (p, b - 0.1), width=0.8)
            c.label((p, b - 0.1), words, pos="below", gap=2, size=xsize, tick=True)
        for y, words in yticks:
            p = self(xs[0], y)[1]
            if grid:
                c.segment((l, p), (r, p), color="light", width=0.5)
            c.segment((l - 0.1, p), (l, p), width=0.8)
            c.label((l - 0.1, p), words, pos="left", gap=2, size=ysize, tick=True)
        c.path([(l, t), (l, b), (r, b)], width=1.0)

    def __call__(self, x, y):
        def part(v, ends, log):
            a, z = (math.log10(e) for e in ends) if log else ends
            return ((math.log10(v) if log else v) - a) / (z - a)
        l, b, r, t = self.place
        return (l + (r - l) * part(x, self.xs, self.xlog), b + (t - b) * part(y, self.ys, self.ylog))


def ten(k):
    """A power of ten as TeX, written out from 0.001 to 1000."""
    return f"{10 ** k:g}" if -4 < k < 4 else f"10^{{{k}}}"


def turned(c, x, y, size=0.38, color="muted"):
    """The sign for a tube that has been turned upside down: a half circle with an arrow head."""
    pts = [(x + size * math.cos(math.radians(a)), y + size * math.sin(math.radians(a))) for a in range(200, -25, -8)]
    c.path(pts, color=color, width=1.1, arrow="->")


crown()
