"""E1, Chapter 2, fig:hai-perm. A perm in three steps, without any substance: bridges open, the chains slide, new bridges close."""

import math

from _e1 import page
from _e1_02 import HAIR, INSIDE, STRUT, bridge, tint

from chb.figlib import FILL, FULL, figure

GAP, LONG = 0.95, 3.0


@figure("e1-02-perm-in-words", size=(FULL, 2.0), kind="drawing",
        alt="Three pictures of two chains. First: straight chains with four sulfur bridges, two of them open. Second: the chains lie round a roller, one of them has "
            "slid, and the two bridges are open. Third: the chains are bent, and the two bridges are closed with new partners.")
def perm(c):
    page(c, FULL, 2.0)
    for k, (words, more) in enumerate((("some bridges open", ""), ("the chains slide", ""), ("new bridges close", ""))):
        x, bend = 2.25 + 4.5 * k, (0, 90, 90)[k]
        slide = 0 if k == 0 else 0.1
        if bend:
            r = LONG / math.radians(bend)
            y = 4.2

            def spot(t, d, r=r, x=x, y=y, bend=bend):
                a = math.radians(bend) * (t - 0.5)
                return (x + (r + d) * math.sin(a), y - r + (r + d) * math.cos(a))
        else:
            def spot(t, d, x=x):
                return (x + LONG * (t - 0.5), 3.3 + d)
        if k == 1:
            q = spot(0.5, -GAP / 2 - 0.2)
            a = r - GAP / 2 - 0.2
            c.path([(x + a * math.sin(math.radians(u)), q[1] - a + a * math.cos(math.radians(u))) for u in range(-68, 69, 4)], closed=True, color="#6B7280", width=0.8, fill=tint("#6B7280", 0.75), layer=FILL)
            c.text((x, 2.45), STRUT + "roller", color="mutedtext")
        for d in (GAP / 2, -GAP / 2):
            pts = [spot(j / 30, d) for j in range(31)]
            c.path(pts, color=HAIR, width=6.5)
            c.path(pts, color=INSIDE, width=4.5)
        for j, t in enumerate((0.14, 0.38, 0.62, 0.86)):
            low, high = spot(t, -GAP / 2 + 0.1), spot(t if j in (0, 3) or k == 2 else t + slide, GAP / 2 - 0.1)
            if j in (0, 3) or k == 2:
                bridge(c, low, high, r=0.12)
            else:
                for u, d in ((t, -1), (t + slide, 1)):
                    c.segment(spot(u, d * (GAP / 2 - 0.08)), spot(u, d * 0.27), color="ink", width=0.9)
                    c.circle(spot(u, d * 0.2), 0.12, color="ink", width=0.5, fill="#FACC15")
        c.text((x, 0.85), STRUT + f"{k + 1}. {words}")
        if k < 2:
            c.arrow((x + 1.95, 3.0), (x + 2.55, 3.0), color="ink", width=1.4)
        assert more == ""
