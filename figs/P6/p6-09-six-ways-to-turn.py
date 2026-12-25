"""P6, Chapter 9, fig:lef-six-ways. The still picture of the moving figure: the six ways of one molecule between four neighbours."""

import itertools
import math

from _p6_09 import FULL, GREY, MARK, SMALL, STORE, elements, page, seen, words
from chb.figlib import figure

FOUR = ((0.0, 0.0, 2.76), (-2.253, -1.301, -0.92), (0.0, 2.602, -0.92), (2.253, -1.301, -0.92))
TURN, TILT = 52, 33
WAYS = list(itertools.combinations(range(4), 2))
assert len(WAYS) == 6


def rim(p, q):
    """The point of the ring round p that lies in the direction of q."""
    d = math.dist(p[:2], q[:2])
    return tuple(p[i] + 0.27 * (q[i] - p[i]) / d for i in (0, 1))


@figure("p6-09-six-ways-to-turn", size=(FULL, 3.6), kind="molecule-3d",
        alt="Six pictures of a water molecule in the middle of four other oxygen atoms with the numbers 1 to 4, one above and three below. "
            "The two hydrogen atoms of the molecule point to 1 and 2, 1 and 3, 1 and 4, 2 and 3, 2 and 4, or 3 and 4. On the other two "
            "lines the hydrogen atoms belong to the neighbours.")
def f(c):
    page(c, FULL, 3.6)
    for n, way in enumerate(WAYS):
        at = (2.3 + 4.45 * (n % 3), 6.7 - 4.45 * (n // 3))
        pieces = []
        o = seen((0, 0, 0), TURN, TILT, at, 0.5)
        for k, d in enumerate(FOUR):
            p = seen(d, TURN, TILT, at, 0.5)
            mine = k in way
            f = 0.35 if mine else 0.65
            h = seen([f * v for v in d], TURN, TILT, at, 0.5)
            pieces += [((o[2] + p[2]) / 2 - 0.3, "far", o, rim(p, o), 0), (p[2], "O", p, k + 1, 0), (h[2] + 0.05, "H", h, mine, 0),
                       (h[2], "bond", o if mine else rim(p, h), h, mine)]
        pieces.append((0.0, "me", o, 0, 0))
        for _, kind, p, q, mine in sorted(pieces, key=lambda v: v[0]):
            if kind == "far":
                c.segment(p[:2], q[:2], color=GREY, width=0.8, dash="dashed", layer=MARK)
            elif kind == "bond":
                c.segment(p[:2], q[:2], color="ink" if mine else GREY, width=2.6 if mine else 1.2, layer=MARK)
            elif kind == "H":
                elements.atom(c, p[:2], "H", r=0.17 if q else 0.11, show="none", layer=MARK)
            elif kind == "me":
                elements.atom(c, p[:2], "O", r=0.3, show="none", layer=MARK)
            else:
                c.circle(p[:2], 0.24, color=GREY, fill="white", width=1.2, layer=MARK)
                c.text(p[:2], str(q), pos="center", color=STORE, size=SMALL, tick=True)
        words(c, at[0], at[1] - 2.02, f"way {n + 1}: to {way[0] + 1} and {way[1] + 1}")
