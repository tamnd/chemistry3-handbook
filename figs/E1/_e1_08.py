"""Shared by the figures of E1 Chapter 8, The Laundry: the five jobs with their colours and numbers, a heap of powder, a
shirt with its stains, a clear cup, and a frame for a picture of the lab.

The number of a job stands beside its colour each time, so colour is never the only sign.
"""

import math
import random

from _e1 import tint

from chb.figlib import FILL

JOBS = {1: ("loosen fat", "#0F6868"), 2: ("clear the water", "#1D4ED8"), 3: ("cut", "#15803D"), 4: ("take the colour", "#B45309"),
        5: ("change the look", "#86198F")}
STRUT = r"\strut "
BUTTER, BLOOD, TEA, SAND = "#D9A514", "#9F1239", "#8B5A2B", "#9A8F7A"     # the four stains; a figure with them keeps its colours
# what is in the box, with its job: 3 + 4 + 4 + 2 + 2
HEAPS = [("soap", 1), ("anionic|surfactant", 1), ("non-ionic|surfactant", 1), ("washing|soda", 2), ("zeolite", 2), ("citrate", 2),
         ("polycar-|boxylate", 2), ("protease", 3), ("amylase", 3), ("lipase", 3), ("cellulase", 3), ("percar-|bonate", 4), ("helper", 4),
         ("brightener", 5), ("perfume", 5)]
assert [sum(1 for _, k in HEAPS if k == j) for j in JOBS] == [3, 4, 4, 2, 2]


def job(c, p, k, r=0.2):
    """The number of a job in a disc of its colour."""
    c.circle(p, r, fill=JOBS[k][1], color="white", width=0.4)
    c.label(p, str(k), pos="center", color="white")


def heap(c, x, y, w, h, colour="#6B7280", seed=1, dots=16):
    """A heap of powder on the line y, with its middle at x."""
    top = [(x + w * (t / 20 - 0.5), y + h * math.exp(-((t / 20 - 0.5) / 0.23) ** 2) - h * math.exp(-(0.5 / 0.23) ** 2)) for t in range(21)]
    c.path(top, closed=True, color=colour, width=0.8, fill=tint(colour, 0.8), layer=FILL)
    dice = random.Random(seed)
    n = 0
    while n < dots:
        u, v = dice.uniform(-0.4, 0.4), dice.uniform(0.08, 0.85)
        if v < math.exp(-(u / 0.23) ** 2) - 0.1:
            c.circle((x + w * u, y + h * v), 0.022, color=colour, fill=colour, width=0.2)
            n += 1


def shirt(c, x, y, s=1.0, fill="white", colour="ink", width=1.0):
    """A shirt with the middle of its lower hem at (x, y). It is 2.6 s wide with its sleeves, and 2.5 s high."""
    right = [(0.8, 0), (0.8, 1.55), (1.05, 1.3), (1.42, 1.65), (0.85, 2.4), (0.36, 2.5)]
    neck = [(0.36 * math.cos(math.radians(a)), 2.5 - 0.3 * math.sin(math.radians(a))) for a in range(15, 180, 15)]
    pts = right + neck + [(-u, v) for u, v in reversed(right)]
    c.path([(x + s * u, y + s * v) for u, v in pts], closed=True, color=colour, width=width, fill=fill, layer=FILL)


def stain(c, p, r, colour, seed=1, k=0.35, flat=1.0):
    """A stain: a blob with an uneven edge."""
    dice = random.Random(seed)
    phase = [dice.uniform(0, 6.28) for _ in range(3)]
    pts = []
    for a in range(0, 360, 6):
        t = math.radians(a)
        q = r * (1 + 0.12 * math.sin(2 * t + phase[0]) + 0.09 * math.sin(3 * t + phase[1]) + 0.05 * math.sin(5 * t + phase[2]))
        pts.append((p[0] + q * math.cos(t), p[1] + flat * q * math.sin(t)))
    c.path(pts, closed=True, color=colour, width=0.7, fill=tint(colour, k), layer=FILL)


def cup(c, x, y, w, h, level=0.0, fill=None, lean=0.12):
    """A clear plastic cup with its lower left corner at (x, y), a little wider at the top, filled to `level` of its height."""
    def side(v):
        return x - lean * v, x + w + lean * v
    if level:
        a, b = side(level)
        c.path([(x, y), (x + w, y), (b, y + level * h), (a, y + level * h)], closed=True, color=None, fill=fill or tint("#0284C7", 0.86), layer=FILL)
        c.segment((a, y + level * h), (b, y + level * h), color="#0284C7", width=0.7)
    a, b = side(1.0)
    c.path([(a, y + h), (x, y), (x + w, y), (b, y + h)], color="ink", width=1.0)
    return side


def frame(c, x0, y0, x1, y1, title="", number=None, fill=None):
    """The frame of one picture of a row, with its number and its title over it."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color="muted", width=0.6, fill=fill, layer=FILL)
    if number is not None:
        c.circle((x0 + 0.24, y1 + 0.3), 0.19, fill="ink", color="ink", width=0.4)
        c.label((x0 + 0.24, y1 + 0.3), str(number), pos="center", color="white")
    if title:
        c.text((x0 + (0.5 if number is not None else 0.05), y1 + 0.3), STRUT + title, pos="right", gap=0)


# ---- chains, rings and the enzyme

PROTEIN, SUGAR, ENZYME = "#BE123C", "#B45309", "#15803D"


def beads(c, pts, r=0.12, colour=PROTEIN, links=True):
    """A protein chain as beads on a line: one bead is one amino acid."""
    if links:
        c.path(pts, color=colour, width=1.0)
    for p in pts:
        c.circle(p, r, color=colour, fill=tint(colour, 0.45), width=0.7)


def rings(c, p, n, r=0.17, colour=SUGAR, angle=0.0, wave=0.0):
    """A chain of n sugar rings from p: starch with a wave, cellulose straight."""
    u, last = (math.cos(math.radians(angle)), math.sin(math.radians(angle))), None
    for k in range(n):
        d, e = 2.75 * r * k, wave * math.sin(0.9 * k)
        q = (p[0] + d * u[0] - e * u[1], p[1] + d * u[1] + e * u[0])
        if last:
            c.segment(last, q, color=colour, width=0.8)
        last = q
        hexa = [(q[0] + r * math.cos(math.radians(60 * i)), q[1] + r * math.sin(math.radians(60 * i))) for i in range(6)]
        c.path(hexa, closed=True, color=colour, width=0.8, fill=tint(colour, 0.7))


def enzyme(c, p, r=0.8, colour=ENZYME, up=90.0, gap=17.0, floor=0.18):
    """An enzyme as a ball with a cleft that opens in the direction `up`. gap is half the width of the cleft at the edge,
    in degrees, and floor is where the cleft ends, as a share of the radius from the middle."""
    pts = [(p[0] + r * math.cos(math.radians(a)), p[1] + r * math.sin(math.radians(a)))
           for a in [up + gap + (360 - 2 * gap) * k / 60 for k in range(61)]]
    w = r * math.sin(math.radians(gap)) * 0.8
    f, s = (math.cos(math.radians(up)), math.sin(math.radians(up))), (math.sin(math.radians(up)), -math.cos(math.radians(up)))
    pts += [(p[0] + floor * r * f[0] + w * s[0], p[1] + floor * r * f[1] + w * s[1]), (p[0] + floor * r * f[0] - w * s[0], p[1] + floor * r * f[1] - w * s[1])]
    c.path(pts, closed=True, color=colour, width=1.1, fill=tint(colour, 0.75), layer=FILL)


def polyene(c, p, n, step=0.42, rise=0.13, out=(), colour="ink"):
    """A row of n double bonds with single bonds between them, from p to the right. A bond named in `out` (from 0) is single
    and has an OH at each end. Gives the end of the row."""
    pts = [(p[0] + step * k, p[1] + (rise if k % 2 else -rise)) for k in range(2 * n)]
    c.path(pts, color=colour, width=1.2)
    for k in range(n):
        a, b = pts[2 * k], pts[2 * k + 1]
        if k in out:
            for q, s in ((a, -1), (b, 1)):
                c.segment(q, (q[0], q[1] + s * 0.3), color=colour, width=1.2)
                c.text((q[0], q[1] + s * 0.5), "OH", color="#BE123C")
            continue
        d = math.hypot(b[0] - a[0], b[1] - a[1])
        u = ((b[0] - a[0]) / d, (b[1] - a[1]) / d)
        m = (-0.085 * u[1], 0.085 * u[0])
        c.segment((a[0] + 0.06 * u[0] + m[0], a[1] + 0.06 * u[1] + m[1]), (b[0] - 0.06 * u[0] + m[0], b[1] - 0.06 * u[1] + m[1]), color=colour, width=1.2)
    return pts[-1]


__all__ = ["BLOOD", "BUTTER", "ENZYME", "HEAPS", "JOBS", "PROTEIN", "SAND", "STRUT", "SUGAR", "TEA", "beads", "cup", "enzyme", "frame", "heap", "job", "polyene",
           "rings", "shirt", "stain"]
