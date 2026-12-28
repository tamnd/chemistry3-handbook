"""T2, Chapter 4, fig:mfx-error-flux-zero-no-motion. Two boxes with a dashed line: molecules without motion, and molecules of which as many go up through the line as down."""

from _t2 import GREY, MARK, MOLECULES, STILL, page, words
from _t2_04 import math, random, rect

from chb.figlib import FULL, figure


@figure("t2-04-error-flux-zero-no-motion", size=(FULL, 2.7), kind="particles",
        alt="Two boxes with the same number of molecules and a dashed line in the middle. On the left no molecule has an arrow. On "
            "the right every one has an arrow, and three cross the line upwards and three downwards.")
def views(c):
    page(c, FULL, 2.7)
    rng = random.Random(21)
    spots = [(0.45 + 0.78 * (i % 6) + rng.uniform(-0.12, 0.12), y + rng.uniform(-0.1, 0.1)) for y in (0.5, 1.3, 2.75, 3.55) for i in range(6)]
    for k, (x0, name) in enumerate(((1.0, "nothing moves"), (7.6, "as many up as down"))):
        rect(c, x0, 1.3, x0 + 4.8, 5.35, colour=GREY, fill=None, k=0, width=1.2)
        c.segment((x0, 3.325), (x0 + 4.8, 3.325), color=STILL, width=1.0, dash="dashed")
        words(c, x0 + 2.4, 5.85, name)
        for i, (u, v) in enumerate(spots):
            p = (x0 + u, 1.3 + v)
            c.circle(p, 0.09, fill=MOLECULES, color=MOLECULES, width=0.3, layer=MARK)
            if k:
                if i in (6, 8, 10):
                    d = (0.1, 1.05)
                elif i in (13, 15, 17):
                    d = (-0.1, -1.05)
                else:
                    a = 2 * math.pi * rng.random()
                    d = (0.36 * math.cos(a), 0.3 * math.sin(a))
                crosses = i in (6, 8, 10, 13, 15, 17)
                c.arrow((p[0] + 0.13 * d[0] / math.hypot(*d), p[1] + 0.13 * d[1] / math.hypot(*d)), (p[0] + d[0], p[1] + d[1]), color="ink" if crosses else GREY, width=1.3 if crosses else 0.7)
    words(c, 3.4, 0.75, "no flux: not a gas")
    words(c, 10.0, 0.75, "no flux: a gas at rest")
