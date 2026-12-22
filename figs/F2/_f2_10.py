"""Shared by the figures of F2, Chapter 10: the thin tube and what is in it, a thermometer, a strip of temperatures, and the simplest law of melting.

The unit of the tubes is 1 mm of the real thing: 1 mm wide inside, 3 mm of powder. The melt has no colour; the pale blue is ours.
"""

import math
import random

from _f2_04 import PUSH, STEEL, tint

MELT = "#3B78A8"         # what is liquid
CRYSTAL = "#8C969E"      # what is solid
STRANGER = "#B3471B"     # a molecule of another kind
HOT = "#C0392B"          # the thread of a thermometer
GOOD = "#3F7D4E"         # an answer that is settled
GAS = 8.314462618        # J/(mol K)
ZERO = 273.15

# (melting temperature in K, heat of melting in J/mol), from the NIST Chemistry WebBook
BENZOIC = (395.52, 18000.0)
CINNAMIC = (406.1, 22600.0)
UREA = (406.0, 14600.0)

STAGES = ("dry", "wet", "sinking", "last crystal", "clear")
HIGH = {"dry": 3.0, "wet": 3.0, "sinking": 2.3, "last crystal": 1.5, "clear": 1.5}


def ends_at(solid, x):
    """The temperature in °C at which the last crystal goes, when the melt holds the amount fraction x of strangers. The simplest law:
    the strangers stay in the melt, and the melt mixes without heat."""
    t, heat = solid
    return 1 / (1 / t - GAS * math.log(1 - x) / heat) - ZERO


def in_the_melt(solid, celsius):
    """The other way round: the amount fraction of strangers in a melt that stands beside the crystals at this temperature."""
    t, heat = solid
    return 1 - math.exp(min(0.0, -heat / GAS * (1 / (celsius + ZERO) - 1 / t)))


def lowest(a, b):
    """Where two solids melt together: (amount fraction of b, temperature in °C)."""
    lo, hi = 1e-6, 1 - 1e-6
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if ends_at(a, mid) > ends_at(b, 1 - mid) else (lo, mid)
    return lo, ends_at(a, lo)


def melted(solid, stranger, x, celsius):
    """The share of a sample that is liquid, when it holds the amount fraction x of strangers."""
    if x == 0:
        return 0.0 if celsius < solid[0] - ZERO else 1.0
    if celsius < lowest(solid, stranger)[1]:
        return 0.0
    return min(1.0, x / max(1e-12, in_the_melt(solid, celsius)))


def stage(share, seen=0.2):
    """What the eye says to a share that is melted. `seen` is the share at which it notices the first wet; a choice of the drawing."""
    return "dry" if share < seen else "wet" if share < 0.45 else "sinking" if share < 0.8 else "last crystal" if share < 1 else "clear"


def crystal(c, x, y, size, rnd, colour=CRYSTAL, k=0.72, width=0.45):
    """One small crystal with its middle at (x, y)."""
    a, n = rnd.uniform(0, math.pi), rnd.choice((4, 5, 6))
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n + rnd.uniform(-0.25, 0.25)
        u, v = 1.25 * size * math.cos(t), 0.8 * size * math.sin(t)
        pts.append((x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)))
    c.path(pts, closed=True, fill=tint(colour, k), color=colour, width=width)


def powder(c, x, y, r, h, rnd, size=0.13, squeeze=1.0, colours=(CRYSTAL,)):
    """Crystals that fill a piece of tube of the half width r from y to y + h."""
    step = 1.75 * size
    rows, cols = max(1, round(h / step)), max(2, round(2 * r * squeeze / step))
    for i in range(rows):
        for k in range(cols):
            px = x - r * squeeze + (k + 0.5) * 2 * r * squeeze / cols + rnd.uniform(-0.03, 0.03)
            py = y + (i + 0.5) * h / rows + rnd.uniform(-0.03, 0.03)
            crystal(c, px, py, size * rnd.uniform(0.8, 1.05), rnd, colour=rnd.choice(colours))


def _floor(x, y, r, n=12):
    """The round end of the tube from the left wall to the right one; its lowest point is at y."""
    return [(x + r * math.cos(t), y + r + r * math.sin(t)) for t in [math.pi + math.pi * i / n for i in range(n + 1)]]


def tube(c, x, y, what="dry", r=0.5, long=5.4, seed=1, wall=0.16, colours=(CRYSTAL,), melt=MELT, top=True, size=0.13):
    """The thin tube with its sample in one of the five STAGES, or empty with what=None. (x, y) is the lowest point of the space inside."""
    rnd = random.Random(seed)
    o = r + wall
    c.path([(x - o, y + long), *_floor(x, y - wall, o), (x + o, y + long)], color=None, fill=tint(STEEL, 0.86), closed=True)
    c.path([(x - r, y + long), *_floor(x, y, r), (x + r, y + long)], color=None, fill="white", closed=True)
    if what in ("sinking", "last crystal", "clear"):
        z = {"sinking": 0.9}.get(what, 1.5)
        rim = [(x + r * u, y + z + 0.12 * u * u) for u in [1 - i / 6 for i in range(13)]]
        c.path([*_floor(x, y, r), *rim], closed=True, color=None, fill=tint(melt, 0.62))
        c.path(rim, color=melt, width=0.7)
    if what == "dry":
        powder(c, x, y + 0.16, 0.88 * r, 2.84, rnd, size=size, colours=colours)
    elif what == "wet":
        powder(c, x, y + 0.16, 0.8 * r, 2.8, rnd, size=size, colours=colours)
        for i in range(7):
            s = 1 if i % 2 else -1
            c.circle((x + s * 0.76 * r, y + 0.35 + 0.4 * i), 0.2 * r, fill=tint(melt, 0.3), color=melt, width=0.4, n=20)
    elif what == "sinking":
        powder(c, x, y + 0.3, 0.62 * r, 2.0, rnd, size=0.85 * size, colours=colours)
    elif what == "last crystal":
        crystal(c, x + 0.08 * r, y + 0.42, 1.15 * size, rnd, colour=colours[0], k=0.5, width=0.8)
    c.path([(x - r, y + long), *_floor(x, y, r), (x + r, y + long)], width=0.8)
    c.path([(x - o, y + long), *_floor(x, y - wall, o), (x + o, y + long)], width=0.8)
    if top:
        for s in (-1, 1):
            c.segment((x + s * r, y + long), (x + s * o, y + long), width=0.8)


def thermometer(c, x, y, long, thread, r=0.42, bulb=0.7, colour=HOT):
    """A thermometer with the middle of its bulb at (x, y); `thread` is the length of the red thread above the bulb."""
    c.path([(x - r, y), (x + r, y), (x + r, y + long), (x - r, y + long)], closed=True, fill="white", width=0.8)
    c.segment((x, y), (x, y + thread), color=colour, width=1.8)
    c.circle((x, y), bulb, fill=colour, width=0.8, n=40)


def oval(c, p, turn, fill, edge, r=0.42, width=0.6):
    """A flat molecule from the side, longer than it is thick."""
    a = math.radians(turn)
    pts = [(p[0] + r * math.cos(t) * math.cos(a) - 0.6 * r * math.sin(t) * math.sin(a), p[1] + r * math.cos(t) * math.sin(a) + 0.6 * r * math.sin(t) * math.cos(a))
           for t in [2 * math.pi * i / 28 for i in range(28)]]
    c.path(pts, closed=True, fill=fill, color=edge, width=width)


def words(c, x, y, lines, step, size="small", pos="right", colour="ink"):
    """Lines of text from (x, y) down."""
    for i, line in enumerate(lines):
        c.text((x, y - i * step), line, pos=pos, gap=0, size=size, color=colour)


def page(c, lines, w=9.4, h=5.2, lines_from=0.75, step=0.9, colours=()):
    """A page of a notebook with its lower left corner at (0, 0); the first line of text stands on the highest rule."""
    c.rounded_rect(0, 0, w, h, 0.12, fill="#FFFDF5", color=STEEL, width=0.8)
    rules = []
    y = lines_from
    while y < h - 0.6:
        c.segment((0.3, y), (w - 0.3, y), color="#A9BCCB", width=0.5)
        rules.append(y)
        y += step
    c.segment((1.1, 0), (1.1, h), color=tint(PUSH, 0.55), width=0.6)
    for i, line in enumerate(lines):
        if line:
            c.text((1.4, rules[-1 - i] + 0.28), line, pos="right", gap=0, size="small", color=colours[i] if i < len(colours) else "ink")


assert [round(ends_at(BENZOIC, x), 1) for x in (0, 0.01, 0.02, 0.05, 0.1)] == [122.4, 121.6, 120.9, 118.7, 114.9]
assert round(lowest(BENZOIC, CINNAMIC)[1], 1) == 86.5
