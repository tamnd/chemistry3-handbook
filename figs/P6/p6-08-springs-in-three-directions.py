"""P6, Chapter 8, fig:qui-three-springs. The still picture of the moving figure: one atom, held in three directions."""

from _p6_08 import FACTOR, FULL, GREY, MANY, SMALL, STORE, WAY, arrow, ball, page, place3, spring, words

from chb.figlib import figure

AXES = (((1, 0, 0), WAY), ((0, 1, 0), FACTOR), ((0, 0, 1), MANY))


@figure("p6-08-springs-in-three-directions", size=(FULL, 2.9), kind="drawing",
        alt="An atom in the middle and six neighbours, two on each of three axes that stand square to each other. A spring joins the atom "
        "with each neighbour, and each axis has its own colour. At the side the three shakes are drawn one by one.")
def f(c):
    page(c, FULL, 2.9)
    cx, cy, k = 3.9, 3.7, 2.45

    def at(p):
        u, v, z = place3(p, -32, 20)
        return (cx + k * u, cy + k * v), z

    ends = sorted(((at([s * v for v in d]), color) for d, color in AXES for s in (-1, 1)), key=lambda e: e[0][1])
    for i, ((p, z), color) in enumerate(ends):
        if i == 3:
            ball(c, cx, cy, r=0.36, color=STORE)
        spring(c, (cx, cy), p, turns=7, high=0.12, color=color, width=1.1)
        ball(c, *p, r=0.24 + 0.03 * z, color=GREY, light=True)
    ball(c, cx, cy, r=0.36, color=STORE)
    for i, ((d, color), name) in enumerate(zip(AXES, ("left and right", "up and down", "back and forth"))):
        x, y = 8.5, 5.9 - 1.75 * i
        u, v = [(1, 0), (0, 1), (0.72, 0.5)][i]
        for s in (-1, 1):
            arrow(c, (x + 0.3 * s * u, y + 0.3 * s * v), (x + 0.75 * s * u, y + 0.75 * s * v), color=color, width=1.4)
        ball(c, x, y, r=0.22, color=STORE)
        words(c, 9.7, y + 0.22, name, pos="right", color=color)
        words(c, 9.7, y - 0.25, "two squares, $kT$", pos="right", size=SMALL)
    words(c, 9.7, 0.6, "together $3kT$", pos="right")
