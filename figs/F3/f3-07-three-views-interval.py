"""F3, Chapter 7, fig:rep-three-views-interval. Rayleigh's mean in three views: the globe, the crowd of means, the symbols."""

import math

from _f3_07 import FOUR, MEAN, RANGE, READ, T95, M, U, bell, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

LOW, HIGH = M - T95[3] * U, M + T95[3] * U
assert f"{LOW:.4f}" == "2.2972" and f"{HIGH:.4f}" == "2.3030"


@figure("f3-07-three-views-interval", size=(FULL, 2.5), panels=3, cols=3, kind="three-views",
        alt="Three pictures of one result. What you see: a globe with gas and a dummy globe on the two sides of a balance, and the four masses under them. What the "
            "crowd does: a heap of 100 dots, the means of sets of four, with one dot marked. What the symbols say: the mean 2.3001 grams, "
            "the factor 3.18, and a bar from 2.2972 to 2.3030 grams.")
def three_views_interval(cs):
    see, crowd, says = ch.three_views(*cs)
    crowd.caption = "what the crowd does"
    see.segment((5, 2.9), (5, 8.7), width=1.6)
    see.segment((3.6, 2.9), (6.4, 2.9), width=1.6)
    see.segment((2.2, 8.5), (7.8, 8.5), width=1.6)
    for x0, fill in ((2.4, tint("accent", 0.8)), (7.6, "white")):
        see.segment((x0, 8.5), (x0, 7.6), width=0.6)
        see.polygon([(x0 - 0.18, 7.0), (x0 + 0.18, 7.0), (x0 + 0.18, 7.6), (x0 - 0.18, 7.6)], fill="white", width=0.7)
        see.circle((x0, 5.5), 1.55, color="ink", width=0.9, fill=fill)
    see.text((2.4, 5.5), "gas", pos="center", size="footnotesize")
    see.text((7.6, 5.5), "dummy", pos="center", size="footnotesize")
    for i, x in enumerate(FOUR):
        see.label((2.9 + 4.2 * (i % 2), 1.75 - 0.95 * (i // 2)), f"{x:.5f}", pos="center", size="footnotesize", color=READ)

    # A heap with the shape of the bell: 100 dots, put into columns by the areas of the curve.
    def x(z):
        return 5 + 1.45 * z

    crowd.segment((0.3, 1.5), (9.7, 1.5), width=0.5)
    total = 0
    for k in range(-6, 7):
        z = k * 0.45
        n = round(100 * 0.45 * bell(z))
        total += n
        for j in range(n):
            one = k == 1 and j == n - 1
            crowd.point((x(z), 1.8 + 0.36 * j), color=MEAN if one else READ, r=2.1 if one else 1.3)
    assert 97 <= total <= 103
    crowd.label((x(0), 1.5), r"\mu", pos="below", tick=True)
    crowd.segment((x(0), 1.3), (x(0), 1.5), width=0.8)

    says.label((5.0, 7.8), r"\bar{x} = 2.3001\ \mathrm{g}", pos="center", color=MEAN)
    says.label((5.0, 6.5), r"u = 0.0009\ \mathrm{g}", pos="center")
    says.label((5.0, 5.2), r"t_{95} = 3.18", pos="center", color=RANGE)

    def y(v):
        return 5.0 + 1150 * (v - M)

    says.segment((y(LOW), 2.9), (y(HIGH), 2.9), color=RANGE, width=2.6)
    for v in (LOW, HIGH):
        says.segment((y(v), 2.55), (y(v), 3.25), color=RANGE, width=1.2)
        says.label((y(v), 2.5), f"{v:.4f}", pos="below", size="footnotesize", color=RANGE)
    says.point((5.0, 2.9), color=MEAN, r=2.6)
    assert math.isclose(y(M), 5)
