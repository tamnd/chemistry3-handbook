"""P4, Chapter 3, fig:hon-three-views. The bulb, the molecules, and the curve with its gaps."""

import random

from _p4_03 import C26, FORMED, FORWARD, FULL, HIDDEN, T26, USED, card, dots, frame, left, page, tint

from chb.figlib import figure

SIDE = 4.35


@figure("p4-03-three-views-one-table", size=(FULL, 2.1), kind="story",
        alt="Three pictures. First: a glass bulb with a brown gas in warm water, joined to a gauge with a needle. Second: two circles with "
            "molecules, many blue ones at first and few later. Third: points on a curve that falls, with short gaps between points and curve and the "
            "law c equals c zero times e to the minus k t.")
def views(c):
    page(c, FULL, 2.1)
    for i, name in enumerate(("what you see", "what is there", "what you write")):
        x = 0.05 + i * 4.52
        card(c, x, 0.1, x + SIDE, 5.2)
        c.text((x + SIDE / 2, 4.85), name, pos="center", color="muted")
    # the bulb in the bath, and the gauge
    c.path([(0.35, 2.6), (0.35, 0.45), (2.65, 0.45), (2.65, 2.6)], closed=True, color=None, fill=tint("#2F6DB5", 0.82))
    c.path([(0.35, 2.9), (0.35, 0.45), (2.65, 0.45), (2.65, 2.9)], width=1.0)
    c.path([(1.42, 2.2), (1.42, 3.45), (3.45, 3.45), (3.45, 3.3)], width=1.0)
    c.path([(1.58, 2.2), (1.58, 3.3), (3.3, 3.3)], width=1.0)
    c.circle((1.5, 1.65), 0.78, width=1.0, fill=tint(FORMED, 0.55))
    c.circle((3.45, 2.65), 0.68, width=1.0, fill="white")
    c.arrow((3.45, 2.65), (3.75, 3.05), width=1.1, color=FORMED)
    c.text((1.5, 0.65), "55 °C", pos="center")
    # the molecules, early and late
    rnd = random.Random(4)
    for x, y, blue, word in ((5.75, 3.35, 14, "early"), (7.75, 1.85, 4, "late")):
        c.circle((x, y), 0.95, width=0.9)
        put = []
        while len(put) < 14:
            p = (rnd.uniform(-0.75, 0.75), rnd.uniform(-0.75, 0.75))
            if p[0] ** 2 + p[1] ** 2 < 0.6 and all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 0.07 for q in put):
                put.append(p)
        for j, (u, v) in enumerate(put[:blue]):
            c.circle((x + u, y + v), 0.09, n=24, width=0.5, color=USED, fill=tint(USED, 0.4))
        c.text((x, y - 1.25), word, pos="center")
    c.arrow((6.65, 2.75), (7.0, 2.45), width=1.2, color=FORWARD)
    # the curve and its gaps
    f = frame(c, (0, 40), (0, 340), (9.75, 1.0, 13.0, 3.9))
    f.axes("t", "c", xticks=(), yticks=(), grid=False, over=0.12)
    f.curve(lambda t: 1.0 * left(t, 339.8, 0.0914), 0, 39, color=HIDDEN)
    pick = (0, 3, 6, 8, 10, 12, 14, 15)
    dots(c, f, T26[list(pick)], C26[list(pick)], r=1.8)
    c.label((11.9, 3.0), "c = c_0\\,\\mathrm{e}^{-kt}", pos="center", color=HIDDEN)
