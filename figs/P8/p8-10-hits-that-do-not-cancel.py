"""P8, Chapter 10, fig:stl-hits. Three moments of one grain."""

import math
import random

from _p8_10 import GRAIN, RED, WATER, arrow, page, says, tint, words

from chb.figlib import figure


@figure("p8-10-hits-that-do-not-cancel", size=(5.3, 3.0), kind="particles",
     alt="Three pictures of one grain side by side. Around it eight arrows of slightly different length point inward. Below each picture a thick arrow shows the sum. It points in another direction each time and has another length.")
def hits_that_do_not_cancel(c):
    page(c, 5.3, 3.0)
    rng = random.Random(21)
    for i in range(3):
        X, Y = 2.4 + 4.3 * i, 4.4
        c.circle((X, Y), 0.75, fill=tint(GRAIN, 0.6), color=GRAIN, width=1.1)
        sx = sy = 0.0
        for k in range(8):
            a = k * math.pi / 4 + math.pi / 8
            s = 0.72 + 0.22 * rng.gauss(0, 1)
            sx, sy = sx - s * math.cos(a), sy - s * math.sin(a)
            c.path([(X + (0.82 + s) * math.cos(a), Y + (0.82 + s) * math.sin(a)), (X + 0.82 * math.cos(a), Y + 0.82 * math.sin(a))], color=WATER, width=1.6, arrow="->")
        k = 3.0
        arrow(c, (X - k * sx / 2, 1.45 - k * sy / 2), (X + k * sx / 2, 1.45 + k * sy / 2), RED, 3.0)
        words(c, X, 6.95, ("first moment", "a little later", "later again")[i])
        words(c, X, 0.65, "what is left, drawn larger", size="small")
    says(c, 13.2, 0.1, "simulated")
