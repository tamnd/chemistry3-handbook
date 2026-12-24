"""P6, Chapter 6, fig:oph-deuterium. The two ladders of deuterium with the weights six and three."""

from _p6_06 import EVEN, FULL, GREY, ODD, SMALL, STORE, THETA_R, ladder, page, words

from chb.figlib import figure


@figure("p6-06-deuterium-weights", size=(FULL, 3.1), kind="energy-profile",
        alt="Two ladders. Left J = 0 and 2 with six states of the spins: 6 and 30 short lines, called ortho. Right J = 1 and 3 with three "
            "states: 9 and 21 short lines, called para.")
def f(c):
    page(c, FULL, 3.1)
    y0, k = 1.2, 0.36
    left, right = 4.1, 10.0
    ladder(c, left, y0, k, (0, 2), 6, EVEN, gap=0.16, wide=0.11, width=1.7)
    ladder(c, right, y0, k, (1, 3), 3, ODD, gap=0.16, wide=0.11, width=1.7)
    for x, js, w, color, way in ((left, (0, 2), 6, EVEN, -1), (right, (1, 3), 3, ODD, 1)):
        for j in js:
            y = y0 + k * j * (j + 1)
            n = (2 * j + 1) * w
            words(c, x, y + 0.3, f"${2 * j + 1}\\times{w}={n}$", size=SMALL, color=color)
            words(c, x + way * (0.08 * n + 0.2), y, f"$J={j}$", pos="left" if way < 0 else "right", color=color)
    words(c, left, 6.95, "ortho: six states of the spins", color=EVEN)
    words(c, right, 6.95, "para: three states", color=ODD)
    c.segment((7.35, 0.9), (7.35, 6.4), color=GREY, width=0.6, dash="dotted")
    assert f"{THETA_R['D2']:.1f}" == "43.0"
    words(c, 6.73, 0.35, r"$\theta_\mathrm{r}$ = 43.0 K. One short line is one state.", size=SMALL, color=STORE)
