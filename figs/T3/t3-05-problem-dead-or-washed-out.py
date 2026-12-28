"""T3, Chapter 5, fig:cbr-problem-leaked. Two workshops with the same loss, and a test in which the grains are taken out."""

import math

from _t3 import GONE, GREY, MASS, page, says, words
from _t3_05 import Paper, bar, beside

from chb.figlib import figure


@figure("t3-05-problem-dead-or-washed-out", size=(5.3, 3.0), kind="graph", aspect="auto",
     alt="Two graphs. Left the work of batches 1 to 6, the same for A and B: 100, 80, 64, 51, 41 and 33 percent. Right the product against the time for 90 minutes. Both rise to 40 percent in 30 minutes, when the grains are taken out. Then A goes on rising to 62 percent, and B stays at 40.")
def leaked(c):
    page(c, 5.3, 3.0)
    p = Paper(c, (1.2, 5.7), (1.4, 6.0), (0.4, 6.6), (0, 100))
    p.left((0, 50, 100), "work of the batch, percent")
    p.bottom(range(1, 7), "batch")
    for n in range(1, 7):
        v = 100 * 0.8 ** (n - 1)
        q = p.at(n, 0)
        bar(c, q[0] - 0.24, q[1], 0.48, v * 4.6 / 100, MASS)
    words(c, 4.4, 5.4, "A and B")
    p = Paper(c, (7.4, 12.6), (1.4, 6.0), (0, 90), (0, 100))
    p.left((0, 50, 100), "product, percent")
    p.bottom((0, 30, 60, 90), "minutes")
    rise = 0.0170275
    a = 0.40
    c.path([p.at(t, 100 * (1 - math.exp(-rise * t))) for t in range(0, 31)], color="ink", width=2.0)
    end = 1 - (1 - a) * math.exp(-rise * 0.45 * 60)
    c.path([p.at(t, 100 * (1 - (1 - a) * math.exp(-rise * 0.45 * (t - 30)))) for t in range(30, 91, 2)], color=GONE, width=2.0)
    c.segment(p.at(30, 40), p.at(90, 40), color=MASS, width=2.0, dash="dashed")
    c.segment(p.at(30, 0), p.at(30, 85), color=GREY, width=1.0, dash="dotted")
    beside(c, p.at(30, 85), "grains out", "right", 0.12, color=GREY)
    beside(c, p.at(90, 100 * end), "A", "right", 0.15, color=GONE)
    beside(c, p.at(90, 40), "B", "right", 0.15, color=MASS)
    says(c, 13.2, 7.1, "invented")
