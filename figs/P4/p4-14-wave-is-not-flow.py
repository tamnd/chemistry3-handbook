"""P4, Chapter 14, fig:osc-wave. The pattern runs through the liquid, and each particle stays where it is."""

import random

from _p4_14 import BACK, BRAKE, FULL, GREY, HIDDEN, card, page

from chb.figlib import figure

_r = random.Random(4)
SPOTS = []
while len(SPOTS) < 62:
    p = (_r.uniform(0.25, 11.0), _r.uniform(0.2, 1.3))
    if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 0.1 for q in SPOTS):
        SPOTS.append(p)
MARKED = min(SPOTS, key=lambda p: abs(p[0] - 5.2) + abs(p[1] - 0.75))


@figure("p4-14-wave-is-not-flow", size=(FULL, 2.6), kind="particles",
        alt="Three strips of the same liquid at three times, with the particles at the same places in each strip. A narrow band of coloured particles "
            "stands at the left in the first strip, in the middle in the second and at the right in the third. One particle with a ring round it has "
            "the same place in all three strips and is coloured only in the second.")
def wave(c):
    page(c, FULL, 2.6)
    for i, (at, words) in enumerate(((2.0, "now"), (5.2, "later"), (8.4, "later still"))):
        y = 4.55 - 2.05 * i
        card(c, 2.0, y, 13.3, y + 1.55, "muted")
        c.text((0.1, y + 0.78), words, pos="right", gap=0)
        for x, v in SPOTS:
            on = abs(x - at) < 0.75
            c.circle((2.0 + x, y + v), 0.12, n=24, width=0.6, color=HIDDEN if on else GREY, fill=HIDDEN if on else "white")
        c.circle((2.0 + MARKED[0], y + MARKED[1]), 0.22, n=40, width=1.4, color=BRAKE)
    for i, x in enumerate((4.9, 8.1)):
        c.path([(x - 0.3, 4.35 - 2.05 * i), (x + 1.6, 4.35 - 2.05 * i)], color=BACK, width=1.4, arrow="->")
