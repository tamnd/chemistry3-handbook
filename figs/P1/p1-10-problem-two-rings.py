"""P1, Chapter 10, fig:lew-problem-two-rings. The frame of naphthalene with its four kinds of bonds, a to d."""

from itertools import combinations

import numpy as np
from _p1_10 import MARK

from chb.figlib import WIDE, figure

W, R = np.sqrt(3) / 2, 1.0
P = {1: (W, 1), 2: (2 * W, .5), 3: (2 * W, -.5), 4: (W, -1), 10: (0, -.5), 5: (-W, -1), 6: (-2 * W, -.5), 7: (-2 * W, .5), 8: (-W, 1), 9: (0, .5)}
KIND = {(1, 2): "a", (3, 4): "a", (5, 6): "a", (7, 8): "a", (2, 3): "b", (6, 7): "b", (9, 1): "c", (4, 10): "c", (10, 5): "c", (8, 9): "c", (9, 10): "d"}
# all ways to give each of the ten atoms exactly one double bond
WAYS = [w for w in combinations(KIND, 5) if len({i for e in w for i in e}) == 10]
assert len(WAYS) == 3
for _e, _k in KIND.items():
    assert sum(_e in w for w in WAYS) == {"a": 2, "b": 1, "c": 1, "d": 1}[_k]


@figure("p1-10-problem-two-rings", size=(WIDE * 0.75, 1.4), kind="structure",
        alt="Two regular rings of six corners side by side, with one side in common. The bonds carry letters: the common side is d, the "
            "four bonds that leave it are c, the four next ones are a, and the two outermost sides are b.")
def two_rings(c):
    c.fixed = 1.0
    r = 1.2
    for (i, j), k in KIND.items():
        p, q = r * np.array(P[i]), r * np.array(P[j])
        c.segment(p, q, width=1.3)
        mid = (p + q) / 2
        o = r * np.array([W if mid[0] > 0 else -W, 0.0])
        n = np.array([1.0, 0.0]) if k == "d" else (mid - o) / np.hypot(*(mid - o))
        c.label(mid + 0.26 * n, k, pos="center", color=MARK)
