"""F3, Chapter 10, fig:odd-problem-pond. A pond in eleven equal parts, with the lead that was found in each."""

import math

from _f3_10 import FAR, READ, mean, median, near, tint

from chb.figlib import WIDE, figure

LEAD = (2.4, 3.1, 2.8, 3.6, 2.2, 2.9, 3.3, 2.6, 3.0, 2.7, 60)
HERE = ((0.8, 0.2), (2.4, 1.2), (2.5, -0.7), (4.2, 1.75), (4.2, 0.2), (4.2, -1.35), (6.0, 1.4), (6.0, -0.2), (7.6, 0.8), (7.4, -0.95), (6.0, -1.75))


def shore(a):
    r = 1 + 0.05 * math.sin(3 * a + 0.6) + 0.03 * math.cos(5 * a)
    return 4.2 + 4.6 * r * math.cos(a), 2.7 * r * math.sin(a)


@figure("f3-10-problem-pond", size=(WIDE, 2.5), kind="map",
        alt="A pond from above with eleven sampling spots spread over it. Ten spots have between 2.2 and 3.6 micrograms of lead in a litre. One "
            "spot, near the shore at the lower right, where a pipe ends, has 60.")
def pond(c):
    assert near(sum(LEAD), 88.6, 6) and near(median(LEAD), 2.9, 6) and near(mean(LEAD), 8.05, 2) and len(LEAD) == len(HERE)
    c.polygon([shore(2 * math.pi * k / 120) for k in range(120)], fill=tint(READ, 0.82), color=READ, width=1.0)
    for v, (x, y) in zip(LEAD, HERE, strict=True):
        colour = FAR if v > 10 else READ
        c.point((x, y), color=colour, r=2.8)
        c.label((x, y), f"{v:g}" if v > 10 else f"{v:.1f}", pos="above", color=FAR if v > 10 else "ink", gap=4)
    c.segment((9.2, -2.75), (6.75, -2.15), color="muted", width=3.2)
    c.text((9.3, -2.75), "pipe", pos="right", gap=2)
