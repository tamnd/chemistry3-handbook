"""F7, Chapter 4, fig:mtb-dancers. Four dancers from above, and the two figures ring and cross."""

import math

from _f7 import page
from _f7_01 import DARK, PAPER, polar

from chb.figlib import FULL, figure

WHERE = (45, 135, 225, 315)
RING, CROSS = (1, 2, 3, 0), (2, 1, 0, 3)


@figure("f7-04-problem-dancers", size=(FULL, 2.1), kind="drawing",
        alt="Three squares from above with the places 1 at the upper right, 2 at the upper left, 3 at the lower left and 4 at the lower right. At the start the dancers A, B, C and D stand on 1, 2, 3 and 4. In ring four arrows lead from each place to the next against the clock. In cross an arrow with two heads joins the places 1 and 3.")
def dance(c):
    page(c, FULL, 2.1)
    for k, name in enumerate(("start", "ring", "cross")):
        at = (2.2 + 4.55 * k, 3.0)
        spots = [polar(1.45, a, at) for a in WHERE]
        c.path(spots, closed=True, color="light", width=0.8)
        for j, p in enumerate(spots):
            c.circle(p, 0.32, color=DARK, fill=PAPER, width=1.1)
            c.text(p, "ABCD"[j] if k == 0 else str(j + 1), size="small", tick=True)
            if k == 0:
                c.text(polar(2.0, WHERE[j], at), str(j + 1), size="small", color="mutedtext", tick=True)
        go = {"ring": RING, "cross": CROSS}.get(name)
        for a, b in enumerate(go or ()):
            if a == b or (name == "cross" and a > b):
                continue
            (x, y), (u, v) = spots[a], spots[b]
            long = math.dist(spots[a], spots[b])
            cut = [0.42 * (u - x) / long, 0.42 * (v - y) / long]
            c.arrow((x + cut[0], y + cut[1]), (u - cut[0], v - cut[1]), color="ink", width=1.5, both=name == "cross")
        c.text((at[0], 0.6), name, tick=True)
