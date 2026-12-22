"""P1, Chapter 2, fig:mol-slide-the-cube. The cube of silicon, moved a little: no atom on a border, and eight inside."""

import itertools
import math

import numpy as np
from _p1_02 import MARK, tint

from chb.figlib import FULL, figure
from chb.figlib.crystal import diamond, share, sites

MOVE = 0.125                                           # of the edge, along each of the three edges
BLOCK = sorted({tuple(np.round(p, 6)) for _, p in sites(diamond("Si"), (2, 2, 2))})
ON = [p for p in BLOCK if max(p) <= 1]
IN = [p for p in BLOCK if all(MOVE < t < 1 + MOVE for t in p)]
assert len(ON) == 18 and sum(share(p) for p in ON) == 8 and len(IN) == 8
assert all(abs(t - MOVE) > 0.1 and abs(t - 1 - MOVE) > 0.1 for p in BLOCK for t in p)      # no atom on a border
TURN, TILT = math.radians(20), math.radians(14)


def seen(p):
    """A point on the page: (right, up, toward the reader)."""
    x, y, z = (4.4 * (t - 0.5) for t in p)
    u, w = x * math.cos(TURN) + z * math.sin(TURN), z * math.cos(TURN) - x * math.sin(TURN)
    return u, y * math.cos(TILT) - w * math.sin(TILT), y * math.sin(TILT) + w * math.cos(TILT)


def cube(c, low, atoms, whole):
    parts = []
    if low:
        for a, b in itertools.combinations(itertools.product((0, 1), repeat=3), 2):
            if sum(i != j for i, j in zip(a, b, strict=True)) == 1:
                c.segment(seen(a)[:2], seen(b)[:2], color="muted", width=0.5, dash="dashed")
    corners = [tuple(low + t for t in k) for k in itertools.product((0, 1), repeat=3)]
    for a, b in itertools.combinations(corners, 2):
        if sum(abs(i - j) > 0.5 for i, j in zip(a, b, strict=True)) == 1:
            u, v = np.array(seen(a)), np.array(seen(b))
            for k in range(6):
                s, t = u + (v - u) * k / 6, u + (v - u) * (k + 1) / 6
                parts.append(((s[2] + t[2]) / 2, "edge", (s[:2], t[:2])))
    for p in atoms:
        x, y, z = seen(p)
        parts.append((z, "atom", (x, y, p in whole)))
    for _, kind, what in sorted(parts, key=lambda t: t[0]):
        if kind == "atom":
            x, y, inside = what
            c.circle((x, y), 0.3, fill=tint(MARK, 0.35) if inside else tint("muted", 0.8), color=MARK if inside else "muted", width=0.9)
        else:
            c.segment(*what, color="ink", width=0.8)


@figure("p1-02-slide-the-cube", size=(FULL, 2.7), panels=2, kind="crystal",
        alt="Left: the cube of silicon with 18 atoms, of which only four lie inside. Right: the same atoms and a few of the next "
            "cubes, and the cube has moved by an eighth of its edge in each of the three directions. The old place is dashed. Eight atoms lie inside, "
            "and the others are outside.")
def slide_the_cube(a, b):
    a.caption, b.caption = "four atoms inside, fourteen on the border", "eight atoms inside, none on the border"
    cube(a, 0.0, ON, [p for p in ON if share(p) == 1])
    cube(b, MOVE, sorted({*ON, *IN}), IN)
