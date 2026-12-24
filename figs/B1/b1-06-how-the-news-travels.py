"""B1, Chapter 6, fig:hbn-news. The haem of a β chain from its edge, with the helix below it and the corner at the border, in both shapes
(2DN2, chain B with its neighbour C; 2DN1, chain B). Both are laid on the plane of the ring."""

from itertools import pairwise

import numpy as np
from _b1 import page
from _b1_06 import BLUE, IRON, STORE, atoms, haem_frame, spot, words
from chb.figlib import FULL, figure

H = 3.3
K = 0.36                        # cm for 1 Å
TIGHT = "#B45309"
X = np.array([-0.707, -0.707])                          # along the ring, from the iron towards the border


def places(entry):
    """The iron, the N of the histidine and the backbone from 85 to 102 in the frame of the ring, and the same frame."""
    mid, a, b, up = haem_frame(entry, "B")
    turn = np.stack([X[0] * a + X[1] * b, up])
    ball = {n: p for _, n, at, p in atoms("chains", entry, "B") if at == "CA" and 85 <= n <= 102}
    row = [spot("near-iron", entry, "B", "FE", "HEM"), spot("near-iron", entry, "B", "NE2", "HIS", 92)] + [ball[n] for n in sorted(ball)]
    flat = [turn @ (p - mid) for p in row]
    return flat[0], flat[1], dict(zip(sorted(ball), flat[2:], strict=True)), lambda p: turn @ (p - mid)


T, R = places("2DN2"), places("2DN1")


def far(entry_a, entry_b, get):
    """The length of a move in all three directions, in Å."""
    out = []
    for entry in (entry_a, entry_b):
        mid, a, b, up = haem_frame(entry, "B")
        out.append(np.stack([a, b, up]) @ (get(entry) - mid))
    return float(np.linalg.norm(out[0] - out[1]))


BACK = {n: far("2DN2", "2DN1", lambda e, n=n: spot("chains", e, "B", "CA", None, n)) for n in range(92, 100)}
assert abs(BACK[92] - 1.5) < 0.06 and all(1.7 < BACK[n] < 3.0 for n in range(93, 100))
assert abs(far("2DN2", "2DN1", lambda e: spot("near-iron", e, "B", "FE", "HEM")) - 0.4) < 0.06
assert abs(far("2DN2", "2DN1", lambda e: spot("near-iron", e, "B", "NE2", "HIS", 92)) - 0.5) < 0.06


@figure("b1-06-how-the-news-travels", size=(FULL, H), kind="molecule-3d",
        alt="A haem from its edge as a horizontal line. Below it a chain of balls winds as a helix and ends in a corner on the right, beside a part of the chain opposite. The chain is drawn twice, in orange without oxygen and in teal with it. The two drawings differ little at the iron and most at the corner. Numbers: iron 0.4, nitrogen of the histidine 0.5, backbone at the histidine 1.5, corner 2 to 3 angstrom.")
def f(c):
    page(c, FULL, H)

    def at(p):
        return (3.7 + K * p[0], 7.4 + K * p[1])

    c.segment(at((-5.2, 0)), at((5.2, 0)), color="#9F1239", width=3.0)
    words(c, at((-5.4, 0)), "ring", "left", "#9F1239")
    opposite = [T[3](p) for _, n, a, p in atoms("chains", "2DN2", "C") if a == "CA" and 37 <= n <= 43]
    for p, q in pairwise(opposite):
        c.segment(at(p), at(q), color="light", width=5.0)
    for p in opposite:
        c.circle(at(p), 0.17, fill="light", color="white", width=0.5)
    for (iron, his, ball, _), colour in ((T, TIGHT), (R, STORE)):
        row = [at(ball[n]) for n in sorted(ball)]
        for p, q in pairwise(row):
            c.segment(p, q, color=colour, width=1.8)
        c.segment(at(iron), at(his), color=colour, width=1.4)
        c.segment(at(his), at(ball[92]), color=colour, width=1.2, dash="dashed")
        for n in sorted(ball):
            c.circle(at(ball[n]), 0.15 if n != 92 else 0.2, fill=colour, color="white", width=0.5)
        c.circle(at(his), 0.13, fill=BLUE, color="white", width=0.5)
        c.circle(at(iron), 0.19, fill=IRON, color=colour, width=1.0)
    for y, name, value in ((6.9, "iron", "0.4 Å"), (6.2, "N of the histidine", "0.5 Å"), (5.5, "backbone at the histidine", "1.5 Å"), (4.8, "corner", "2 to 3 Å")):
        words(c, (11.9, y), name, "left", "ink")
        words(c, (12.0, y), value, "right", "#BE123C")
    words(c, (11.9, 7.6), "moves by", "right", "mutedtext")
    for y, colour, name in ((1.7, TIGHT, "without oxygen, T"), (1.1, STORE, "with oxygen, R"), (0.5, "light", "chain opposite")):
        c.circle((0.5, y), 0.13, fill=colour, color=None)
        words(c, (0.65, y), name)
