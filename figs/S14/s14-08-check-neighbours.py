"""S14, Chapter 8, fig:met-check-neighbours. A turned square pattern and a turned packed pattern, each with a marked ball."""

import math

from _s14_08 import COIN, COPPER, IRON, STRUT, around, ball, page

from chb.figlib import FULL, figure

D = 1.0


@figure("s14-08-check-neighbours", size=(FULL, 2.35), kind="crystal",
        alt="Two patterns of equal balls, each with one marked ball in the middle. On the left the balls stand in rows at right angles, turned by 45 degrees. On the right each ball "
            "lies in the hollows between others.")
def check_neighbours(c):
    page(c, FULL, 2.35)
    s = D / math.sqrt(2)
    for x, places, words in ((3.4, [(3.4 + s * (i - j), 3.35 + s * (i + j)) for i in range(-2, 3) for j in range(-2, 3) if abs(i) + abs(j) < 4 and abs(i + j) < 3], "left"),
                             (10.0, around(10.0, 3.35, D, 2, 30), "right")):
        for p in places:
            ball(c, p, D / 2, COPPER if math.dist(p, (x, 3.35)) < 1e-6 else IRON if x < 5 else COIN)
        c.text((x, 0.4), STRUT + words)
