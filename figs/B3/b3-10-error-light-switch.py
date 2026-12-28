"""B3, Chapter 10, fig:swi-error. A lamp with two states beside a gene with a share of the time. The strips are those of fig:swi-share-of-the-time, simulated."""

import math

from _b3 import page
from _b3_01 import panel, words
from _b3_10 import EDGE, GREY, LIGHT, spells, strip
from chb.figlib import FULL, figure


def lamp(c, x, y, on):
    if on:
        for k in range(9):
            a = math.radians(-20 + 27.5 * k)
            c.segment((x + 0.72 * math.cos(a), y + 0.72 * math.sin(a)), (x + 0.98 * math.cos(a), y + 0.98 * math.sin(a)), color="#D97706", width=1.2)
    c.circle((x, y), 0.55, fill=LIGHT if on else "#E5E7EB", color=EDGE, width=1.2)
    c.polygon([(x - 0.24, y - 0.92), (x + 0.24, y - 0.92), (x + 0.24, y - 0.48), (x - 0.24, y - 0.48)], fill="#9CA3AF", color=EDGE, width=1.0)


@figure("b3-10-error-light-switch", size=(FULL, 2.4), aspect="auto", kind="story",
        alt="On the left a lamp that is off and a lamp that is on. On the right two strips of 100 minutes for a gene. With one repressor many pieces are light, with ten there are only narrow light gaps, but there are some.")
def light_switch(c):
    page(c, FULL, 2.4)
    panel(c, 0.15, 0.2, 4.6, 5.9, GREY, 0.97)
    panel(c, 4.85, 0.2, 13.35, 5.9, GREY, 0.97)
    words(c, 2.37, 5.45, "a lamp: off or on")
    lamp(c, 1.35, 3.2, False)
    lamp(c, 3.4, 3.2, True)
    words(c, 1.35, 1.5, "0")
    words(c, 3.4, 1.5, "1")
    words(c, 9.1, 5.45, "a gene: a share of the time")
    for y, seed, n, t, f in ((3.45, 5, 1, "one repressor", "38 percent"), (1.45, 17, 10, "ten repressors", "5.7 percent")):
        strip(c, 5.2, y, 7.8, 0.65, spells(seed, n))
        words(c, 5.2, y + 1.0, t, "right")
        words(c, 13.0, y + 1.0, f"free for {f} in the long run", "left")
    words(c, 9.1, 0.75, "With ten it is called off.", colour="mutedtext")
