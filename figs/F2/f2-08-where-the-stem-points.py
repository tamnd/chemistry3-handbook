"""F2, Chapter 8, fig:dis-where-the-stem-points. The gas and the drops leave along the stem: into the hood, or into a face."""

import math

from _f2_03 import person
from _f2_08 import GOOD, PUSH, STEEL
from _f2_08_funnel import OIL, WET, funnel

from chb.figlib import FULL, figure

BOTH = [(60, WET), (45, OIL)]


class Mirror:
    """A canvas that is turned round at the line x = m."""

    def __init__(self, c, m):
        self.c, self.m = c, m

    def __getattr__(self, name):
        f = getattr(self.c, name)

        def g(pts, *a, **k):
            if name == "circle":
                return f((2 * self.m - pts[0], pts[1]), *a, **k)
            if name == "segment":
                return f((2 * self.m - pts[0], pts[1]), (2 * self.m - a[0][0], a[0][1]), *a[1:], **k)
            return f([(2 * self.m - x, y) for x, y in pts], *a, **k)
        return g


@figure("f2-08-where-the-stem-points", size=(FULL, 2.3), panels=2, kind="apparatus",
        alt="Twice a person with goggles, gloves and a coat holds a separating funnel turned over, with the tap open. On the left the stem points up at the back wall of the hood, and the gas goes there. "
            "On the right the stem points at the face of a neighbour.")
def stem(*cs):
    for k, c in enumerate(cs):
        c.view(-32, 74, -30, 46)
        c.caption = ("into the hood", "at a neighbour")[k]
        person(c, (-12, 0), 20, reach=(1.5, 0.36))
        if k == 0:
            c.path([(4, 45), (62, 45), (62, -28), (0, -28)], width=1.3)
            c.path([(4, 45), (4, 17)], color="#3B78A8", width=2.6)
            c.path([(56, -22), (56, 36), (47, 45)], color=STEEL, width=2.2)
        else:
            person(Mirror(c, 27), (-9, 0), 20)
        s = funnel(c, (25, 2), BOTH, turn=118 if k == 0 else 112, tap=True, stem=7.0)
        a = s.P(0, -7.5)
        for d in (-7, 0, 7):
            t = math.atan2(s.P(0, -8)[1] - s.P(0, 0)[1], s.P(0, -8)[0] - s.P(0, 0)[0]) + math.radians(d)
            r = 12 if k == 0 else 9
            c.arrow(a, (a[0] + r * math.cos(t), a[1] + r * math.sin(t)), color=GOOD if k == 0 else PUSH, width=1.1)
