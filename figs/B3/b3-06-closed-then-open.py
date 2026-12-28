"""B3, Chapter 6, fig:trx-closed-open. The road to the start as a sketch: bound to the closed helix, open, beginning to write. The heights are not measured."""

from _b3 import GREY, page
from _b3_01 import words
from _b3_06 import MACHINE, curve, lane, polymerase
from chb.figlib import FULL, figure


@figure("b3-06-closed-then-open", size=(FULL, 2.7), aspect="auto", kind="energy-profile",
        alt="A curve of energy with three valleys and two hills. On the left the machine is free, then it lies in a valley on the closed helix. A higher hill follows, then a deeper valley with the open helix, and then the curve goes down in steps while the message grows. Small drawings show the closed and the open helix.")
def closed_then_open(c):
    page(c, FULL, 2.7)
    c.arrow((0.6, 0.6), (0.6, 6.5), color="ink", width=1.0)
    words(c, 0.75, 6.4, "energy", "right")
    pts = [(0.8, 4.6), (1.8, 4.6), (2.9, 5.0), (4.2, 3.4), (5.4, 3.5), (6.7, 5.4), (8.1, 2.9), (9.2, 2.7), (10.1, 3.2), (10.8, 2.2), (11.5, 2.6), (12.1, 1.6), (12.7, 2.0), (13.2, 1.0)]
    curve(c, pts, MACHINE, 2.4)
    for x, y, t in ((1.35, 4.1, "free"), (4.7, 2.75, "closed"), (8.7, 2.1, "open"), (11.4, 0.9, "writing")):
        words(c, x, y, t)
    polymerase(c, 4.75, 1.4, 1.9, 1.35)
    lane(c, 3.3, 6.2, 1.4, half=0.12, width=2.2)
    polymerase(c, 8.7, 0.95, 1.9, 1.45)
    lane(c, 7.25, 10.15, 0.95, (7.95, 9.45), half=0.12, wide=0.38, width=2.2)
    words(c, 6.7, 5.8, "the strands part", colour=GREY)
