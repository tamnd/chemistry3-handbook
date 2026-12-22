"""F1, Chapter 5, fig:are-chapter-map. Four ways to an area, each with a small picture and what to watch."""

import math

from _f1_05 import AREA, CURVE, GAP, THIRD, trapezoids

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

K = 0.55


def fall(x):
    return 3.8 * math.exp(-K * x)


WORDS = (("strips", ("low and high sum", "Which unit?", "How large a gap?")),
         ("a formula", ("ends of a formula", "Is its slope", "the height?")),
         ("a table", ("slanted tops", "Which way does", "the curve bend?")),
         ("one number", ("mean height", "For which range?", "Is the end far off?")))


@figure("f1-05-chapter-map", size=(FULL, 2.5), kind="drawing",
        alt="Four small pictures of the same falling curve. Strips give a low and a high sum: which unit, how large a gap? A formula gives the area "
            "from its two ends: is its slope the height? A table gives the area by slanted tops: which way does the curve bend? "
            "The mean height turns the area into a rectangle: for which range, and is the end far off?")
def chapter_map(c):
    mean = trapezoids(fall, 400, 0, 3.6) / 3.6
    for i, (head, (way, first, second)) in enumerate(WORDS):
        x0 = 5.4 * i
        f = ph.Frame(c, (0, 4), (0, 4.2), box=(x0, 2.9, x0 + 4.5, 6.7))
        xs = [0.1 * k for k in range(37)]
        if i == 0:
            for k in range(6):
                a, b = 0.6 * k, 0.6 * k + 0.6
                c.polygon([f(a, fall(b)), f(b, fall(b)), f(b, fall(a)), f(a, fall(a))], fill=tint(GAP, 0.6), color=GAP, width=0.6)
                c.polygon([f(a, 0), f(b, 0), f(b, fall(b)), f(a, fall(b))], fill=tint(AREA, 0.65), color=AREA, width=0.6)
        elif i == 2:
            tops = [f(1.2 * k, fall(1.2 * k)) for k in range(4)]
            c.polygon([f(0, 0), *tops, f(3.6, 0)], fill=tint(AREA, 0.65), color=AREA, width=0.9)
        else:
            c.polygon([f(0, 0), *(f(x, fall(x)) for x in xs), f(3.6, 0)], fill=tint(AREA, 0.75), color="none", width=0)
        f.axes("", "", "", "", xticks=(), yticks=(), over=0.2)
        c.text((x0, 7.6), head, pos="right", gap=0)
        c.curve([f(x, fall(x)) for x in xs], color=CURVE, width=1.6)
        if i == 1:
            c.label(f(1.35, 3.1), r"F(b) - F(a)", pos="right", color=THIRD)
        elif i == 2:
            c.points(tops, color=CURVE, r=2.4)
        elif i == 3:
            c.path([f(0, mean), f(3.6, mean), f(3.6, 0)], color=GAP, width=1.3)
        c.text((x0, 2.1), way, pos="right", gap=0, color=(AREA, THIRD, AREA, GAP)[i])
        c.text((x0, 1.1), first, pos="right", gap=0)
        c.text((x0, 0.2), second, pos="right", gap=0)
