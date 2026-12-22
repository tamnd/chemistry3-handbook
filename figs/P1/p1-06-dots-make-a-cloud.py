"""P1, Chapter 6, fig:orb-dots-make-a-cloud. The place of the electron in 1, 10, 100 and 10,000 hydrogen atoms, all with the
nucleus at the same point, seen from the front. One run by chance, stopped four times."""

import math

from _p1_06 import A0, page, speckle
from _p1_06c import WALL, inside, one_s

from chb.figlib import BACK, FULL, figure

RUN = one_s(10000)
start = next(i for i, p in enumerate(RUN) if 45 < math.hypot(p[0], p[1]) < 60)       # a first dot that is easy to see
RUN = RUN[start:] + RUN[:start]
for k in (1, 2):
    share = sum(math.dist(p, (0, 0, 0)) < k * A0 for p in RUN) / len(RUN)
    assert abs(share - inside(k * A0)) < 0.01, share


@figure("p1-06-dots-make-a-cloud", size=(FULL, 1.75), kind="graph",
        alt="Four square frames with a small mark for the nucleus in the middle. The first frame has one dot, the second has "
            "ten, the third a hundred, and no line can be drawn through them. The fourth has 10,000 dots, which make a round "
            "cloud that is thick in the middle and gets thinner outward without an edge.")
def dots_make_a_cloud(c):
    w, gap, half = 3.1, 0.3, 230.0
    page(c, 4 * w + 3 * gap + 0.1, 3.8)
    s = w / (2 * half)
    for k, n in enumerate((1, 10, 100, 10000)):
        x0 = 0.05 + k * (w + gap)
        o = (x0 + w / 2, 2.15)
        c.polygon([(x0, 0.6), (x0 + w, 0.6), (x0 + w, 3.7), (x0, 3.7)], color="muted", width=0.5, fill="#F8FAFC", layer=BACK)
        seen = [(o[0] + s * x, o[1] + s * y) for x, y, _ in RUN[:n] if max(abs(x), abs(y)) < half - 3]
        speckle(c, seen, size=(2.6, 2.0, 1.4, 0.55)[k])
        c.circle(o, 0.045, color=None, fill=WALL, layer=3)
        c.text((o[0], 0.25), "1 dot" if n == 1 else f"{n:,} dots", pos="center", gap=0)
