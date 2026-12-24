"""F5, Chapter 10: thirty copies with a clock each. The first ring is all that counts."""

import math

from _f5_10 import CHOSEN, FINE, LOST, STRUT, page, says

from chb.figlib import FULL, figure


@figure("f5-10-who-goes-next", size=(FULL, 2.2), kind="story",
        alt="Thirty alarm clocks in three rows of ten. One of them, in the second row, rings: it is drawn in another colour with short strokes "
            "around it. Beside the clocks stand two lines: before the first ring there are 30 copies, after it there are 29.")
def clocks(c):
    page(c, FULL, 2.2)
    for j in range(30):
        x, y, rings = 0.55 + 0.93 * (j % 10), 4.75 - 1.45 * (j // 10), j == 16
        color = LOST if rings else CHOSEN
        c.circle((x, y), 0.33, n=48, color=color, width=2.0 if rings else 1.1, fill="white")
        for s in (-1, 1):
            c.segment((x + s * 0.2, y - 0.28), (x + s * 0.27, y - 0.42), color=color, width=1.1)
            c.circle((x + s * 0.2, y + 0.36), 0.07, n=16, color=color, width=0.8, fill=color)
        c.path([(x, y + 0.22), (x, y), (x + 0.14, y - 0.06)], color=color, width=0.9)
        if rings:
            for w in (20, 50, 130, 160, 200, 340):
                a, b = math.cos(math.radians(w)), math.sin(math.radians(w))
                c.segment((x + 0.44 * a, y + 0.46 * b), (x + 0.57 * a, y + 0.62 * b), color=LOST, width=1.3)
    says(c, 9.95, 4.75, ["before it: 30 copies"])
    c.arrow((10.2, 4.3), (10.2, 2.35), color=LOST, width=1.5)
    says(c, 10.4, 3.55, ["the first ring,", "after about", "half a minute"], color=LOST)
    says(c, 9.95, 1.85, ["after it: 29 copies"])
    c.text((4.75, 0.45), STRUT + "Which one it is, we do not ask.", size=FINE)
