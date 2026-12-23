"""O1, Chapter 11, fig:cjg-problem-time. A computed curve of the share of the near product against the time, for a problem."""

import math

import numpy as np
from _o1_11 import FIRST, page, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.75
START, REST, HALF = 72.0, 24.0, 3.0            # percent, percent, hours: invented for the problem, and the problem says so


def share(t):
    return REST + (START - REST) * math.exp(-math.log(2) * t / HALF)


assert [round(share(t)) for t in (0, 3, 6, 9, 12, 24)] == [72, 48, 36, 30, 27, 24]


@figure("o1-11-problem-ratio-time", size=(FULL, H), aspect="auto", kind="graph",
        alt="The share of the near product in percent against the time in hours. It begins at 72, is 48 after 3 hours, 36 after 6 hours, 30 after 9 hours, 27 "
            "after 12 hours, and stays at 24 after a day.")
def ratio_time(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 24), (0, 80), box=(1.5, 1.35, 12.9, 6.1))
    for v in range(0, 81, 20):
        words(c, 1.28, f(0, v)[1], str(v), pos="left")
        c.segment(f(0, v), f(24, v), color="muted", width=0.35)
    for t in range(0, 25, 3):
        c.segment(f(t, 0), f(t, 80), color="muted", width=0.35)
        words(c, f(t, 0)[0], 1.0, str(t))
    c.path([(1.5, 6.2), (1.5, 1.35), (13.0, 1.35)], color="ink", width=0.9)
    words(c, 7.2, 0.4, "time in hours", "mutedtext")
    words(c, 12.9, 6.5, "share of the near product in percent", "mutedtext", "left")
    ts = np.linspace(0, 24, 150)
    c.path([tuple(f(t, share(t))) for t in ts], color=FIRST, width=1.8)
