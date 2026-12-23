"""E1, Chapter 10, fig:glu-tape-on-three-things. A photograph of paper tape on a canvas, and the same tape on cloth, on glass and on a dusty shelf."""

import random

from _e1_10 import FILL, GLUE, GLUE_EDGE, GROUND, GROUND_EDGE, PAPER, area, box, page, words

from chb.figlib import FULL, figure, photo


@figure("e1-10-tape-on-three-things", size=(FULL, 2.75), kind="photograph",
        alt="Left, a photograph: fingers pull a strip of pale paper tape off a canvas with fields of red, yellow, purple and green paint, and white canvas is left where "
            "the tape was. Right, three drawings of a tape from the side. On cloth it lies on the tops of round threads, with air between them. On glass its whole layer "
            "touches. On a shelf its layer touches grains of dust, and the dust lies loose on the shelf.")
def tapes(c):
    page(c, FULL, 2.75)
    photo.show(c, photo.read("photos/masking-tape-on-canvas"), 7.3, (0, 6.95))
    x0, x1 = 8.1, 13.4
    for y, name in ((5.35, "on cloth"), (3.05, "on glass"), (0.75, "on a dusty shelf")):
        words(c, (x0 + x1) / 2, y + 1.3, name)
        box(c, x0, y + 0.72, x1, y + 0.86, fill=PAPER, color="ink", width=0.7)
        area(c, [(x0, y + 0.55), (x1, y + 0.55), (x1, y + 0.72), (x0, y + 0.72)], GLUE, GLUE_EDGE, 0.6)
    y = 5.35
    for k in range(11):
        c.circle((x0 + 0.27 + 0.476 * k, y + 0.31), 0.235, color="#475569", width=0.8, fill="#CBD5E1", layer=FILL)
    y = 3.05
    box(c, x0, y + 0.05, x1, y + 0.55, fill="#E0F2FE", color="#0369A1")
    y, rng = 0.75, random.Random(4)
    box(c, x0, y - 0.15, x1, y + 0.28, fill=GROUND, color=GROUND_EDGE)
    x = x0 + 0.12
    while x < x1 - 0.1:
        r = rng.uniform(0.06, 0.13)
        c.circle((x, y + 0.55 - r), r, color="#44403C", width=0.5, fill="#A8A29E", layer=FILL)
        if rng.random() < 0.55:
            q = rng.uniform(0.03, 0.05)
            c.circle((x + 0.05, y + 0.28 + q), q, color="#44403C", width=0.4, fill="#A8A29E", layer=FILL)
        x += 2 * r + rng.uniform(0.02, 0.12)
