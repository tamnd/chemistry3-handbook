"""A3, Chapter 8, fig:ppr-summary. A strip on its side with the hill over it."""

from _a3_08 import FIRST, GREY, PAPER, PENCIL, RIGHT, UNDER, WATER, WRONG, field, lines, math, np, oval, page, tint, words

from chb.figlib import FULL, figure

H = 3.0


@figure("a3-08-summary-time-and-place", size=(FULL, H), kind="graph",
        alt="A strip lies on its side, with the start line at 0 and the front at 1. A spot stands at p = 0.6. Over it rises a hill whose middle is at p, marked "
            "place = share of time, and whose width is marked: the number of steps.")
def summary(c):
    page(c, FULL, H)
    x = lambda v: 1.3 + 10.6 * v
    field(c, x(-0.07), 0.95, x(1.09), 2.25, PAPER)
    field(c, x(-0.07), 0.95, x(1), 2.25, tint(WATER, 0.86))
    c.polygon([(x(-0.07), 0.95), (x(1.09), 0.95), (x(1.09), 2.25), (x(-0.07), 2.25)], color="ink", width=1.0)
    for v in (0, 1):
        c.segment((x(v), 0.95), (x(v), 2.25), color=PENCIL, width=1.3)
    n, p = 90, 0.6
    s = math.sqrt(p * (1 - p) / n)
    oval(c, x(p), 1.6, 2 * s * 10.6, 0.42, FIRST, 0.3)
    base = 2.7
    pts = [(x(v), base + 2.9 * math.exp(-((v - p) / s) ** 2 / 2)) for v in np.linspace(p - 4 * s, p + 4 * s, 90)]
    c.polygon(pts, fill=tint(FIRST, 0.75), color=None, layer=UNDER)
    c.path(pts, color=FIRST, width=1.9)
    c.segment((x(0), base), (x(1.05), base), color="ink", width=0.9)
    c.segment((x(p), 2.0), (x(p), base + 3.1), color=GREY, width=0.9, dash="dashed")
    c.arrow((x(0), 6.3), (x(p), 6.3), color=RIGHT, width=1.4, both=True)
    words(c, x(p / 2), 6.7, "place: the share of time in the liquid", RIGHT)
    y = base + 2.9 * math.exp(-0.5)
    c.arrow((x(p - s), y), (x(p + s), y), color=WRONG, width=1.4, both=True)
    lines(c, x(p + s) + 0.6, y + 0.4, ("width: how many steps,", "and how wide the drop was"), WRONG, "right")
    for v, t in ((0, "0"), (p, "$p$"), (1, "1")):
        words(c, x(v), 0.55, t)
    words(c, x(0) + 0.25, 0.55, "start line", "mutedtext", "right")
    words(c, x(1) - 0.25, 0.55, "front", "mutedtext", "left")
