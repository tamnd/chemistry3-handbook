"""P2, Chapter 5, fig:far-starch-iodine-particles. Twelve iodine molecules, seated on starch or free, cold and warm."""

import math
import random

from _p2_05_home import BLUE, FREE, SEATED, STARCH

from chb.figlib import FULL, figure, tint

COLOURS = "real"


def iodine(c, x, y, angle, colour):
    dx, dy = 0.17 * math.cos(angle), 0.17 * math.sin(angle)
    for s in (-1, 1):
        c.circle((x + s * dx, y + s * dy), 0.2, width=0.6, fill=colour)


@figure("p2-05-starch-iodine-particles", size=(FULL, 2.4), panels=2, kind="particles",
        alt="Two boxes with three long wavy starch chains each and twelve iodine molecules. In the cold box eleven iodine molecules sit "
            "on the chains and are blue, and one is free. In the warm box five sit on the chains and seven are free.")
def particles(*panels):
    for c, t in zip(panels, (8, 40), strict=True):
        c.caption = f"{t} °C, {SEATED[t]} of 12 seated"
        c.rounded_rect(0, 0, 9.4, 5.6, 0.25, width=1.0, fill=tint(BLUE, 0.80 if t == 8 else 0.93))
        wave = lambda x, k: 1.0 + 1.8 * k + 0.32 * math.sin(1.5 * x + 1.3 * k)      # noqa: E731
        for k in range(3):
            c.curve([(0.4 + 0.1 * i, wave(0.4 + 0.1 * i, k)) for i in range(87)], color=STARCH, width=2.2)
        seats = [(1.2 + 2.3 * i + 0.5 * (k % 2), k) for k in range(3) for i in range(4)]
        r = random.Random(4)
        r.shuffle(seats)
        for x, k in seats[:SEATED[t]]:
            iodine(c, x, wave(x, k) + 0.3, 0.0, tint(BLUE, 0.25))
        free = []
        while len(free) < 12 - SEATED[t]:
            p = (r.uniform(0.6, 8.8), r.uniform(0.5, 5.1))
            if all(math.dist(p, q) > 1.0 for q in free) and all(abs(p[1] - wave(p[0], k)) > 0.62 for k in range(3)):
                free.append(p)
        for x, y in free:
            iodine(c, x, y, r.uniform(0, 3.1), tint(FREE, 0.45))
        c.view(-0.1, 9.5, -0.1, 5.7)
