"""M1, Chapter 8, fig:cei-hazard. A cube that is twice as wide holds eight times the heat and has four times the wall."""

from _m1_08 import FULL, HOT, ONE, figure, page, tint, words


@figure("m1-08-heat-of-growth-is-a-hazard", size=(FULL, 2.0), kind="graph",
        alt="A small cube and a cube of twice the width. Beside them two rows of bars. Heat in the mass: one square against eight. Wall: one square against four.")
def f(c):
    page(c, FULL, 2.0)

    def cube(x, y, a):
        d = 0.35 * a
        c.polygon([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], fill=tint(HOT, 0.72), color="ink", width=1.0)
        c.polygon([(x, y + a), (x + a, y + a), (x + a + d, y + a + d), (x + d, y + a + d)], fill=tint(HOT, 0.86), color="ink", width=1.0)
        c.polygon([(x + a, y), (x + a + d, y + d), (x + a + d, y + a + d), (x + a, y + a)], fill=tint(HOT, 0.6), color="ink", width=1.0)
    cube(0.6, 1.2, 1.1)
    cube(2.9, 1.2, 2.2)
    words(c, 1.15, 0.7, "width 1")
    words(c, 4.0, 0.7, "width 2")

    def bar(x, y, n, colour):
        for k in range(n):
            c.polygon([(x + 0.42 * k, y), (x + 0.42 * k + 0.36, y), (x + 0.42 * k + 0.36, y + 0.4), (x + 0.42 * k, y + 0.4)], fill=tint(colour, 0.4), color=colour, width=0.9)
        words(c, x + 0.42 * n + 0.12, y + 0.2, str(n), pos="right")
    words(c, 7.0, 4.4, "heat that is made", HOT, "right")
    bar(8.6, 3.75, 1, HOT)
    bar(8.6, 3.2, 8, HOT)
    words(c, 7.0, 2.35, "wall where it can leave", ONE, "right")
    bar(8.6, 1.7, 1, ONE)
    bar(8.6, 1.15, 4, ONE)
    for y in (3.95, 1.9):
        words(c, 8.4, y, "width 1", "mutedtext", "left")
        words(c, 8.4, y - 0.55, "width 2", "mutedtext", "left")
