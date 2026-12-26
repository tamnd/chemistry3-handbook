"""M1, Chapter 7: double the starter."""

import math

from _m1_07 import GREY, ONE, RADICAL, TWO, graph, page, tint, words

from chb.figlib import FULL, figure


H = 2.1


@figure("m1-07-double-the-starter", size=(FULL, H), aspect="auto", kind="graph",
        alt="Five bars for a flask with twice the initiator, against a dashed line for the first flask. Births 2, living chains 1.41, speed 1.41, life 0.71 and length 0.71.")
def double(c):
    page(c, FULL, H)
    f = graph(c, (0, 5), (0, 2.2), (1.2, 0.95, 13.2, 4.5), (), (0, 1, 2), "", "with twice the initiator, as multiples of the first flask")
    c.path([f(0, 1), f(5, 1)], color="ink", width=1.0, dash="dashed")
    r = math.sqrt(2)
    for k, (name, v, ink) in enumerate((("births", 2, GREY), ("living chains", r, RADICAL), ("speed", r, ONE), ("life", 1 / r, RADICAL), ("length", 1 / r, TWO))):
        a, b = f(k + 0.2, 0), f(k + 0.8, v)
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(ink, 0.4), color=ink, width=1.1)
        words(c, (a[0] + b[0]) / 2, 0.55, name)
        words(c, (a[0] + b[0]) / 2, b[1] + 0.25, f"{v:.2f}" if v != 2 else "2", ink)
