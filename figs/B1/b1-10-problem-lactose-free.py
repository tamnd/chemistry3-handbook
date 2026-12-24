"""B1, Chapter 10, fig:swe-lactose-free. Lactose that is cut with a half-life of two hours, and the glucose and galactose from it."""

import numpy as np
from _b1 import page
from _b1_10 import BETA, CENTRE, GREY, OTHER, Frame, say
from chb.figlib import FULL, figure

H, HALF = 2.5, 2.0


def left(t):
    return 0.5 ** (t / HALF)


@figure("b1-10-problem-lactose-free", size=(FULL, H), kind="graph",
        alt="A graph against the time from 0 to 12 hours with an invented half-life of 2 hours. The upright scale counts molecules as a share of the lactose at the start. The blue curve of lactose falls from 1 to one half after 2 hours, one quarter after 4 and one eighth after 6. The curves of glucose and of galactose lie on each other. They rise from 0 and cross the lactose at 2 hours and one half. They come near 1.")
def f(c):
    page(c, FULL, H)
    f = Frame(c, (1.2, 1.25, 9.4, 5.4), (0, 12), (0, 1), range(0, 13, 2), (0, 0.25, 0.5, 0.75, 1), "time in hours", "molecules, as a share of the lactose at the start")
    ts = np.linspace(0, 12, 97)
    c.path([f(t, left(t)) for t in ts], color=BETA, width=1.9)
    c.path([f(t, 1 - left(t)) for t in ts], color=CENTRE, width=1.9)
    c.path([f(t, 1 - left(t)) for t in ts], color=OTHER, width=1.9, dash="dashed")
    c.circle(f(2, 0.5), 0.09, color="white", width=0.6, fill="ink")
    say(c, 9.7, f(12, left(12))[1] + 0.05, "lactose", BETA, "right")
    y = f(12, 1)[1]
    say(c, 9.7, y - 0.05, "glucose and", CENTRE, "right")
    say(c, 9.7, y - 0.55, "galactose", OTHER, "right")
    say(c, 9.7, 3.3, "invented half-life:", GREY, "right")
    say(c, 9.7, 2.8, "2 hours", GREY, "right")
