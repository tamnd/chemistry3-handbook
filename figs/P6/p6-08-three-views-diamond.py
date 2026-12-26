"""P6, Chapter 8, fig:qui-three-views. Diamond as a stone, as atoms on springs, and as a ladder."""

from _p6_08 import BACK, FACTOR, FULL, GREY, SMALL, STORE, arrow, ball, page, rungs, spring, tint, words

from chb.figlib import figure


@figure("p6-08-three-views-diamond", size=(FULL, 2.6), kind="three-views",
        alt="Left: a cut stone from the side. Middle: rows of carbon atoms joined by short springs, each to its neighbours. Right: a ladder with "
        "four wide steps, and the energy kT, which is less than a quarter of the first step.")
def f(c):
    page(c, FULL, 2.6)
    # the stone: a flat top, a belt and a point
    top, belt, point = [(1.45, 5.0), (3.05, 5.0)], [(0.55, 4.1), (1.5, 4.1), (3.0, 4.1), (3.95, 4.1)], (2.25, 1.75)
    c.path([top[0], top[1], belt[3], point, belt[0]], closed=True, width=1.4, fill=tint(FACTOR, 0.88))
    c.segment(belt[0], belt[3], width=0.8)
    for p, q in ((top[0], belt[1]), (top[1], belt[2]), (belt[1], point), (belt[2], point), ((2.25, 5.0), belt[1]), ((2.25, 5.0), belt[2])):
        c.segment(p, q, width=0.8)
    # the atoms: a net in which each one has springs to its neighbours, drawn as zigzag rows
    a, h = 0.82, 0.62
    spot = {(i, j): (5.35 + a * i, 1.95 + 1.27 * j + (h / 2 if (i + j) % 2 else -h / 2)) for i in range(5) for j in range(3)}
    for (i, j), p in spot.items():
        if (i + 1, j) in spot:
            spring(c, p, spot[i + 1, j], turns=4, high=0.09, color=GREY, width=0.7)
        if (i + j) % 2 and (i, j + 1) in spot:
            spring(c, p, spot[i, j + 1], turns=3, high=0.09, color=GREY, width=0.7)
        ball(c, *p, r=0.17, color=STORE)
    # the ladder
    rungs(c, 10.2, 12.2, 1.55, 1.25, (0, 1, 2, 3), color=FACTOR, width=1.8)
    kt = 1.25 * 298.15 / 1300
    c.path([(12.4, 1.55), (12.9, 1.55), (12.9, 1.55 + kt), (12.4, 1.55 + kt)], closed=True, color=GREY, width=0.7, fill=tint(GREY, 0.7), layer=BACK)
    words(c, 12.65, 1.55 + kt + 0.28, "$kT$", size=SMALL, color=GREY)
    arrow(c, (10.0, 1.55), (10.0, 2.8), color=FACTOR)
    words(c, 9.85, 2.17, "step", pos="left", size=SMALL, color=FACTOR)
    for x, s in ((2.25, "a stone"), (7.0, "atoms on springs"), (11.4, "one spring")):
        words(c, x, 0.45, s)
    assert kt < 1.25 / 4
