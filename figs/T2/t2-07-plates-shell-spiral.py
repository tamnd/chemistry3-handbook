"""T2, Chapter 7, fig:hxr-plates-shell-spiral. Four shapes of an exchanger, each cut open."""

import math

from _t2_07 import COLD, FULL, HEAT, MARK, STEEL, figure, page, rect, tint, words


@figure("t2-07-plates-shell-spiral", size=(FULL, 2.9), kind="drawing",
        alt="Four cuts. One: a tube inside a wider tube. Two: a round shell with many small tubes. Three: a pack of flat gaps, hot and cold in turn. Four: a spiral of two long gaps wound "
            "round each other. The hot parts are red and the cold parts blue.")
def views(c):
    page(c, FULL, 2.9)
    y, r = 3.9, 1.45
    xs = (1.75, 5.1, 8.45, 11.8)
    for x, name, more in zip(xs, ("two tubes", "shell and tubes", "plates", "spiral"), ("one inside the other", "strong", "thin gaps, easy to open", "hard to block"), strict=True):
        words(c, x, 6.2, name)
        words(c, x, 1.5, more, colour="mutedtext")
    c.circle((xs[0], y), 1.2, fill=tint(COLD, 0.7), color=STEEL, width=2.0)
    c.circle((xs[0], y), 0.65, fill=tint(HEAT, 0.55), color=STEEL, width=2.0)
    c.circle((xs[1], y), r, fill=tint(COLD, 0.7), color=STEEL, width=2.0)
    for n, q in ((1, 0.0), (6, 0.52), (12, 1.04)):
        for i in range(n):
            t = 2 * math.pi * i / n
            c.circle((xs[1] + q * math.cos(t), y + q * math.sin(t)), 0.17, fill=tint(HEAT, 0.5), color=STEEL, width=1.0)
    for i in range(9):
        a = xs[2] - 1.35 + 0.3 * i
        rect(c, a, y - 1.4, a + 0.3, y + 1.4, colour=STEEL, fill=HEAT if i % 2 == 0 else COLD, k=0.55 if i % 2 == 0 else 0.7, width=1.2)
    turn = lambda off, n=240: [(xs[3] + (0.12 + off + 0.40 * t / (2 * math.pi)) * math.cos(t), y + (0.12 + off + 0.40 * t / (2 * math.pi)) * math.sin(t))          # noqa: E731
                               for t in (6 * math.pi * i / n for i in range(n + 1))]
    c.path(turn(0.0), color=tint(HEAT, 0.45), width=4.6)
    c.path(turn(0.2), color=tint(COLD, 0.55), width=4.6)
    c.path(turn(0.1), color=STEEL, width=1.1, layer=MARK)
    c.path(turn(0.3), color=STEEL, width=1.1, layer=MARK)
    words(c, 6.8, 0.5, "red: hot stream, blue: cold stream, grey: the wall between them", colour="mutedtext")
