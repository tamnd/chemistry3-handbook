"""P8, Chapter 11, fig:dlv-pull-of-pairs. Each piece of one ball pulls each piece of the other"""

import math

from _p8_11 import BACK, BLUE, FILL, GRAIN, grains, page, tint, words

from chb.figlib import figure


@figure("p8-11-pull-of-pairs", size=(5.3, 2.0), kind="drawing",
     alt="Two balls, each filled with seven small pieces. Thin lines join each piece of the left ball with each piece of the right ball, forty-nine lines in all. The line between the two nearest pieces is thick.")
def pull_of_pairs(c):
    page(c, 5.3, 2.0)
    P = [(0, 0)] + [(1.15 * math.cos(math.pi * k / 3), 1.15 * math.sin(math.pi * k / 3)) for k in range(6)]
    L, Q = [(3.4 + a, 2.5 + b) for a, b in P], [(9.3 + a, 2.5 + b) for a, b in P]
    for x in (3.4, 9.3):
        c.circle((x, 2.5), 1.75, fill=tint(GRAIN, 0.82), color=GRAIN, width=1.2, layer=BACK)
    for u in L:
        for v in Q:
            near = math.dist(u, v) < 3.7
            c.segment(u, v, color=BLUE if near else tint(BLUE, 0.55), width=2.4 if near else 0.6, layer=FILL)
    grains(c, L + Q, 0.2, GRAIN, 0.2)
    words(c, 6.35, 4.75, "$7 \\times 7 = 49$")
    words(c, 6.35, 0.35, "one near pair, and forty-eight farther ones", size="small", colour="mutedtext")
