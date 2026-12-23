"""P6, Chapter 1, fig:thr-expansion-by-count. One, two and three atoms get twice the room: all their ways drawn one by one."""

from _p6_01 import FULL, GREY, MANY, SMALL, WAY, box, page, words

from chb.figlib import figure


@figure("p6-01-expansion-by-count", size=(FULL, 2.6), kind="drawing",
        alt="Three rows. On the left a box with a wall in the middle and one, two or three atoms with names in the "
            "left half. On the right all the ways after the wall is gone: 2 for one atom, 4 for two atoms, 8 for "
            "three atoms.")
def f(c):
    page(c, FULL, 2.6)
    W, H = 1.12, 0.62
    words(c, 0.9, 6.2, "before")
    words(c, 7.4, 6.2, "after the wall is gone")


    def small(x, y, names, state, wall):
        box(c, x, y, x + W, y + H, width=0.8)
        c.segment((x + W / 2, y), (x + W / 2, y + H), color="ink" if wall else GREY, width=1.6 if wall else 0.6,
                  dash="solid" if wall else "dashed")
        for half in (0, 1):
            here = [a for a, s in zip(names, state) if s == half]
            for k, a in enumerate(here):
                c.text((x + W * (0.25 + 0.5 * half) + 0.17 * (k - (len(here) - 1) / 2), y + H / 2), a, pos="center", color=WAY, size=SMALL, tick=True)


    for n, y in ((1, 4.9), (2, 3.6), (3, 1.7)):
        names = "abc"[:n]
        small(0.35, y, names, (0,) * n, True)
        c.arrow((1.75, y + H / 2), (2.45, y + H / 2), color=GREY)
        for k in range(2**n):
            state = [(k >> i) & 1 for i in range(n)]
            small(2.8 + 1.28 * (k % 4) + (0 if n < 3 else 0), y + 0.4 - 0.8 * (k // 4) if n == 3 else y, names, state, False)
        c.label((8.6, y + H / 2), {1: r"2\text{ ways}", 2: r"2\times2 = 4\text{ ways}", 3: r"2\times2\times2 = 8\text{ ways}"}[n], pos="right", color=MANY)
    words(c, 6.7, 0.35, "a, b, c: the names of the atoms", color=GREY)
