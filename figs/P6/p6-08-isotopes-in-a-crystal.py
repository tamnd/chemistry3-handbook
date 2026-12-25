"""P6, Chapter 8, fig:qui-isotopes. A valley with the lowest levels of a light and a heavy atom, and two crystals."""

from _p6_08 import FULL, GREY, MANY, SMALL, WAY, arrow, ball, log, page, sqrt, valley, words

from chb.figlib import figure


@figure("p6-08-isotopes-in-a-crystal", size=(FULL, 3.0), kind="energy-profile",
        alt="Left: a valley that is steep on the left and flat on the right, with a higher level for carbon 12 and a lower one for carbon 13."
        " The middle of the higher level lies farther to the right. Right: two square pieces of crystal of five by five atoms, the one of"
        " carbon 12 a little larger.")
def f(c):
    page(c, FULL, 3.0)
    x0, y0, wide, deep = 2.4, 1.5, 1.75, 5.0
    valley(c, x0, y0, wide, deep, right=1.55, left=0.6)
    mids = []
    for e, color, name in ((0.36, WAY, "$^{12}$C"), (0.17, MANY, "$^{13}$C")):
        a, b = x0 - wide * log(1 + sqrt(e)), x0 - wide * log(1 - sqrt(e))
        y = y0 + deep * e
        c.segment((a, y), (b, y), color=color, width=2.0)
        mids.append((a + b) / 2)
        c.circle((mids[-1], y), 0.09, color=color, fill=color, width=0.5)
        c.segment((mids[-1], y), (mids[-1], y0 - 0.2), color=color, width=0.8, dash="dashed")
        words(c, b + 0.2, y - 0.05, name, pos="right", color=color)
    assert mids[0] > mids[1] > x0
    arrow(c, (1.0, y0 - 0.2), (5.9, y0 - 0.2), color="ink", width=0.9)
    words(c, 3.6, 0.75, "distance to the neighbour", size=SMALL)
    words(c, 3.6, 0.3, "dots: the mean place", size=SMALL, color=GREY)
    big = 1 + 300 * 15e-5
    assert abs(big - 1.045) < 1e-9
    for x, a, color, name in ((6.95, 0.62 * big, WAY, "$^{12}$C"), (10.55, 0.62, MANY, "$^{13}$C")):
        for i in range(5):
            for j in range(5):
                ball(c, x + a * i, 2.0 + a * j, r=0.2, color=color)
        words(c, x + 2 * a, 1.2, name, color=color)
        c.segment((x - 0.42, 2.0), (x - 0.42, 2.0 + 4 * a), color=color, width=1.4)
    c.segment((6.45, 2.0 + 4 * 0.62 * big), (13.2, 2.0 + 4 * 0.62 * big), color=GREY, width=0.6, dash="dashed")
    words(c, 9.9, 5.35, "drawn 300 times too large: 15 parts in 100,000", size=SMALL, color=GREY)
