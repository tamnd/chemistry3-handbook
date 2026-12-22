"""F1, Chapter 7, fig:req-chapter-map. A rule for the slope and the curve that follows it, and six things that come out of it."""

import math

from _f1_07 import A, B, C, FIELD, field, middle, top

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph


def small(c, x, y, tmax=6.0, ymax=1.15):
    f = ph.Frame(c, (0, tmax), (0, ymax), box=(x, y, x + 4.2, y + 2.6))
    f.axes("t", "", "", "", xticks=(), yticks=(), over=0.2)
    return f


@figure("f1-07-chapter-map", size=(FULL, 3.6), kind="drawing",
        alt="In the middle a slope field with one curve that follows its short lines from the start down to zero. Around it are six small pictures: curves that approach a level line, "
            "half after half on an exponential, three boxes with two arrows, a curve with a marked top, two funnels of different width, and a dashed and a full curve that lie on each other.")
def chapter_map(c):
    f = ph.Frame(c, (0, 5), (0, 1.1), box=(7.0, 5.4, 13.6, 9.2))
    f.axes("t", "", "", "", xticks=(), yticks=(), over=0.25)
    field(c, f, lambda t, y: -0.6 * y, [0.4 + 0.6 * i for i in range(8)], [0.2 * i for i in range(6)], length=0.42)
    c.curve(f.fn(lambda t: math.exp(-0.6 * t)), color=B, width=2.0)
    c.points([f(0, 1)], color=B, r=3)
    c.text((10.3, 4.5), "a rule for the slope, a curve that follows", pos="center")
    # above: the resting value, first order, the chain
    g = small(c, 0.4, 11.4)
    c.segment(g(0, 0.55), g(5.8, 0.55), color="muted", width=1.0, dash="dashed")
    for y0, col in ((0.0, C), (1.05, A)):
        c.curve(g.fn(lambda t, y0=y0: 0.55 + (y0 - 0.55) * math.exp(-0.8 * t), 0, 5.8), color=col, width=1.5)
    c.text((2.5, 10.5), "where it rests", pos="center")
    g = small(c, 8.2, 11.4)
    k = math.log(2) / 1.4
    c.curve(g.fn(lambda t: math.exp(-k * t), 0, 5.8), color=B, width=1.5)
    for n in range(4):
        c.segment(g(1.4 * n, 0), g(1.4 * n, 0.5 ** n), color=B, width=1.0)
    c.text((10.3, 10.5), "half, and half again", pos="center")
    for x, s, col in ((15.9, "A", A), (18.0, "B", B), (20.1, "C", C)):
        c.rounded_rect(x - 0.55, 12.1, x + 0.55, 13.2, r=0.15, fill=tint(col, 0.75), color=col, width=1.2)
        c.text((x, 12.65), s, pos="center", color=col)
    c.arrow((16.55, 12.65), (17.35, 12.65), width=1.4)
    c.arrow((18.65, 12.65), (19.45, 12.65), width=1.4)
    c.text((18.0, 10.5), "loss here, gain there", pos="center")
    # below: the top, the bottleneck, the exchange
    g = small(c, 0.4, 1.0, ymax=0.6)
    T = top(0.6, 0.9)
    c.curve(g.fn(lambda t: middle(t, 0.6, 0.9) * 1.3, 0, 5.8), color=B, width=1.5)
    h = 1.3 * middle(T, 0.6, 0.9)
    c.segment(g(T - 1.1, h), g(T + 1.1, h), color="ink", width=1.0)
    c.points([g(T, h)], color=B, r=2.8)
    c.text((2.5, 0), "the top of B", pos="center")
    for x, w in ((8.9, 0.09), (11.7, 0.30)):
        c.path([(x - 0.95, 3.4), (x - w, 2.2), (x - w, 1.1)], width=1.5)
        c.path([(x + 0.95, 3.4), (x + w, 2.2), (x + w, 1.1)], width=1.5)
        s = 0.8
        c.path([(x - w - s * (0.95 - w), 2.2 + s * 1.2), (x - w, 2.2), (x - w, 1.1), (x + w, 1.1), (x + w, 2.2), (x + w + s * (0.95 - w), 2.2 + s * 1.2)], closed=True, color=None, fill=tint(A, 0.55))
    c.text((10.3, 0), "wait for both", pos="center")
    g = small(c, 15.9, 1.0, ymax=0.6)
    c.curve(g.fn(lambda t: 0.8 * middle(t, 0.5, 1.6) * 1.6, 0, 5.8), color=tint(FIELD, 0.5), width=3.6)
    c.curve(g.fn(lambda t: 0.8 * middle(t, 1.6, 0.5) * 0.5, 0, 5.8), color=FIELD, width=1.1, dash="dashed")
    c.text((18.0, 0), "same curve, two orders", pos="center")
    c.view(-0.2, 21.2, -0.5, 14.6)
