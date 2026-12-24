"""P6, Chapter 6, fig:oph-ladders. The levels of para and of ortho hydrogen with their states."""

from _p6_06 import ENERGY, EVEN, FULL, GREY, MANY, ODD, SMALL, TH, arrow, h2, ladder, page, words

from chb.figlib import figure


@figure("p6-06-two-ladders-no-bridge", size=(FULL, 3.4), kind="energy-profile",
        alt="Two ladders. Para: J = 0 with 1 state, J = 2 with 5 states at 512 kelvin, J = 4 with 9 states at 1707. Ortho: J = 1 with 9 "
            "states at 171 kelvin, J = 3 with 21 states at 1024. Arrows go up and down inside each ladder. Between the ladders is a "
            "dashed line and the words no step.")
def f(c):
    page(c, FULL, 3.4)
    y0, k = 1.0, 0.302
    x1, x2 = 3.3, 10.0
    ladder(c, x1, y0, k, (0, 2, 4), 1, EVEN, gap=0.3, wide=0.21, width=2.0)
    ladder(c, x2, y0, k, (1, 3), 3, ODD, gap=0.21, wide=0.14, width=2.0)
    for x, js, color, side in ((1.7, (0, 2, 4), EVEN, 1), (7.65, (1, 3), ODD, 1)):
        for j in js:
            y = y0 + k * j * (j + 1)
            words(c, x - 0.35 if color == EVEN else 7.45, y, f"$J={j}$", pos="left", color=color)
            e = j * (j + 1) * TH
            words(c, 5.85 if color == EVEN else 12.45, y, f"{e:.0f} K" if j else "0", pos="left" if color == EVEN else "right", size=SMALL,
                  color=ENERGY)
    for x, a, b in ((x1, 0, 2), (x1, 2, 4), (x2, 1, 3)):
        p, q = y0 + k * a * (a + 1) + 0.12, y0 + k * b * (b + 1) - 0.12
        arrow(c, (x - 0.14, p), (x - 0.14, q), color=MANY, width=1.2)
        arrow(c, (x + 0.14, q), (x + 0.14, p), color=MANY, width=1.2)
    c.segment((6.25, 0.5), (6.25, 7.4), color=GREY, width=1.0, dash="dashed")
    words(c, 6.25, 7.75, "no step from one ladder to the other", size=SMALL, color=GREY)
    h2(c, x1 - 0.6, 8.25, False, r=0.24)
    words(c, x1, 8.25, "para", pos="right", color=EVEN)
    h2(c, x2 - 0.6, 8.25, True, r=0.24)
    words(c, x2, 8.25, "ortho", pos="right", color=ODD)
    words(c, x1, 0.4, "one spin state for each", size=SMALL, color=EVEN)
    words(c, x2, 0.4, "three spin states for each", size=SMALL, color=ODD)
