"""P6, Chapter 14, fig:top-three-tops. Three invented molecules in the valley and at the top."""

from _p6_14 import BACK, ball, cos, ENERGY, FULL, GREY, MANY, page, radians, sin, SMALL, tint, WAY, words

from chb.figlib import figure


@figure("p6-14-problem-three-tops", size=(FULL, 3.2), kind="structure",
        alt="Three columns X, Y and Z. Above, the molecules in the valley, below at the top. X: the bond to the last ball is "
        "stretched and dashed. Y: a chain of six balls has bent until its two ends nearly touch. Z: a small ball sits between two "
        "neighbours with two dashed bonds.")
def f(c):
    page(c, FULL, 3.2)
    def bonds(pts, ways, dashed=()):
        for i, j in ways:
            c.segment(pts[i], pts[j], color=GREY, width=3.0, layer=BACK)
        for i, j in dashed:
            c.segment(pts[i], pts[j], color=ENERGY, width=1.8, dash="dashed", layer=BACK)

    def balls(pts, small=(), last=()):
        for i, (x, y) in enumerate(pts):
            ball(c, x, y, 0.17 if i in small else 0.27, color=MANY if i in small or i in last else WAY)

    for k, name in enumerate("XYZ"):
        x = 2.2 + 4.5 * k
        words(c, x, 7.65, name)
        if k:
            c.segment((x - 2.25, 0.4), (x - 2.25, 7.4), color=tint(GREY, 0.6), width=0.7)
    words(c, 0.2, 7.65, "valley", pos="right", size=SMALL, color=GREY)
    words(c, 0.2, 3.65, "top", pos="right", size=SMALL, color=GREY)
    c.segment((0.2, 4.05), (13.2, 4.05), color=tint(GREY, 0.6), width=0.7)
    chain = [(1.0, 5.6), (1.7, 6.0), (2.4, 5.6), (3.1, 6.0)]
    bonds(chain, ((0, 1), (1, 2), (2, 3)))
    balls(chain, last=(3,))
    apart = [(0.8, 1.9), (1.5, 2.3), (2.2, 1.9), (3.6, 2.5)]
    bonds(apart, ((0, 1), (1, 2)), ((2, 3),))
    balls(apart, last=(3,))
    c.path([(3.6 + 0.55 * cos(radians(a)), 2.5 + 0.55 * sin(radians(a))) for a in range(20, 161, 10)], color=MANY, width=1.2, arrow="->")
    six = [(5.0 + 0.68 * i, 5.55 + 0.4 * (i % 2)) for i in range(6)]
    bonds(six, [(i, i + 1) for i in range(5)])
    balls(six, last=(0, 5))
    ring = [(6.7 + 1.0 * cos(radians(a)), 2.05 + 1.0 * sin(radians(a))) for a in (112, 170, 230, 290, 350, 48)]
    ring[0], ring[5] = (6.05, 2.98), (7.35, 2.98)
    bonds(ring, [(i, i + 1) for i in range(5)], ((0, 5),))
    balls(ring, last=(0, 5))
    left = [(10.4, 5.4), (11.6, 5.4), (10.4, 6.35)]
    bonds(left, ((0, 1), (0, 2)))
    balls(left, small=(2,))
    mid = [(10.4, 1.7), (11.6, 1.7), (11.0, 2.75)]
    bonds(mid, ((0, 1),), ((0, 2), (1, 2)))
    balls(mid, small=(2,))
    words(c, 13.2, 0.35, "invented molecules", pos="left", size=SMALL, color=GREY)
