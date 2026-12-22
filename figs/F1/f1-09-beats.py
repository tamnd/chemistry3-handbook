"""F1, Chapter 9, fig:eig-beats. The places of the two pendulums for 70 s, and the two moments when one of them rests."""

import numpy as np

from _f1_09 import FIRST, MEET, SECOND, swing

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-09-beats", size=(FULL, 2.7), kind="graph",
        alt="Two curves against the time from 0 to 70 seconds, one above the other. The first pendulum starts with swings of 6 centimetres, "
            "which shrink to nothing at 33 seconds and grow again. The second one starts at rest, has its largest swings at 33 seconds "
            "and rests again at 65 seconds.")
def beats(c):
    t = np.linspace(0, 70, 2801)
    for x, base, colour, words in zip(swing(t), (3.1, 0.0), (FIRST, SECOND), ("first", "second"), strict=True):
        f = ph.Frame(c, (0, 70), (-6.5, 6.5), box=(0, base, 11.6, base + 2.5))
        f.axes("", "", xticks=(0, 10, 20, 30, 40, 50, 60, 70), yticks=(-6, 0, 6), over=0.15,
               xticklabels=("",) * 8 if base else None)
        c.path([f(a, b) for a, b in zip(t, x, strict=True)], color=colour, width=0.8)
        c.text((11.75, base + 1.25), words, pos="right", gap=0, color=colour)
    for s, y0, y1 in ((MEET / 2, 4.35, 1.25), (MEET, 1.25, 4.35)):
        c.path([(s / 70 * 11.6, y0), (s / 70 * 11.6, y1)], color="muted", width=0.7, dash="dashed")
    c.text((5.8, -0.75), "time (s)", pos="center", gap=0)
    c.text((0.15, 5.85), "place (cm)", pos="right", gap=0)
    c.view(-0.7, 13.1, -1.0, 6.1)


a, b = swing(MEET / 2)
assert abs(a) < 0.02 and round(abs(b)) == 6
