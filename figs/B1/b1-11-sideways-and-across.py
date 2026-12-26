"""B1, Chapter 11, fig:lip-times. The times of one lipid on a scale of powers of ten."""

import math

from _b1 import page
from _b1_11 import COLD, EDGE, GREY, heading, say
from chb.figlib import FULL, figure

H = 2.45


@figure("b1-11-sideways-and-across", size=(FULL, H), kind="graph",
        alt="A scale of time from 10 to the minus 8 to 10 to the 8 seconds, each line a factor of ten. A step to a neighbour takes 0.16 microseconds. The way along a bacterium of 2 micrometres takes 1 second. The change of the layer: 8.5 hours, 140 hours, and more than 1000 hours, with an arrow to the right. One hour, one day and one year are marked below.")
def f(c):
    page(c, FULL, H)
    x = lambda s: 0.6 + 12.3 * (math.log10(s) + 8) / 16
    y0, y1 = 1.75, 5.3
    for e in range(-8, 9):
        c.segment((x(10.0 ** e), y0), (x(10.0 ** e), y1), color="light", width=0.6)
        if e % 2 == 0:
            say(c, x(10.0 ** e), 1.4, "1" if e == 0 else rf"$10^{{{e}}}$")
    c.segment((x(1e-8), y0), (x(1e8), y0), color="ink", width=0.9)
    say(c, x(1e-8) - 0.3, 0.6, "seconds", "ink", "right")
    for s, words in ((3600, "an hour"), (86400 * 1.0, ""), (3.156e7, "a year")):
        if words:
            c.path([(x(s), 0.85), (x(s), 1.12)], color=GREY, width=0.9)
            say(c, x(s), 0.6, words, GREY)
    c.path([(x(86400), 0.85), (x(86400), 1.12)], color=GREY, width=0.9)
    say(c, x(86400) + 0.12, 0.6, "a day", GREY, "right")
    heading(c, x(1.6e-7), 5.75, "a step to the side", COLD)
    c.circle((x(1.6e-7), 4.3), 0.14, color=COLD, fill=COLD)
    say(c, x(1.6e-7), 3.8, "0.16 µs")
    c.circle((x(1), 3.3), 0.14, color=COLD, fill=COLD)
    say(c, x(1), 3.75, "along a bacterium", COLD)
    say(c, x(1), 2.85, "1 s")
    heading(c, x(5e5), 5.75, "to the other layer", EDGE)
    for h, y, words in ((8.5, 4.75, "8.5 h"), (140, 3.6, "140 h"), (1000, 2.45, "more than 1000 h")):
        q = (x(h * 3600), y)
        c.circle(q, 0.14, color=EDGE, fill=EDGE)
        if h == 1000:
            c.path([q, (q[0] + 1.0, y)], color=EDGE, width=1.6, arrow="->")
            say(c, q[0] - 0.25, y, words, "ink", "left")
        else:
            say(c, q[0] + 0.25, y, words, "ink", "right")
