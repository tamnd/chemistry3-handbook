"""P6, Chapter 8, fig:qui-salt-six. A piece of table salt with one formula unit marked, and its six shakes."""

from _p6_08 import ENERGY, FULL, GREY, MANY, MARK, SMALL, WAY, arrow, ball, page, words

from chb.figlib import figure


@figure("p6-08-salt-has-two-atoms", size=(FULL, 2.6), kind="drawing",
        alt="Left: a layer of salt with small sodium and large chloride by turns, and a ring around one pair. Right: the pair drawn large, each "
        "ion with three double arrows in three directions, six in all.")
def f(c):
    page(c, FULL, 2.6)
    a = 0.86
    for i in range(6):
        for j in range(6):
            x, y = 0.95 + a * i, 1.3 + a * j
            if (i + j) % 2:
                ball(c, x, y, r=0.5, color=MANY, light=True)
            else:
                ball(c, x, y, r=0.3, color=WAY)
    x, y = 0.95 + a * 2.5, 1.3 + a * 2
    c.path([(x - 0.88, y - 0.6), (x + 1.03, y - 0.6), (x + 1.03, y + 0.6), (x - 0.88, y + 0.6)], closed=True, color=ENERGY, width=2.0, layer=MARK)
    c.segment((x + 1.03, y + 0.6), (6.9, 5.6), color=ENERGY, width=0.8, dash="dashed", layer=MARK)
    c.segment((x + 1.03, y - 0.6), (6.9, 1.5), color=ENERGY, width=0.8, dash="dashed", layer=MARK)
    for x, r, color, name in ((8.4, 0.52, WAY, "Na$^+$"), (11.4, 0.86, MANY, "Cl$^-$")):
        for u, v in ((1, 0), (0, 1), (0.68, 0.55)):
            for s in (-1, 1):
                arrow(
                    c, (x + s * (r + 0.03) * u, 3.55 + s * (r + 0.03) * v), (x + s * (r + 0.6) * u, 3.55 + s * (r + 0.6) * v), color=color, width=1.4
                )
        ball(c, x, 3.55, r=r, color=color, light=True)
        words(c, x, 3.55, name, color=color)
        words(c, x, 1.35, "3 shakes", color=color)
    words(c, 9.9, 0.55, "one formula unit: 6 shakes")
    words(c, 3.1, 0.3, "table salt", size=SMALL, color=GREY)
