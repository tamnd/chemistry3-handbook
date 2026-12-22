"""F3, Chapter 11, fig:man-three-views. A trial in three views: one powder, three crowds, two squares."""

import random

from _f3_11 import BOTH, IN, OUT, bottle, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("f3-11-three-views-trial", size=(FULL, 2.3), panels=3, cols=3, kind="three-views",
        alt="Three pictures. What you can see: a heap of powder at the top and three bottles filled from it. What the crowd does: three heaps of "
            "dots side by side, each with its own middle, and the middles are far from each other. What the symbols say: the square of "
            "s R is the square of s L plus the square of s r.")
def three_views_trial(cs):
    see, crowd, says = ch.three_views(*cs)
    see.caption, crowd.caption = "one powder, many bottles", "each laboratory has its crowd"
    powder = tint("ink", 0.72)
    see.path([(2.6, 6.2), (3.9, 7.6), (5.0, 8.1), (6.1, 7.6), (7.4, 6.2)], closed=True, width=0.8, fill=powder)
    for x in (1.7, 5.0, 8.3):
        see.arrow((5.0 + 0.45 * (x - 5.0), 5.9), (5.0 + 0.85 * (x - 5.0), 4.9), color="muted", width=0.8)
        bottle(see, x, 1.2, 1.9, 3.4, powder)

    draw = random.Random(4)
    for middle, x in ((3.2, 2.2), (6.9, 5.2), (4.9, 8.2)):
        rows = [middle + 0.62 * draw.gauss(0, 1) for _ in range(20)]
        seen = {}
        for r in sorted(rows):
            k = round(r / 0.42)
            n = seen[k] = seen.get(k, 0) + 1
            crowd.point((x + 0.34 * (n // 2) * (1 if n % 2 else -1), 0.42 * k), color=IN, r=1.4)
        crowd.segment((x - 1.35, middle), (x + 1.35, middle), color=OUT, width=1.1)
    crowd.arrow((0.55, 1.2), (0.55, 8.6), color="muted", width=0.7)
    crowd.text((0.6, 9.2), "result", pos="right", gap=0, size="footnotesize", color="muted")

    says.label((5.0, 7.6), r"s_\mathrm{R}^2 = s_\mathrm{L}^2 + s_\mathrm{r}^2", pos="center")
    says.text((5.0, 5.4), "L: between", pos="center", color=OUT, size="footnotesize")
    says.text((5.0, 3.8), "r: inside", pos="center", color=IN, size="footnotesize")
    says.text((5.0, 2.2), "R: both", pos="center", color=BOTH, size="footnotesize")
