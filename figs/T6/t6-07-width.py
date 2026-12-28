"""T6, Chapter 7, section 3. Two vessels with one mean and two widths."""

from _t6 import REAL, TUBE, curve, page, plot, says, under, words
from _t6_07 import FULL, figure, same, tanks_e

H = 2.8
same(10 / 20 ** 0.5, 2.2, 1)
same(10 / 2 ** 0.5, 7.1, 1)


@figure("t6-07-width", size=(FULL, H), kind="graph",
        alt="Two curves E of t with the same mean of ten minutes. One is narrow and high, with a spread of 2.2 minutes to each side. The other is low and wide, with a spread of 7.1 minutes; it begins at once and has a long tail to the right.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.4, 12.4, 6.0), (0, 32), (0, 0.19), (0, 10, 20, 30), (0, 0.05, 0.1, 0.15), "minutes", r"$E(t)$ in $\mathrm{min^{-1}}$")
    for n, colour, y, name in ((20, TUBE, 0.103, r"$\sigma$ = 2.2 min"), (2, REAL, 0.035, r"$\sigma$ = 7.1 min")):
        f = lambda t, n=n: tanks_e(n, t / 10) / 10  # noqa: E731
        under(c, at, f, 0, 32, colour, share=0.85)
        curve(c, at, f, 0, 32, colour=colour, width=2.2, n=200)
        s = 10 / n ** 0.5
        c.path([at(10 - s, y), at(10 + s, y)], color=colour, width=1.4, arrow="<->")
        words(c, *at(13.4 if n == 20 else 18.2, y + (0.012 if n == 20 else 0.008)), name, pos="right", colour=colour)
    c.segment(at(10, 0), at(10, 0.19), width=1.0, dash="dashed")
    words(c, *at(10.3, 0.187), "one mean, 10 min", pos="right")
    says(c, 13.3, 0.3, "computed")
