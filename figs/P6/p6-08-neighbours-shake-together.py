"""P6, Chapter 8, fig:qui-together. A row of ten balls that move together, and one in which neighbours move against each other."""

from _p6_08 import BALLS, FULL, GREY, MANY, SMALL, WAY, arrow, ball, page, spring, way_of, words

from chb.figlib import figure


@figure("p6-08-neighbours-shake-together", size=(FULL, 2.7), kind="drawing",
        alt="Two rows of ten balls and eleven springs between two walls. Above, all balls have moved to the right, and the springs between "
        "them have nearly their old length. Below, neighbours have moved in opposite ways, and long and short springs follow each other.")
def f(c):
    page(c, FULL, 2.7)
    x0, x1 = 0.7, 12.7
    d = (x1 - x0) / (BALLS + 1)
    for y, n, color, name, high in (
        (4.9, 1, WAY, "all together: a slow shake", 0.42),
        (1.75, 10, MANY, "each against its neighbours: a fast shake", 0.27),
    ):
        for x in (x0, x1):
            c.segment((x, y - 0.5), (x, y + 0.5), width=2.2)
        spots = [x0] + [x0 + d * j + high * way_of(n, j) for j in range(1, BALLS + 1)] + [x1]
        for a, b in zip(spots, spots[1:]):
            spring(c, (a, y), (b, y), turns=5, high=0.12, color=GREY, width=0.8)
        for j in range(1, BALLS + 1):
            old, new = x0 + d * j, spots[j]
            c.segment((old, y - 0.62), (old, y - 0.42), color=GREY, width=0.8)
            ball(c, new, y, r=0.2, color=color)
            way = 0.8 if new > old else -0.8
            size = abs(way_of(n, j))
            if size > 0.25:
                arrow(c, (old - way * size * 0.35, y + 0.5), (old + way * size * 0.5, y + 0.5), color=color, width=1.3)
        words(c, 0.6, y + 1.05, name, pos="right", color=color)
    words(c, 12.8, 0.5, "short marks: the places at rest", pos="left", size=SMALL, color=GREY)
