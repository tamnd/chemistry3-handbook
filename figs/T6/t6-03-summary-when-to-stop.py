"""T6, Chapter 3, fig:sel-summary-when-to-stop. Order, ratio, price: the three questions in their order."""

import math

from _t6 import A, B, GREY, RIGHT, curve, mark, page, panel, plot, says, tint, words
from _t6_03 import BEST, COAL, hillt

from chb.figlib import FULL, figure


@figure("t6-03-summary-when-to-stop", size=(FULL, 2.9), kind="drawing",
        alt="Three cards from left to right with arrows between them. Order: side by side, is a high or a low level of A better? "
            "Ratio: in a row, how high is the hill of B and where is its top? Price: can A go back? Then stop before the top.")
def views(c):
    page(c, FULL, 2.9)
    for k, (name, ink, lines) in enumerate((("1. the order", A, ["side by side:", "high or low", "level of A?"]), ("2. the ratio", B, ["in a row: how", "high is the hill,", "where is its top?"]), ("3. the price", RIGHT, ["can A go back?", "Then stop", "before the top."]))):
        x0 = 0.1 + 4.65 * k
        panel(c, x0, 0.9, x0 + 4.0, 7.0, name, ink)
        words(c, x0 + 2.0, 1.95, lines)
        if k < 2:
            c.arrow((x0 + 4.05, 4.4), (x0 + 4.6, 4.4), width=1.6)
        at = plot(c, (x0 + 0.6, 3.4, x0 + 3.4, 5.9), (0, 1), (0, 1), (), (), "", "")
        if k == 0:
            curve(c, at, lambda s: 0.55 * s, 0, 0.95, colour=B, width=2.0)
            curve(c, at, lambda s: s * s, 0, 0.95, colour=COAL, width=2.0)
        elif k == 1:
            for ka, share in ((0.02, 0.0), (0.2, 0.35), (1, 0.6)):
                curve(c, at, lambda u: hillt(6 * u, ka), 0, 0.97, colour=tint(B, share) if share else B, width=2.0)
                t = math.log(ka) / (ka - 1) if ka != 1 else 1
                mark(c, *at(t / 6, hillt(t, ka)), B)
        else:
            curve(c, at, lambda u: hillt(6 * u), 0, 0.97, colour=B, width=2.0)
            mark(c, *at(BEST / 6, hillt(BEST)), GREY)
            mark(c, *at(0.693 / 6, hillt(0.693)), RIGHT, r=0.11)
            c.path([(at(BEST / 6, 0.92)[0], at(0, 0.92)[1]), (at(0.14, 0.92)[0], at(0, 0.92)[1])], arrow="->", width=1.4, color=RIGHT)
    says(c, 13.2, 0.4, "drawn from the curves of the chapter")
