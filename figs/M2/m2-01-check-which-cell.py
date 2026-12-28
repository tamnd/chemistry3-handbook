"""M2, Chapter 1, fig:cub-check-cell. Three cells with atoms of one kind; B belongs to the list."""

import itertools

from _m2_01 import FCC, FULL, W, Scene, letter, page, panel
from chb.figlib import figure

FACES = [tuple(0.5 if k != i else e for k in range(3)) for i in range(3) for e in (0, 1)]
MORE = {"A": [(0.5, 0.5, 0.5)], "B": FACES, "C": FACES[4:]}
assert {tuple(x % 1 for x in p) for p in [(0, 0, 0), *MORE["B"]]} == set(FCC)
assert all({tuple(x % 1 for x in p) for p in [(0, 0, 0), *MORE[k]]} != set(FCC) for k in "AC")


@figure("m2-01-check-which-cell", size=(FULL, 2.1), kind="crystal",
        alt="Three cubes A, B and C with balls of one kind on all corners. A has one more ball in the centre. B has one more ball in the middle of each of the six faces. C has one more ball in the middle of the bottom and of the top.")
def f(c):
    page(c, FULL, 2.1)
    w = W / 3
    for i, k in enumerate("ABC"):
        x = w * (i + 0.5)
        panel(c, x - w / 2 + 0.06, 0.95, x + w / 2 - 0.06, 5.25, k=0.95)
        s = Scene(c, (x, 3.05), 2.6, 22, 14)
        s.box()
        for p in [*itertools.product((0, 1), repeat=3), *MORE[k]]:
            s.ball(p, "Cu", 0.085, show="none")
        s.paint()
        letter(c, x - w / 2 + 0.4, 4.88, k)
    c.text((W / 2, 0.42), r"the list: $(0, 0, 0)$, $(\tfrac12, \tfrac12, 0)$, $(\tfrac12, 0, \tfrac12)$, $(0, \tfrac12, \tfrac12)$", gap=0)
