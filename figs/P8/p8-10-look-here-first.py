"""P8, Chapter 10, fig:stl-look-here. One grain among the molecules of water."""

import math
import random

from _p8_10 import MARK, RED, WATER, arrow, crowd, grain, page, tint, words

from chb.figlib import figure


@figure("p8-10-look-here-first", size=(5.3, 2.7), kind="particles",
     alt="A large grey ball in a crowd of small blue balls, the molecules of water. Short arrows of those next to it point at it from all sides. One thick arrow leaves the ball to the upper right: what is left of all hits in this moment.")
def look_here_first(c):
    page(c, 5.3, 2.7)
    rng = random.Random(5)
    X, Y, R = 6.7, 3.4, 1.25
    mol = [q for q in crowd(rng, 330, 0.3, 13.1, 0.3, 6.5, apart=0.38, tries=20000) if math.hypot(q[0] - X, q[1] - Y) > R + 0.17]
    for x, y in mol:
        c.circle((x, y), 0.12, fill=tint(WATER, 0.45), color=WATER, width=0.5)
    grain(c, X, Y, R, light=0.6, width=1.2)
    for x, y in mol:
        s = math.hypot(x - X, y - Y)
        if s < R + 0.55:
            c.path([(X + (x - X) * (R + 0.62) / s, Y + (y - Y) * (R + 0.62) / s), (X + (x - X) * (R + 0.04) / s, Y + (y - Y) * (R + 0.04) / s)], color="ink", width=0.9, arrow="->", layer=MARK)
    arrow(c, (X, Y), (X + 2.3, Y + 1.35), RED, 3.2, layer=MARK)
    c.polygon([(9.15, 4.55), (12.35, 4.55), (12.35, 5.55), (9.15, 5.55)], fill="white", color="muted", width=0.6, layer=MARK)
    words(c, 10.75, 5.05, ["what is left of all", "hits in one moment"])
