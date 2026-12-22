"""F4, Chapter 11, fig:han-wheel. A steering wheel: the lowest group is the column, and the other three are on the rim."""

import math

import numpy as np
from _f4_06 import polar
from _f4_11 import BAD, GOOD, PLACE, around, badge, note, page, turns

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f4-11-lowest-away", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Left: a steering wheel from the side, with the group of rank 4 at the far end of its column and an eye in front. Middle and "
            "right: two wheels from the front with 1, 2 and 3 on the rim. In the first the way from 1 over 2 to 3 goes with the clock and "
            "the letter is R. In the second it goes against the clock and the letter is S.")
def lowest_away(c):
    page(c, FULL, 2.2)
    # from the side: the wheel is a thin oval, the column goes away from the eye
    o = np.array([2.3, 3.2])
    c.segment(o, o + (1.75, -0.35), color="#8A93A0", width=5)
    t = np.linspace(0, 2 * math.pi, 80)
    c.path([o + (0.42 * math.cos(a), 1.35 * math.sin(a)) for a in t], closed=True, color="#3A3D42", width=4)
    for a in (90, 215, 325):
        q = o + (0.42 * math.cos(math.radians(a)), 1.35 * math.sin(math.radians(a)))
        c.segment(o, q, color="#3A3D42", width=2.4)
    for n, a in ((1, 90), (2, 325), (3, 215)):
        badge(c, o + (0.42 * math.cos(math.radians(a)), 1.35 * math.sin(math.radians(a))), n, 0.22)
    c.circle(o, 0.14, n=30, fill="#3A3D42", color=None)
    badge(c, o + (1.95, -0.39), 4, 0.22)
    c.path([(0.25, 3.2), (0.55, 3.38), (0.85, 3.2), (0.55, 3.02)], closed=True, fill="white", width=0.8)
    c.circle((0.62, 3.2), 0.09, n=24, fill="ink", color=None)
    note(c, (2.4, 0.95), "from the side")
    note(c, (2.4, 0.45), "4 is the far end of the column")
    for x, ways, want, words in ((7.0, (90, 330, 210), "R", "with the clock"), (11.2, (90, 210, 330), "S", "against the clock")):
        p = np.array([x, 3.2])
        assert turns([(*polar(a, 0.943), 0.333) for a in ways] + [(0, 0, -1)]) == want
        c.circle(p, 1.35, n=90, fill="white", color="#3A3D42", width=4)
        for a in ways:
            c.segment(p, p + polar(a, 1.35), color="#3A3D42", width=2.4)
        c.circle(p, 0.2, n=30, fill=PLACE[4], color="white", width=0.6)
        around(c, p, ways, want == "R", 0.72)
        for n, a in enumerate(ways, 1):
            badge(c, p + polar(a, 1.35), n, 0.22)
        c.text((x, 1.0), rf"\strut \emph{{\textbf{{{want}}}}}", color=GOOD if want == "R" else BAD)
        note(c, (x, 0.45), words)
