"""F7, Chapter 2, fig:knd-kitchen. Eight things from a kitchen, drawn, for the problem on boxes."""

import math

from _f7 import _spot, page
from _f7_01 import box

from chb.figlib import FULL, figure

METAL, SIDE, DARK, CLAY, WATER = "#D5DAE1", "#AEB6C2", "#1F2937", "#E9C9A6", "#E8F1F8"


def oval(at, a, b, start=0, stop=360):
    return [(at[0] + a * math.cos(math.radians(t)), at[1] + b * math.sin(math.radians(t))) for t in range(start, stop + 1, 5)]


def can(c, at, r, h, side, top, squash=0.28, narrow=1.0, open_=False):
    """A round thing seen at a slant: a wall, a floor and a rim. at is the middle of the floor."""
    rim = (at[0], at[1] + h)
    c.path([*oval(at, r * narrow, r * narrow * squash, 180, 360), *oval(rim, r, r * squash, 0, 180)], closed=True, color=DARK, fill=side, width=1.2)
    c.path(oval(rim, r, r * squash), closed=True, color=DARK, fill=top, width=1.2)
    if open_:
        c.path(oval((rim[0], rim[1] - 0.02), 0.88 * r, 0.86 * r * squash), closed=True, color=DARK, width=0.7)


@figure("f7-02-problem-kitchen-page", size=(FULL, 3.2), kind="drawing",
        alt="Eight things in two rows. A mug with one handle. A plain drinking glass, wider at the top. A closed tin can. A baking dish with a rectangle as its floor and slanted walls. A square cake tin, open at the top. A closed packet of tea, a brick with three different edges. A cube of sugar. The round fan of a hood with four bent blades, all bent the same way.")
def kitchen(c):
    page(c, FULL, 3.2)
    xs, high, low = [1.68 + 3.365 * k for k in range(4)], 5.0, 1.0
    # mug
    x = xs[0] - 0.2
    c.path(oval((x + 0.95, high + 0.95), 0.62, 0.55, -95, 95), color=DARK, width=5.5)
    c.path(oval((x + 0.95, high + 0.95), 0.62, 0.55, -95, 95), color=CLAY, width=3.4)
    can(c, (x, high), 0.95, 1.75, CLAY, "#F7E9D8", open_=True)
    # glass
    can(c, (xs[1], high), 0.88, 2.0, WATER, "#F7FBFE", narrow=0.7, open_=True)
    # tin can, closed, with a rim at both ends
    can(c, (xs[2], high), 0.9, 1.75, METAL, "#EEF1F5")
    c.path(oval((xs[2], high + 1.75), 0.76, 0.2), closed=True, color=SIDE, width=0.9)
    c.path(oval((xs[2], high + 0.12), 0.9, 0.25, 180, 360), color=SIDE, width=0.9)
    c.path(oval((xs[2], high + 1.63), 0.9, 0.25, 180, 360), color=SIDE, width=0.9)

    # dish and cake tin: open, with walls that lean out
    def dish(at, floor, rim, h, fill):
        v = (28, 34, 0.92, at)
        lower = [_spot((s * floor[0], 0, t * floor[1]), *v)[0] for s, t in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
        upper = [_spot((s * rim[0], h, t * rim[1]), *v)[0] for s, t in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
        c.path(lower, closed=True, color=DARK, fill="white", width=0.8)
        for i, tone in ((2, "#F8FAFC"), (1, "#EDF1F5"), (3, "#EDF1F5"), (0, fill)):
            j = (i + 1) % 4
            c.path([lower[i], lower[j], upper[j], upper[i]], closed=True, color=DARK, fill=tone, width=1.1, opacity=0.8)

    dish((xs[3], high + 0.55), (1.05, 0.62), (1.35, 0.85), 0.75, CLAY)
    dish((xs[0], low + 0.75), (0.95, 0.95), (1.05, 1.05), 0.7, METAL)
    # packet of tea and sugar: closed bricks
    box(c, (0.78, 1.05, 0.42), (30, 20, 1.0, (xs[1], low + 1.15)), hidden=False)
    box(c, (0.72, 0.72, 0.72), (30, 22, 1.0, (xs[2], low + 1.0)), hidden=False)
    # fan with four blades that are bent the same way round, seen from the front
    at = (xs[3], low + 1.15)
    c.circle(at, 1.32, color=DARK, fill=METAL, width=1.2)
    c.circle(at, 1.2, color=DARK, fill="white", width=0.8)
    for k in range(4):
        a = 90 * k
        inner = [(0.2, a - 25), (0.6, a - 14), (1.1, a + 12)]
        outer = [(1.12, a + 50), (0.75, a + 48), (0.45, a + 42), (0.2, a + 35)]
        pts = [(at[0] + r * math.cos(math.radians(t)), at[1] + r * math.sin(math.radians(t))) for r, t in inner + outer]
        c.path(pts, closed=True, color=DARK, fill=SIDE, width=1.0)
        c.path(pts[:3], color=DARK, width=2.0)
    c.circle(at, 0.27, color=DARK, fill=METAL, width=1.0)
    for x, words in zip(xs, ("mug", "glass", "tin can", "baking dish"), strict=True):
        c.text((x, high - 0.65), words, size="footnotesize")
    for x, words in zip(xs, ("cake tin", "packet of tea", "cube of sugar", "fan"), strict=True):
        c.text((x, low - 0.6), words, size="footnotesize")
