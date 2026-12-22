"""F3, Chapter 10, fig:odd-three-views. One outlier in three views: a cause, the crowd, and two means."""

import math

from _f3_10 import FAR, FLOUR, HEAP, ONE_OUT, READ, columns, mean, near, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


def flask(c, x, y, k, fill, label, colour):
    c.path([(x - 0.22 * k, y + 2.5 * k), (x - 0.22 * k, y + 1.55 * k), (x - k, y), (x + k, y), (x + 0.22 * k, y + 1.55 * k),
            (x + 0.22 * k, y + 2.5 * k)], width=0.9)
    c.polygon([(x - 0.93 * k, y + 0.05), (x + 0.93 * k, y + 0.05), (x + 0.6 * k, y + 0.72 * k), (x - 0.6 * k, y + 0.72 * k)], fill=fill,
              color=fill, width=0.2)
    c.rounded_rect(x - 0.62 * k, y + 0.78 * k, x + 0.62 * k, y + 1.42 * k, 0.05, width=0.6, fill="white")
    c.text((x, y + 1.1 * k), label, pos="center", size="footnotesize", color=colour)


@figure("f3-10-three-views-outlier", size=(FULL, 2.3), panels=3, cols=3, kind="three-views",
        alt="Three pictures. What could have happened: three flasks with the label flour, and the last one holds a liquid of another "
            "colour. What the crowd does: 22 dots in a heap near 3, one dot near 5 and one near 29, on an axis with steps of a "
            "factor of 2. What the symbols say: the mean with the far value is 4.28 and without it 3.21, both marked on a line.")
def three_views_outlier(cs):
    see, crowd, says = ch.three_views(*cs)
    see.caption, crowd.caption = "what could have happened", "what the crowd does"
    see.segment((0.2, 3.0), (9.8, 3.0), width=0.8)
    for x, fill in ((1.85, tint(READ, 0.6)), (5.0, tint(READ, 0.6)), (8.15, tint(FAR, 0.5))):
        flask(see, x, 3.0, 1.42, fill, "flour", "ink")

    def x(v):
        return 0.7 + 8.4 * math.log2(v / 2) / 4

    crowd.segment((0.3, 3.0), (9.8, 3.0), width=0.5)
    for t in (2, 4, 8, 16, 32):
        crowd.tick((x(t), 3.0))
        crowd.label((x(t), 3.0), str(t), pos="below", size="footnotesize", tick=True)
    for v, k in columns([math.log2(v) for v in FLOUR], 0.16):
        crowd.point((x(2 ** v), 3.28 + 0.36 * k), color=READ if 2 ** v < 5 else FAR, r=1.7)
    crowd.text((5.0, 1.15), "µg in 1 g", pos="center")

    a, b = mean(FLOUR), mean(ONE_OUT)
    assert near(a, 4.28, 2) and near(b, 3.21, 2) and len(HEAP) == 22
    says.text((5.0, 7.7), "mean of all 24", pos="center", color=FAR)
    says.label((5.0, 6.9), "\\bar{x} = 4.28", pos="center", color=FAR)
    says.text((5.0, 5.5), "mean of the other 23", pos="center", color=READ)
    says.label((5.0, 4.7), "\\bar{x} = 3.21", pos="center", color=READ)

    def z(v):
        return 0.6 + 8.8 * (v - 2) / 3

    says.segment((0.3, 2.6), (9.7, 2.6), width=0.5)
    for t in (2, 3, 4, 5):
        says.tick((z(t), 2.6))
        says.label((z(t), 2.6), str(t), pos="below", size="footnotesize", tick=True)
    says.arrow((z(b) + 0.25, 3.0), (z(a) - 0.25, 3.0), color="muted", width=0.8)
    says.point((z(b), 2.6), color=READ, r=2.6)
    says.point((z(a), 2.6), color=FAR, r=2.6)
