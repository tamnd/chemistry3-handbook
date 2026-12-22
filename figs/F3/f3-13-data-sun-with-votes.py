"""F3, Chapter 13, fig:con-data-sun-with-votes. The mean with votes of all distances to the Sun so far, after each new result."""

from _f3_13 import AU, DOUBT, FIXED, READ
from _f3_13d import RUN

from chb.figlib import BACK, FULL, figure

SHOW = RUN[1:]                                                             # from the third result on; the bar after two results is too long for the page


@figure("f3-13-data-sun-with-votes", size=(FULL, 2.6), kind="graph",
        alt="Thirteen points with bars, the mean with votes after each new result from 1921 to 1961, in millions of miles. Until 1950 the bars are long and most of them "
            "reach the line of the length of today at 92.956. With the result of Millstone Hill in 1958 the mean falls to 92.878, the bar becomes "
            "very short, and it stays far below the line for three results. At the end it is 92.915 with a short bar.")
def data_sun_with_votes(c):
    def y(v):
        return 32.0 * (v - 92.85)

    c.segment((1.3, y(92.86)), (1.3, y(93.0)), width=0.8)
    for k in range(4):
        v = 92.86 + 0.04 * k
        c.segment((1.3, y(v)), (13.2, y(v)), color="light", width=0.4, layer=BACK)
        c.label((1.2, y(v)), f"{v:.2f}", pos="left", size="footnotesize", tick=True)
    c.segment((1.3, y(AU)), (13.2, y(AU)), color=FIXED, width=1.1)
    c.text((13.2, y(AU) + 0.25), "the length of today", pos="left", gap=0, color=FIXED)
    for i, (year, name, mean, u, _) in enumerate(SHOW):
        x = 1.95 + 0.9 * i
        colour = DOUBT if name == "Millstone Hill" else READ
        c.segment((x, y(mean - u)), (x, y(mean + u)), color=colour, width=1.7)
        for e in (mean - u, mean + u):
            c.segment((x - 0.12, y(e)), (x + 0.12, y(e)), color=colour, width=0.9)
        c.point((x, y(mean)), color=colour, r=2.6)
        c.label((x, y(92.858)), str(year), pos="below", size="footnotesize", tick=True)
    c.text((8.4, y(92.895)), "Millstone Hill", pos="left", gap=0, color=DOUBT)
    c.text((1.3, y(93.007)), "mean with votes so far, in million miles", pos="right", gap=0)
