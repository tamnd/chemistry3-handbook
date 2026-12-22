"""F1, Chapter 9, fig:eig-prob-beat. The first of two equal pendulums for 80 s; the reader finds the two modes."""

import math

import numpy as np

from _f1_09 import FIRST
from _f1_09e import DF, F

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

assert math.isclose(1 / (4 * DF), 20)


@figure("f1-09-prob-beat", size=(FULL, 1.9), kind="graph",
        alt="A fast swing against the time from 0 to 80 seconds. It starts with 5 centimetres to each side, dies down to nothing at 20 "
            "seconds, is full again at 40, and is nothing again at 60.")
def prob_beat(c):
    f = ph.Frame(c, (0, 82), (-5.5, 5.5), box=(0, 0, 12.4, 3.0))
    for x in range(10, 81, 10):
        c.path([f(x, -5.3), f(x, 5.3)], color="light", width=0.6)
    f.axes("", "", xticks=tuple(range(0, 81, 10)), yticks=(-5, 0, 5), over=0.15)
    t = np.linspace(0, 80, 3201)
    c.path([f(a, 5 * math.cos(2 * math.pi * DF * a) * math.cos(2 * math.pi * F * a)) for a in t], color=FIRST, width=0.8)
    c.text((6.2, -0.8), "time (s)", pos="center", gap=0)
    c.text((0, 3.4), "place (cm)", pos="right", gap=0)
    c.view(-0.8, 12.9, -1.05, 3.7)
