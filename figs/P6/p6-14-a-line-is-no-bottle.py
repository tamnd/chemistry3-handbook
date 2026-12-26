"""P6, Chapter 14, fig:top-no-bottle. Three moments at the top: there is always somebody, and never the same."""

from _p6_14 import BACK, ball, ENERGY, FULL, GREY, line, MANY, page, rect, slope, SMALL, WAY, words

from chb.figlib import figure


@figure("p6-14-a-line-is-no-bottle", size=(FULL, 2.7), kind="drawing",
        alt="Three panels, a tenth of a picosecond apart. Each has a pass with a line and a narrow strip around it. In each panel one "
        "numbered disc is in the strip: 3, then 2, then 1. The one before has moved down on the right.")
def f(c):
    page(c, FULL, 2.7)
    for i in range(3):
        x0 = 0.35 + 4.4 * i
        up = slope(c, x0, x0 + 4.0, 1.9, 2.0, sharp=1.8, foot=1.3)
        m = x0 + 2.0
        rect(c, m - 0.42, 1.3, m + 0.42, 5.2, color=None, fill=ENERGY, k=0.88, layer=BACK)
        line(c, (m, 3.6), (m, 5.2))
        for n, u in ((1, 0.55 + 0.75 * i), (2, 1.25 + 0.78 * i), (3, 2.05 + 0.75 * i)):
            if u < 3.8:
                ball(c, x0 + u, up(x0 + u) + 0.27, 0.24, color=MANY if u < 1.6 else ENERGY if u < 2.4 else WAY, name=f"{n}")
        words(c, m, 5.75, ("now", "0.1 ps later", "0.2 ps later")[i])
    words(c, 6.75, 0.65, "the strip is never empty for long, and nobody stays in it", size=SMALL, color=GREY)
