"""O1, Chapter 2, fig:drw-packed. Straight chains in rows and bent chains in a heap, in two boxes of one size. The places of the
bent chains are found by chance with a fixed seed."""

import numpy as np
from _o1_02 import STRUT, page
from chb.figlib import FULL, figure

H = 2.5
SEED = 2
W, HIGH = 6.0, 4.7
STRAIGHT = np.array([(k * 0.16 - 1.36, 0.07 * (-1) ** k) for k in range(18)])


def bent():
    """A chain of the same length with a bend of 60 degrees in the middle."""
    p = STRAIGHT.copy()
    t = np.radians(60)
    turn = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
    p[9:] = (p[9:] - p[8]) @ turn.T + p[8]
    return p - p.mean(axis=0)


def heap(shape, near, tries, rng):
    """Put chains at places and angles by chance, and keep each one that touches no other."""
    out = []
    for _ in range(tries):
        a = rng.uniform(0, 2 * np.pi)
        q = shape @ np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]]) + rng.uniform((0, 0), (W, HIGH))
        if q.min() < 0.12 or q[:, 0].max() > W - 0.12 or q[:, 1].max() > HIGH - 0.12:
            continue
        if all(np.min(np.hypot(*(q[:, None] - o[None]).transpose(2, 0, 1))) > near for o in out):
            out.append(q)
    return out


@figure("o1-02-packed-and-loose", size=(FULL, H), aspect="auto", kind="particles",
        alt="Two boxes of the same size. In the left one straight chains lie side by side in close rows. In the right one bent chains lie in all "
            "directions with holes between them, and there are fewer of them.")
def packed_and_loose(c):
    page(c, FULL, H)
    rows = [STRAIGHT + (1.5 + 3.0 * i, 0.3 + 0.373 * k) for i in range(2) for k in range(12)]
    loose = heap(bent(), 0.26, 60000, np.random.default_rng(SEED))
    for x0, chains, colour, words in ((0.35, rows, "#475569", "straight chains: a crystal"), (7.1, loose, "#B45309", "bent chains: a liquid")):
        c.polygon([(x0, 1.0), (x0 + W, 1.0), (x0 + W, 1.0 + HIGH), (x0, 1.0 + HIGH)], fill="white", color="muted", width=0.8)
        for q in chains:
            c.path([(x0 + u, 1.0 + v) for u, v in q], color=colour, width=2.2)
        c.text((x0 + W / 2, 0.5), STRUT + words)
    assert len(loose) < 0.75 * len(rows), (len(loose), len(rows))
