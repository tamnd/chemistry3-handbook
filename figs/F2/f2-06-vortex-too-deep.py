"""F2, Chapter 6, fig:bat-vortex-too-deep. Three speeds, and what the surface and a solid at the ground show."""

import random

from _f2_06 import BURNT, COLD, bar, tint

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-06-vortex-too-deep", size=(FULL, 2.4), panels=3, kind="drawing",
        alt="Three beakers with a stirring bar and some solid. Too slow: the surface is flat, and the solid lies on the ground. Right: the surface has a shallow dent, and the grains "
            "are all over the liquid. Too fast: a funnel goes down to the bar, and bubbles of air are in the liquid.")
def vortex(a, b, d):
    rnd = random.Random(4)
    for c, cap, dent in ((a, "too slow", 0.0), (b, "right", 1.1), (d, "too fast", 5.2)):
        c.view(-6, 6, -1.0, 9.6)
        c.caption = cap
        up = 6.0 + 0.09 * dent
        pts = [(-4, 0), (4, 0), (4, up)]
        n = 40
        line = []
        for i in range(n + 1):
            x = 4 - 8 * i / n
            width = 1.7 if dent < 3 else 0.95
            line.append((x, up - dent / (1 + (x / width) ** 2) + dent / (1 + (4 / width) ** 2)))
        c.path(pts + line, closed=True, color=None, fill=tint(COLD, 0.66))
        c.path(line, color=COLD, width=0.9)
        c.path([(-4, 8.8), (-4, 0), (4, 0), (4, 8.8)], width=1.4)

        def level(x, line=line):
            return min(line, key=lambda p: abs(p[0] - x))[1]
        got = 0
        while got < 40:
            x = rnd.uniform(-3.7, 3.7)
            y = 0.15 + 0.28 * rnd.random() * (2.2 if abs(x) > 1.8 else 1.0) if c is a else rnd.uniform(0.2, 5.8)
            if y < level(x) - 0.25 and not (abs(x) < 1.7 and y < 0.95 and c is not a) and not (c is a and abs(x) < 1.5):
                c.circle((x, y), 0.11, fill=BURNT, color=None)
                got += 1
        if c is d:
            for _ in range(26):
                x, y = rnd.uniform(-2.8, 2.8), rnd.uniform(0.9, 4.6)
                if y < level(x) - 0.3:
                    c.circle((x, y), rnd.uniform(0.12, 0.24), fill="white", width=0.6)
        bar(c, (0, 0.45), w=2.6)
