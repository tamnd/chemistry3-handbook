"""T3, Chapter 5, fig:cbr-hills. One high hill, and three low ones, between the same two ends."""

from _t3 import GREY, ROUND, STRUT, page, says, words
from _t3_05 import beside, road

from chb.figlib import figure


@figure("t3-05-hill-with-and-without", size=(5.3, 2.9), kind="energy-profile", aspect="auto",
     alt="Energy against the way of the reaction. A grey dashed line goes over one high hill. A violet line goes over three low hills with two shallow valleys. Both begin at the same height on the left and end at the same lower height on the right.")
def hills(c):
    page(c, 5.3, 2.9)
    c.path([(1.2, 6.6), (1.2, 0.9), (12.9, 0.9)], color="ink", width=0.8)
    c.arrow((1.2, 6.3), (1.2, 6.75), width=0.8)
    c.arrow((12.6, 0.9), (13.0, 0.9), width=0.8)
    beside(c, (1.2, 6.95), "energy", "right", 0.0)
    c.text((12.9, 0.55), STRUT + "way of the reaction", pos="left", gap=0)
    a, b = (2.4, 2.9), (11.4, 1.6)
    road(c, [a, (6.9, 6.2), b], GREY, 1.6, dash="dashed")
    road(c, [a, (4.0, 3.9), (5.4, 2.7), (6.9, 3.8), (8.2, 2.3), (9.6, 3.2), b], ROUND, 2.0)
    for q, t in ((a, "start"), (b, "end")):
        c.segment((q[0] - 0.7, q[1]), (q[0], q[1]) if q is a else (q[0] + 0.7, q[1]), color="ink", width=1.6)
        words(c, q[0] + (-0.35 if q is a else 0.35), q[1] - 0.35, t)
    beside(c, (8.0, 5.8), "without help: one high hill", "right", 0.0, color=GREY)
    beside(c, (9.9, 3.7), "with a catalyst", "right", 0.0, color=ROUND)
    says(c, 13.2, 6.95, "invented heights")
