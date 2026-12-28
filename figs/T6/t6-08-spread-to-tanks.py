"""T6, Chapter 8, Section 2. One, two, four and ten tanks with one mean."""

from _t6 import TANK, curve, page, plot, says, under, words
from _t6_08 import FULL, figure, tanks_e

H = 2.75


@figure("t6-08-spread-to-tanks", size=(FULL, H), kind="graph",
        alt="Four small graphs for one, two, four and ten tanks with the same mean. With one tank the curve falls from the start. With two there is a low hill, with four a higher one, with ten a narrow hill close to the mean. A bar under each hill shows the spread to both sides of the mean: 1, 0.71, 0.50 and 0.32 of the mean.")
def way(c):
    page(c, FULL, H)
    for k, n in enumerate((1, 2, 4, 10)):
        x0 = 0.75 + 3.28 * k
        at = plot(c, (x0, 1.95, x0 + 2.45, 4.9), (0, 2.5), (0, 1.6), (0, 1, 2), (0, 1), "", "$\\tau E$" if k == 0 else "")
        under(c, at, lambda x, n=n: tanks_e(n, x), 0, 2.5, TANK, share=0.8)
        curve(c, at, lambda x, n=n: tanks_e(n, x), 0, 2.5, TANK, width=2.0)
        s = n ** -0.5
        y = at(0, 1.48)[1]
        c.segment((at(1, 0)[0], at(1, 0)[1]), (at(1, 0)[0], y), color="ink", width=0.9, dash="dashed")
        c.path([(at(1 - s, 0)[0], y), (at(1 + s, 0)[0], y)], color="ink", width=1.4)
        for u in (1 - s, 1 + s):
            c.segment((at(u, 0)[0], y - 0.1), (at(u, 0)[0], y + 0.1), color="ink", width=1.4)
        words(c, x0 + 1.25, 6.2, f"{n} tank" + ("s" if n > 1 else ""))
        words(c, x0 + 1.25, 5.62, rf"$\sigma/\bar t = {s:.2f}$", colour="mutedtext")
    words(c, 6.9, 1.15, "time in units of the mean", colour="mutedtext")
    says(c, 13.3, 0.3, "computed, the bar is the spread to both sides of the mean")
