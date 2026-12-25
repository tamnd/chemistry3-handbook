"""F7, Chapter 12, fig:brk-many-ways. One, two or three ligands of six are others, with the numbers of moves and of ways."""

import itertools

from _f7_12 import OTHER_EDGE, SIX, TURN, left, page, paint, six

from chb.figlib import FULL, figure

CASES = ((0,), (0, 1), (0, 4), (0, 2, 4), (0, 1, 4))


@figure("f7-12-many-ways-down", size=(FULL, 2.4), kind="structure",
        alt="Five octahedra with some ligands of another colour. One ligand: 8 moves, 6 ways. Two opposite ones: 16 moves, 3 ways. Two neighbours: 4 moves, 12 ways. Three at one face: 6 moves, 8 ways. Three in a row: 4 moves, 12 ways.")
def ways(c):
    page(c, FULL, 2.4)
    c.text((0.15, 1.35), "moves", pos="right", gap=0, size="small", color=TURN, tick=True)
    c.text((0.15, 0.6), "ways", pos="right", gap=0, size="small", color=OTHER_EDGE, tick=True)
    for k, other in enumerate(CASES):
        x = 2.55 + 2.4 * k
        paint(six(c, (28, 20, 1.08, (x, 3.85)), other=other, r=0.18, rim=True))
        n = left(SIX, [int(j in other) for j in range(6)])
        same = [s for s in itertools.combinations(range(6), len(other)) if (sum(a // 2 == b // 2 for a, b in itertools.combinations(s, 2)) == sum(a // 2 == b // 2 for a, b in itertools.combinations(other, 2)))]
        assert n * len(same) == 48, (other, n, len(same))
        c.text((x, 1.35), str(n), color=TURN)
        c.text((x, 0.6), str(len(same)), color=OTHER_EDGE)
