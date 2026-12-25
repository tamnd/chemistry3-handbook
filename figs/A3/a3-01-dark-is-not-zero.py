"""A3, Chapter 1, fig:ins-dark. Seven minutes of a detector: five with the shutter shut, two with a faint light. A model."""

import random

from _a3 import ANALYTE, GREY, model, page
from _a3_01 import plot
from chb.figlib import FULL, figure

DARK, STEP = 2.0, 1.5                # nanoamperes
random.seed(7)
SERIES = [(k / 30, DARK + (STEP if k > 150 else 0) + random.gauss(0, 0.16)) for k in range(211)]


@figure("a3-01-dark-is-not-zero", size=(FULL, 2.5), kind="graph",
        alt="A trembling line against the time in minutes. For five minutes with the shutter shut it stands near 2.0 nanoamperes and not at zero. Then the "
            "shutter opens and it stands near 3.5. A long arrow marks the height in the dark, a shorter one the step that belongs to the light. A model.")
def dark(c):
    page(c, FULL, 2.5)
    f = plot(c, (1.4, 1.35, 11.3, 5.2), (0, 7), (0, 4.4), range(8), (0, 1, 2, 3, 4), "time, min", "current, nA")
    c.path([tuple(f(t, y)) for t, y in SERIES if t <= 5], color=GREY, width=1.0)
    c.path([tuple(f(t, y)) for t, y in SERIES if t > 5 - 0.01], color=ANALYTE, width=1.0)
    c.segment(tuple(f(5, 0)), tuple(f(5, 4.4)), color="muted", width=0.8, dash="dashed")
    c.text(tuple(f(2.5, 3.0)), "shutter shut")
    c.text(tuple(f(6.0, 4.2)), "a faint light")
    c.segment(tuple(f(5, DARK)), tuple(f(7.35, DARK)), color="muted", width=0.7, dash="dotted")
    c.segment(tuple(f(7, 3.5)), tuple(f(7.35, 3.5)), color="muted", width=0.7, dash="dotted")
    c.arrow(tuple(f(7.25, 0)), tuple(f(7.25, DARK)), color=GREY, width=1.2, both=True)
    c.arrow(tuple(f(7.25, DARK)), tuple(f(7.25, 3.5)), color=ANALYTE, width=1.2, both=True)
    c.text(tuple(f(7.4, 1.0)), "the box", pos="right", color="mutedtext")
    c.text(tuple(f(7.4, 2.75)), "the light", pos="right", color=ANALYTE)
    model(c, 13.3, 6.0)
