"""F1, Chapter 10, fig:wav-tone. A tone with its amplitude, its period and its phase."""

import math

from _f1_10 import FIRST, SECOND, SUM, TURN, span

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

NU, PHI = 0.440, 1.0          # swings per ms, radians
CREST = 1 / NU - PHI / (TURN * NU)
assert round(1 / NU, 2) == 2.27


@figure("f1-10-tone", size=(WIDE, 2.7), kind="graph",
        alt="A cosine curve against the time in milliseconds, from 0 to 5. An upright arrow from the middle line to a crest is marked s zero. "
            "A level arrow from one crest to the next is marked one swing, 2.27 ms. A point marks the value at the start, a little "
            "after a crest, and the angle phi is written there.")
def tone(c):
    f = ph.Frame(c, (0, 5), (-1, 1), box=(0, 0, 10.4, 4.0))
    f.axes("t", "s", "ms", "", xticks=range(6), yticks=(-1, 0, 1), yticklabels=("-s_0", "0", "s_0"), xat=0, over=(0.3, 0.75))
    c.curve(f.fn(lambda t: math.cos(TURN * NU * t + PHI), n=300), color=FIRST, width=1.5)
    c.arrow(f(CREST, 0), f(CREST, 1), color=SECOND, both=True, width=1.0)
    c.text(f(CREST, -0.32), "amplitude", pos="center", gap=0, color=SECOND)
    span(c, f(CREST, 1.14), f(CREST + 1 / NU, 1.14), "one swing, 1/ν = 2.27 ms")
    c.point(f(0, math.cos(PHI)), color=SUM, r=3)
    c.text(f(0.08, 0.8), "phase φ at the start", pos="right", gap=0, color=SUM)
    c.view(-0.9, 11.6, -0.35, 5.2)
