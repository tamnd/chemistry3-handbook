"""Q1, Chapter 1, fig:col-spread-both-ways. A wide and a narrow bell curve, and the bell curves of the momenta that build them."""

import math

from _q1 import GREY, PLUS, SQUARE, page, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

WIDTHS = (("wide", 1.0), ("narrow", 0.35))         # the spread in space, in some unit


def bell(x, s):
    return math.exp(-x * x / (4 * s * s))


# the product of the two spreads is hbar/2 for a bell curve: the transform of exp(-x^2/4s^2) is exp(-k^2 s^2)
for _, _s in WIDTHS:
    _n, _h = 4000, 0.005
    _t = [2 * _h * sum(bell(i * _h, _s) * math.cos(_k * i * _h) * (0.5 if i == 0 else 1) for i in range(_n)) for _k in (0, 1)]
    assert abs(_t[1] / _t[0] - math.exp(-_s * _s)) < 1e-6


@figure("q1-01-spread-both-ways", size=(FULL, 2.5), kind="graph", aspect="auto",
        alt="Two rows. Above, a wide bump in space and next to it a narrow range of momenta. Below, a narrow bump in space and next to "
            "it a broad range of momenta.")
def both_ways(c):
    page(c, FULL, 2.5)
    for k, (name, s) in enumerate(WIDTHS):
        y = 3.35 - 2.45 * k
        f = ph.Frame(c, (-4, 4), (0, 1.35), box=(0.6, y, 6.2, y + 1.9))
        g = ph.Frame(c, (-4, 4), (0, 1.35), box=(7.3, y, 12.9, y + 1.9))
        t = 1 / (2 * s)
        for h, w, colour in ((f, s, PLUS), (g, t, SQUARE)):
            pts = [h(-4, 0), *h.fn(lambda x, w=w: bell(x, w), n=160), h(4, 0)]
            c.path(pts, closed=True, color=None, fill=tint(colour, 0.85))
            h.curve(lambda x, w=w: bell(x, w), color=colour, width=1.7)
            c.segment(h(-4, 0), h(4, 0), color="ink", width=0.8, arrow="->")
        c.text((0.7, y + 1.72), f"{name} bump", pos="right", gap=0)
        c.text((7.4, y + 1.72), "few momenta" if k == 0 else "many momenta", pos="right", gap=0)
    c.text((3.4, 0.4), "place", pos="center", color=GREY)
    c.text((10.1, 0.4), "momentum", pos="center", color=GREY)
