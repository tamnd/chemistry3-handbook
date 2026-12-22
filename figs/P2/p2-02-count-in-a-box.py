"""P2, Chapter 2, fig:sol-count-in-a-box. The same amount in one litre and in two, and a net of a fixed size."""

import random

from _p2_02 import MARK, SUGAR, view_box

from chb.figlib import FULL, figure

N, R = 12, 0.27
NET = (0.9, 0.9, 4.0, 4.0)      # the net in both boxes; its area is one half of the left box


def spread(x1, y1, inside, seed):
    """N places in the box (0, 0, x1, y1), exactly `inside` of them in the net and none on its edge."""
    rnd = random.Random(seed)
    out = []
    while len(out) < N:
        p = (rnd.uniform(0.5, x1 - 0.5), rnd.uniform(0.5, y1 - 0.5))
        x0, y0, xa, ya = NET
        deep = min(p[0] - x0, xa - p[0], p[1] - y0, ya - p[1])
        if abs(deep) < 0.36 or any((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 < 0.62 for q in out):
            continue
        held = sum(NET[0] < q[0] < NET[2] and NET[1] < q[1] < NET[3] for q in out)
        if deep > 0 and held == inside or deep < 0 and len(out) - held == N - inside:
            continue
        out.append(p)
    return out


@figure("p2-02-count-in-a-box", size=(FULL, 2.2), kind="particles",
        alt="Two boxes with twelve molecules each. The right box is twice as large. A dashed square of the same size "
            "in each box holds six molecules at the left and three at the right.")
def count_in_a_box(c):
    side = (2 * (NET[2] - NET[0]) * (NET[3] - NET[1])) ** 0.5      # the left box: twice the area of the net
    for x, wide, inside, words in ((0, side, 6, "1 L"), (side + 2.4, 2 * side, 3, "2 L")):
        view_box(c, x, 0, x + wide, side)
        c.path([(x + NET[0], NET[1]), (x + NET[2], NET[1]), (x + NET[2], NET[3]), (x + NET[0], NET[3])], closed=True,
               color=MARK, width=1.1, dash="dashed")
        for p in spread(wide, side, inside, 5):
            c.circle((x + p[0], p[1]), R, color="ink", width=0.5, fill=SUGAR)
        c.text((x + wide / 2, -0.55), f"12 molecules in {words}, {inside} in the net")
