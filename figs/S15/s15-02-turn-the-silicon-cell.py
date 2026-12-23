"""S15, Chapter 2, fig:doz-turn-the-silicon-cell. The cube of the silicon crystal from three sides, and the count. The still picture of
interactive/turn-the-silicon-cell."""

import itertools
import math
from fractions import Fraction

import numpy as np
from _s15 import BUILDS, COUNTS, MARK, STRUT, page

from chb.figlib import FULL, figure, tint
from chb.figlib.crystal import counted, diamond, share, sites

SILICON = diamond("Si")
PLACES = [p for _, p in sites(SILICON)]
KINDS = {Fraction(1, 8): ("corners", BUILDS), Fraction(1, 2): ("faces", COUNTS), Fraction(1): ("inside", MARK)}
TALLY = {s: sum(share(p) == s for p in PLACES) for s in KINDS}
assert list(TALLY.values()) == [8, 6, 4] and sum(s * n for s, n in TALLY.items()) == 8 == counted(SILICON)["Si"]
SIDE = 2.35


def seen(p, turn, tilt):
    """A point of the cube on the page: (right, up, toward the reader). The y of the crystal points up."""
    turn, tilt = math.radians(turn), math.radians(tilt)
    x, y, z = (SIDE * (t - 0.5) for t in p)
    u, w = x * math.cos(turn) + z * math.sin(turn), z * math.cos(turn) - x * math.sin(turn)
    return u, y * math.cos(tilt) - w * math.sin(tilt), y * math.sin(tilt) + w * math.cos(tilt)


def cell(c, cx, cy, turn, tilt):
    parts = []
    for a, b in itertools.combinations(itertools.product((0, 1), repeat=3), 2):
        if sum(abs(i - j) for i, j in zip(a, b, strict=True)) == 1:
            u, v = np.array(seen(a, turn, tilt)), np.array(seen(b, turn, tilt))
            parts.append(((u[2] + v[2]) / 2 - 0.1, "edge", (u[:2], v[:2])))
    for p, q in itertools.combinations(PLACES, 2):
        if abs(math.dist(p, q) - math.sqrt(3) / 4) < 1e-6:
            u, v = np.array(seen(p, turn, tilt)), np.array(seen(q, turn, tilt))
            for k in range(4):
                s, t = u + (v - u) * k / 4, u + (v - u) * (k + 1) / 4
                parts.append(((s[2] + t[2]) / 2, "bond", (s[:2], t[:2])))
    for p in PLACES:
        x, y, z = seen(p, turn, tilt)
        parts.append((z + 0.25, "atom", (x, y, KINDS[share(p)][1])))
    for _, kind, what in sorted(parts, key=lambda t: t[0]):
        if kind == "atom":
            x, y, colour = what
            c.circle((cx + x, cy + y), 0.17, fill=tint(colour, 0.45), color=colour, width=0.8)
        else:
            a, b = what
            c.segment((cx + a[0], cy + a[1]), (cx + b[0], cy + b[1]), color="muted" if kind == "bond" else "ink", width=1.6 if kind == "bond" else 0.6)


@figure("s15-02-turn-the-silicon-cell", size=(FULL, 2.5), kind="drawing",
        alt="A cube of the silicon crystal from three sides. It has 18 atoms in the drawing: eight blue ones at the corners, six orange ones on the faces and four teal ones inside. "
            "Beside it the count: 8 times one eighth is 1, 6 times one half is 3, 4 times 1 is 4, together 8.")
def three(c):
    page(c, FULL, 2.5)
    for k, (turn, tilt, t) in enumerate(((0, 0, "from the front"), (20, 14, "turned a little"), (45, 30, "turned more"))):
        x = 2.25 + 4.5 * k
        cell(c, x, 4.2, turn, tilt)
        c.text((x, 1.68), STRUT + t, pos="center", color="mutedtext")
    x = 0.5
    for s, (words, colour) in KINDS.items():
        n = TALLY[s]
        part = "" if s == 1 else rf"\times\tfrac{{1}}{{{s.denominator}}}"
        c.circle((x, 0.8), 0.17, fill=tint(colour, 0.45), color=colour, width=0.8)
        c.label((x + 0.35, 0.8), (rf"{n}\ \text{{{words}}}{part} = {int(n * s)}") if part else rf"{n}\ \text{{{words}}}", pos="right", gap=0)
        x += 4.25 if s != Fraction(1, 2) else 4.0
    c.label((11.65, 0.8), r"\text{together}\ 8", pos="right", gap=0, color=MARK)
