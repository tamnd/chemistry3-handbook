"""F7, Chapter 4, fig:mtb-three-sets. Three small sets of moves with their tables. The third one is not closed."""

from _f7 import page
from _f7_01 import cross, hook
from _f7_04 import TEX, grid, product, soft

from chb.figlib import FULL, figure


@figure("f7-04-three-sets-one-is-none", size=(FULL, 1.95), kind="drawing",
        alt="Three tables. E and C 2: four boxes with E or C 2, and a green hook. E, C 3 and C 3 squared: nine boxes with the same three moves, and a green hook. E, sigma 1 and sigma 2: two of the nine boxes hold C 3 and C 3 squared, with red rings, and there is a red cross.")
def sets(c):
    page(c, FULL, 1.95)
    tex = {**TEX, "C2": "C_2"}
    grid(c, 0.7, 4.2, ("E", "C2"), [["E", "C2"], ["C2", "E"]], 0.8, tex=tex, shade=lambda i, j, n: soft(n))
    grid(c, 4.6, 4.6, ("E", "C3", "C3^2"), product(("E", "C3", "C3^2")), 0.8, shade=lambda i, j, n: soft(n))
    three = ("E", "s1", "s2")
    out = [(i, j) for i in range(3) for j in range(3) if product(three)[i][j] not in three]
    assert out == [(1, 2), (2, 1)]
    grid(c, 9.3, 4.6, three, product(three), 0.8, shade=lambda i, j, n: soft(n), wrong=out)
    hook(c, (2.2, 0.65), 0.26)
    hook(c, (6.5, 0.65), 0.26)
    cross(c, (11.2, 0.65), 0.22)
