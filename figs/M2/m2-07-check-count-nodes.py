"""M2, Chapter 7, fig:rtb-check-nodes. Four waves on a chain of eight atoms: which one has the highest energy?"""

from itertools import pairwise

from _m2_bands import FULL, beads, figure, page, say

WAVES = {"a": (1, 1, 1, 1, -1, -1, -1, -1), "b": (1, -1, 1, -1, 1, -1, 1, -1), "c": (1, 1, -1, -1, 1, 1, -1, -1), "d": (1, 1, 1, 1, 1, 1, 1, 1)}
assert [sum(p != q for p, q in pairwise(w)) for w in WAVES.values()] == [1, 7, 3, 0]


@figure("m2-07-check-count-nodes", size=(FULL, 2.2), kind="orbital",
        alt="Four rows a to d with eight round orbitals each. Row a: four times plus, four times minus. Row b: plus and minus change from atom to atom. Row c: two plus, two "
            "minus, two plus, two minus. Row d: all plus.")
def check(c):
    page(c, FULL, 2.2)
    for (name, w), y in zip(WAVES.items(), (4.85, 3.5, 2.15, 0.8), strict=True):
        say(c, 2.3, y, name)
        beads(c, 3.4, y, w, step=1.0, r=0.4)
