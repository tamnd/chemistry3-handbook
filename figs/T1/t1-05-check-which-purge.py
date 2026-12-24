"""T1, Chapter 5, Section 5, check question. Two plants on the curve of the recycle."""

from _t1 import ROUND, page, words
from _t1_05 import LOOP, curve, plot

from chb.figlib import FULL, figure

H = 2.7


def recycle(p):
    return 4 * (100 - p) / (1 - 1 / p) - p


PLANTS = {"A": (4, 508), "B": (20, 317)}
for y, name in ((25, "A"), (5, "B")):
    p, r = PLANTS[name]
    assert abs(LOOP[y]["purge"] - p) < 1e-6 and round(recycle(p)) == r


@figure("t1-05-check-which-purge", size=(FULL, H), kind="graph",
        alt="The recycle against the purge for a feed of 100 mol. Plant A stands at a purge of 4 mol and a recycle of 508 mol, on the steep left part of the curve. Plant B stands at a purge of 20 mol and a recycle of 317 mol.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.1, 12.7, 5.6), (0, 50), (0, 800), range(0, 51, 10), (0, 200, 400, 600, 800), "purge, mol", "recycle, mol", grid=True)
    a = 1.7
    while recycle(a) > 800:
        a += 0.01
    curve(c, at, recycle, a, 50, colour=ROUND, width=2.4)
    for name, (p, r) in PLANTS.items():
        q = at(p, r)
        c.circle(q, 0.28, color=ROUND, width=1.3, fill="white")
        words(c, *q, name)
        words(c, q[0] + 0.45, q[1] + 0.3, f"purge {p} mol, recycle {r} mol", pos="right", gap=0)
