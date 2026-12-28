"""T6, Chapter 2, fig:rfd-problem-four-temperatures. Four constants as ln k against 1000/T: 0.0040, 0.0110, 0.0220 and 0.0540 per minute at 300, 310, 320 and 330 K."""

import math

from _t6 import page, plot, ring, says, words

from chb.figlib import FULL, figure


@figure("t6-02-problem-four-temperatures", size=(FULL, 3.3), kind="graph",
        alt="Four open rings on the axes of Arrhenius. The logarithm of k falls from minus 2.9 at 330 K on the left to minus 5.5 at "
            "300 K on the right. The two middle rings are closer in height than the outer steps.")
def views(c):
    page(c, FULL, 3.3)
    at = plot(c, (1.6, 1.5, 12.6, 6.4), (3.0, 3.36), (-6, -2.5), (3.0, 3.1, 3.2, 3.3), (-6, -5, -4, -3), "1000/T, with T in kelvins", "", grid=True, tick=lambda u: f"{u:.1f}", ytick=lambda v: str(v).replace("-", "−"))
    y = 6.4
    c.segment((1.6, y), (12.6, y), width=0.8)
    for T, k in ((300, 0.0040), (310, 0.0110), (320, 0.0220), (330, 0.0540)):
        p = at(1000 / T, -2.5)
        c.segment(p, (p[0], y + 0.1), width=0.8)
        words(c, p[0], y + 0.32, f"{T} K")
        ring(c, *at(1000 / T, math.log(k)))
    words(c, 1.35, 7.35, "ln k, with k in 1/min", pos="right", colour="mutedtext")
    says(c, 13.2, 0.35, "invented constants")
