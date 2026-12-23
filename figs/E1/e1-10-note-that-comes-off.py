"""E1, Chapter 10, fig:glu-note-that-comes-off. The contact of a tape and of a note with balls of glue."""

import random

from _e1_10 import GLUE, GLUE_EDGE, GROUND_EDGE, PAPER, area, ground, hills, page, words

from chb.figlib import FULL, MAIN, figure


@figure("e1-10-note-that-comes-off", size=(FULL, 2.6), kind="drawing",
        alt="Left: a tape on paper from the side, with a yellow layer that fills all the hills of the paper, and below it a square that is all yellow. Right: a note on paper, with seven yellow balls of "
            "different sizes between them, and below it a white square with fourteen small yellow spots.")
def note(c):
    page(c, FULL, 2.6)
    for x0, balls, name in ((0.2, False, "a tape"), (7.1, True, "a note")):
        x1 = x0 + 6.2
        line = hills(x0, x1, 3.7, 0.06, seed=4, waves=6)
        ground(c, line, 3.15, colour=PAPER)
        if balls:
            rng = random.Random(3)
            for k in range(7):
                r = 0.42 if k in (1, 3, 5) else rng.uniform(0.22, 0.34)
                x = x0 + 0.5 + 0.87 * k
                foot = min(line, key=lambda q: abs(q[0] - x))[1]
                c.circle((x, foot + r - 0.03), r, color=GLUE_EDGE, width=1.0, fill=GLUE)
            top = 4.57
        else:
            top = 4.1
            area(c, [*line, (x1, top), (x0, top)], GLUE, GLUE_EDGE)
        area(c, [(x0, top), (x1, top), (x1, top + 0.2), (x0, top + 0.2)], "white", "ink", 0.9, MAIN)
        words(c, (x0 + x1) / 2, 5.45, name)
        a, b = (x0 + x1) / 2 - 2.0, (x0 + x1) / 2 + 2.0
        area(c, [(a, 1.05), (b, 1.05), (b, 2.65), (a, 2.65)], "white" if balls else GLUE, GROUND_EDGE, 1.0)
        if balls:
            for i in range(7):
                for j in range(2):
                    c.circle((a + 0.32 + 0.56 * i + rng.uniform(-0.12, 0.12), 1.45 + 0.8 * j + rng.uniform(-0.17, 0.17)), rng.uniform(0.07, 0.12), color=GLUE_EDGE, width=0.7, fill=GLUE)
        words(c, (x0 + x1) / 2, 0.45, "where the glue touches the paper")
