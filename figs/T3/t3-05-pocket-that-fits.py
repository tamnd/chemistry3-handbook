"""T3, Chapter 5, fig:cbr-pocket. A molecule in a pocket, and its mirror form that meets the wall."""

import math

from _t3 import MASS, ROUND, cross, hook, page, says, tint, words

from chb.figlib import figure


@figure("t3-05-pocket-that-fits", size=(5.3, 2.5), kind="drawing",
     alt="Two pockets of the same shape in a violet body, each with a deep corner on the left and a flat one on the right. On the left a molecule with a round knob on its left arm and a square one on its right arm lies in the pocket and fits. On the right its mirror form has the knobs exchanged, and it stands above the pocket.")
def pocket(c):
    page(c, 5.3, 2.5)

    def body(x):
        c.polygon([(x - 2.7, 0.9), (x + 2.7, 0.9), (x + 2.7, 3.3), (x + 1.55, 3.3), (x + 1.55, 2.35), (x + 0.75, 2.35), (x + 0.75, 2.9), (x - 0.65, 2.9)]
                  + [(x - 1.15 + 0.5 * math.cos(a), 2.05 + 0.5 * math.sin(a)) for a in [math.radians(20 - 220 * i / 24) for i in range(25)]] + [(x - 1.65, 3.3), (x - 2.7, 3.3)],
                  fill=tint(ROUND, 0.8), color=ROUND, width=1.3)

    def guest(x, y, s):
        c.path([(x - s * 1.15, y - 0.95), (x - s * 0.95, y + 0.25), (x + s * 1.15, y + 0.25), (x + s * 1.15, y - 0.35)], color=MASS, width=3.0)
        c.circle((x - s * 1.15, y - 0.95), 0.4, fill=tint(MASS, 0.4), color=MASS, width=1.2)
        q = x + s * 1.15
        c.polygon([(q - 0.32, y - 0.6), (q + 0.32, y - 0.6), (q + 0.32, y + 0.0), (q - 0.32, y + 0.0)], fill=tint(MASS, 0.4), color=MASS, width=1.2)

    body(3.4)
    guest(3.4, 3.0, 1)
    body(10.1)
    guest(10.1, 4.35, -1)
    hook(c, 3.4, 5.5, 0.25)
    cross(c, 12.9, 4.3, 0.2)
    words(c, 3.4, 0.45, "it touches every wall")
    words(c, 10.1, 0.45, "the mirror form meets the wall")
    says(c, 13.2, 5.85, "invented shape")
