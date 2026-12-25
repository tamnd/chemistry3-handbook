"""M1, Chapter 12, fig:rop-two-acids. Two molecules of lactic acid make one ring of lactide and two of water."""

from _m1_12 import FULL, GREY, HEXAGON, LACTIDE, ONE, TWO, draw, figure, page, patch, words

ACID = "[OH:5][CH:6]([CH3:11])[C:1](=[O:7])[OH:8]"
SECOND = "[OH:2][CH:3]([CH3:9])[C:4](=[O:10])[OH:12]"


@figure("m1-12-two-acids-one-ring", size=(FULL, 1.95), kind="mechanism",
        alt="Left, two molecules of lactic acid face each other. The OH group of each acid group stands before an OH group of the other molecule. Middle, an arrow. Right, the ring of lactide with six atoms, and two molecules of water. The oxygen atoms of the first acid are blue, those of the second are orange.")
def f(c):
    page(c, FULL, 1.95)
    b, gap, x, y = 0.62, 0.72, 2.6, 2.5
    up = {k: (HEXAGON[k][0], HEXAGON[k][1] + gap) for k in (5, 6, 11, 1, 7)}
    up[8] = (up[1][0], up[1][1] - 1)
    low = {k: (HEXAGON[k][0], HEXAGON[k][1] - gap) for k in (2, 3, 9, 4, 10)}
    low[12] = (low[4][0], low[4][1] + 1)
    for smiles, xy, colour, k in ((ACID, up, ONE, 1), (SECOND, low, TWO, 2)):
        for n in xy:
            if n in (5, 7, 8, 2, 10, 12):
                patch(c, (x + b * xy[n][0], y + b * xy[n][1]), colour)
        draw(c, smiles, xy, x + b * xy[k][0] if k == 1 else x + b * xy[2][0], y + b * xy[k][1], bond=b) if k == 1 else \
            draw(c, smiles.replace(":2]", ":99]").replace(":3]", ":1]").replace(":99]", ":3]"),
                 {**{n: p for n, p in xy.items() if n not in (2, 3)}, 1: xy[3], 3: xy[2]}, x + b * xy[3][0], y + b * xy[3][1], bond=b)
    c.arrow((5.3, 2.5), (6.4, 2.5), color="ink", width=1.4)
    x = 8.8
    for n, colour in ((5, ONE), (7, ONE), (2, TWO), (10, TWO)):
        patch(c, (x + b * HEXAGON[n][0], y + b * HEXAGON[n][1]), colour)
    draw(c, LACTIDE, HEXAGON, x + b * HEXAGON[1][0], y + b * HEXAGON[1][1], bond=b)
    words(c, 10.9, 2.5, "+", GREY)
    for dy, colour in ((0.35, ONE), (-0.35, TWO)):
        patch(c, (11.95, 2.5 + dy), colour, 0.27)
        words(c, 11.95, 2.5 + dy, r"H$_2$O")
    words(c, 2.6, 0.3, "two molecules of lactic acid", GREY)
    words(c, 8.8, 0.3, "one ring of lactide", GREY)
    words(c, 11.95, 1.45, "water", GREY)
