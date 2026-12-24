"""B1, Chapter 10, fig:swe-light. The turn of light by glucose against the time, from pure alpha and from pure beta, with a half-life of 48 minutes."""

import numpy as np
from _b1 import page
from _b1_10 import ALPHA, BETA, CENTRE, Frame, say
from chb.figlib import FULL, figure

H = 2.6
END, HALF = 52.6, 48.0
START = {"a": 112.2, "b": 18.7}


def turn(form, t):
    return END + (START[form] - END) * 0.5 ** (t / HALF)


assert [round(turn("a", t), 1) for t in (0, 48, 96)] == [112.2, 82.4, 67.5]


@figure("b1-10-light-turns-less", size=(FULL, H), kind="graph",
        alt="A graph of the turn of light against the time from 0 to 300 minutes. The brown curve of the pure alpha form begins at 112.2 and falls. The blue curve of the pure beta form begins at 18.7 and rises. Both go to the dashed line at 52.6. After 48 minutes each has gone half of its way.")
def f(c):
    page(c, FULL, H)
    f = Frame(c, (1.3, 1.25, 10.6, 5.75), (0, 300), (0, 120), (0, 48, 96, 144, 192, 240, 300), (0, 40, 80, 120), "time in minutes", "turn of light in degrees")
    c.segment(f(0, END), f(300, END), color=CENTRE, width=0.9, dash="dashed")
    ts = np.linspace(0, 300, 121)
    for form, colour, name in (("a", ALPHA, r"pure $\alpha$: 112.2"), ("b", BETA, r"pure $\beta$: 18.7")):
        c.path([f(t, turn(form, t)) for t in ts], color=colour, width=1.9)
        half = f(HALF, turn(form, HALF))
        c.segment(f(HALF, END), half, color=colour, width=0.7, dash="dotted")
        c.circle(half, 0.08, color="white", width=0.6, fill=colour)
        c.circle(f(0, START[form]), 0.08, color="white", width=0.6, fill=colour)
        p = f(12, START[form])
        say(c, p[0], p[1] + (0.12 if form == "a" else -0.12), name, colour, "right")
    p = f(HALF, turn("a", HALF))
    say(c, p[0] + 0.25, p[1] + 0.12, "half of the way", ALPHA, "right")
    p = f(300, END)
    say(c, p[0] + 0.15, p[1] + 0.22, "the end: 52.6", CENTRE, "right")
    say(c, p[0] + 0.15, p[1] - 0.25, "for both", CENTRE, "right")
