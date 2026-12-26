"""O2, Chapter 9, fig:bnz-clouds. Six p orbitals on a flat ring, and the cloud above and below. The moving figure has the same name.

The clouds are a sketch: each orbital is a round body above the ring and one below it, and it is drawn at some places along the ring to make it wide.
"""

import math

import numpy as np
from _o2_09 import MINUS, PLUS, egg, page, seen, words

from chb.figlib import FULL, figure, tint

H = 2.75
TURN, TILT, SCALE = 12, 32, 1.2
R, HIGH, WIDE = 1.397, 0.64, 0.27


def ring(c, x, y, grow):
    at = lambda p: np.array([x, y]) + SCALE * seen(p, TURN, TILT)[:2]  # noqa: E731
    place = lambda a, h, r=R: (r * math.cos(a), h, r * math.sin(a))  # noqa: E731
    axis = seen((0, 1, 0), TURN, TILT)

    def clouds(side, colour):
        eggs = []
        for k in range(6):
            for j in range(-6, 7):
                a = math.radians(60 * k + 5 * j * grow)
                q = seen(place(a, side * HIGH), TURN, TILT)
                eggs.append((q[2], np.array([x, y]) + SCALE * egg(q, axis, 0.52 - 0.2 * grow, WIDE)))
        eggs = sorted(eggs, key=lambda e: e[0])[:: 1 if grow else 13]
        for _, e in eggs:
            c.path(e, color=colour, width=2.0, closed=True, layer=1)
        for _, e in eggs:
            c.path(e, color=None, closed=True, fill=tint(colour, 0.62), layer=1)

    clouds(-1, MINUS)
    p = [at(place(math.radians(60 * k), 0)) for k in range(6)]
    h = [at(place(math.radians(60 * k), 0, 2.481)) for k in range(6)]
    for k in range(6):
        c.path([p[k], h[k]], color="ink", width=1.4, layer=1)
        c.path([p[k], p[(k + 1) % 6]], color="ink", width=2.4, layer=1)
        c.circle(h[k], 0.17, n=40, fill="white", color="ink", width=0.8, layer=1)
    for q in p:
        c.circle(q, 0.2, n=40, fill="#43474D", color="ink", width=0.8, layer=1)
    clouds(1, PLUS)


@figure("o2-09-ring-of-clouds-turn", size=(FULL, H), aspect="auto", kind="orbital",
        alt="Two views of the flat ring of benzene from the side. On the left each of the six carbon atoms has its own p orbital, a blue part above the ring and an orange part below. On the "
            "right the six orbitals have grown into one blue cloud above the ring and one orange cloud below it.")
def clouds(c):
    page(c, FULL, H)
    y = 3.85
    ring(c, 3.35, y, 0)
    ring(c, 10.1, y, 1)
    c.path([(6.4, 3.85), (7.05, 3.85)], color="ink", width=1.4, arrow="->")
    words(c, 3.35, 0.4, "six p orbitals")
    words(c, 10.1, 0.4, "one cloud above, one below")
