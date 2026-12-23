"""S14, Chapter 6, fig:shp-net-of-a-tetrahedron. A triangle of paper that folds to a tetrahedron, in three steps."""

import itertools
import math

import numpy as np
from _s14 import SHARED, page

from chb.figlib import FULL, figure, models, tint

S3 = math.sqrt(3)
BASE = np.array([(math.sin(a), 0, math.cos(a)) for a in np.radians([0, 120, 240])]) / S3       # an equal triangle with edge 1
CLOSED = 180 - math.degrees(math.acos(1 / 3))


def net(fold):
    """The tips of the three outer triangles, after each of them has turned by `fold` degrees about its edge."""
    tips = []
    for i, j in ((0, 1), (1, 2), (2, 0)):
        m = (BASE[i] + BASE[j]) / 2
        out = m / np.linalg.norm(m)
        a = math.radians(fold)
        tips.append(m + S3 / 2 * (math.cos(a) * out + math.sin(a) * np.array([0, 1.0, 0])))
    return tips


assert np.ptp(np.array(net(CLOSED)), axis=0).max() < 1e-9                    # the three tips meet
assert all(abs(np.linalg.norm(net(CLOSED)[0] - b) - 1) < 1e-9 for b in BASE)


@figure("s14-06-net-of-a-tetrahedron", size=(FULL, 1.75), kind="molecule-3d",
        alt="Three steps. A flat triangle of paper with three dashed folds that join the middles of its sides. The three outer triangles "
            "half raised. A closed tetrahedron, in which the three tips meet at the top.")
def fold(c):
    page(c, FULL, 1.75)
    for x, a, words, tilt in ((2.3, 0.0, "flat", 48.0), (7.0, 62.0, "folding", 34.0), (11.3, CLOSED, "closed: the tips meet", 22.0)):
        view = {"turn": 20.0, "tilt": tilt, "at": (x, 2.25 if a < 1 else 1.55), "scale": 1.9, "flat": True}
        tips = net(a)
        faces = [(list(BASE), 0.72)] + [([BASE[i], BASE[j], t], k) for (i, j), t, k in zip(((0, 1), (1, 2), (2, 0)), tips, (0.85, 0.78, 0.9), strict=True)]
        faces.sort(key=lambda f: float(np.mean([models._place(p, **view)[1] for p in f[0]])))
        for pts, k in faces:
            q = [models._place(p, **view)[0] for p in pts]
            c.path(q, closed=True, fill=tint(SHARED, k), color=None, opacity=0.9)
            for m, n in itertools.pairwise([*range(3), 0]):
                fold_ = all(any(pts[w] is b or np.array_equal(pts[w], b) for b in BASE) for w in (m, n))
                c.segment(q[m], q[n], color=SHARED, width=1.4, dash="dashed" if fold_ and a < 100 else "solid")
        c.text((x, 0.3), words, size="small")
    for x in (4.65, 9.15):
        c.arrow((x - 0.3, 2.2), (x + 0.3, 2.2), width=1.4)
