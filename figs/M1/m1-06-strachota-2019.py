"""M1, Chapter 6, fig:gel-strachota-2019. Two plates and the crossing of two curves."""

import math

from _m1_06 import FILL, GREY, ONE, TWO, WRONG, dot, graph, page, tint, words

from chb.figlib import FULL, figure


@figure("m1-06-strachota-2019", size=(FULL, 2.7), kind="apparatus",
        alt="Left: a sample between two round plates, and a curved arrow at the upper one. Right: two curves against the time. The liquid part begins higher. The elastic part begins low and crosses it at 111 minutes, where the conversion is 0.66.")
def strachota_2019(c):
    page(c, FULL, 2.7)
    c.polygon([(0.9, 4.0), (4.1, 4.0), (4.1, 4.3), (0.9, 4.3)], fill=tint(GREY, 0.6), color="ink", width=1.1)
    c.polygon([(0.9, 2.9), (4.1, 2.9), (4.1, 2.6), (0.9, 2.6)], fill=tint(GREY, 0.6), color="ink", width=1.1)
    c.polygon([(1.05, 2.9), (3.95, 2.9), (3.95, 4.0), (1.05, 4.0)], fill=tint(TWO, 0.8), color=None, layer=FILL)
    c.segment((2.5, 4.3), (2.5, 5.2), color="ink", width=3)
    turn = [(2.5 + 0.75 * math.cos(math.radians(a)), 5.35 + 0.22 * math.sin(math.radians(a))) for a in range(200, 341, 10)]
    c.path(turn[1:-1], color=WRONG, width=1.6)
    c.arrow(turn[-3], turn[-1], color=WRONG, width=1.6)
    c.arrow(turn[2], turn[0], color=WRONG, width=1.6)
    words(c, 2.5, 5.95, "turns to and fro", WRONG)
    words(c, 2.5, 3.45, "mixture")
    words(c, 2.5, 2.1, "stands still")
    f = graph(c, (0, 200), (0, 1), (6.4, 1.2, 12.9, 6.0), [0, 111, 200], [], "minutes", "answer to the push (drawn freely)", grid=False)
    soft, firm = (lambda t: 0.3 + 0.32 * t / 111), (lambda t: 0.05 + 0.57 * (t / 111) ** 3.2)
    c.path([f(t, soft(t)) for t in range(0, 201, 4)], color=ONE, width=2.0, dash="dashed")
    c.path([f(t, firm(t)) for t in range(0, 124)], color=TWO, width=2.0)
    c.segment(f(111, 0), f(111, soft(111)), color=GREY, width=1.0, dash="dotted")
    dot(c, f(111, soft(111)), "circle", "ink", 0.1)
    assert abs(soft(111) - firm(111)) < 1e-9
    words(c, *f(8, 0.58), "liquid part", ONE, "right")
    words(c, *f(62, 0.3), "elastic part", TWO, "left")
    words(c, *f(118, 0.5), "conversion 0.66", pos="right")
