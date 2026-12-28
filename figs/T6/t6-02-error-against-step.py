"""T6, Chapter 2, fig:rfd-error-against-step. Noise and bend of a short step for a second-order reaction with an error of 1 percent in each reading, and both together."""

import math

from _t6 import GREY, TANK, WRONG, curve, mark, page, plot, says, words
from _t6_02 import bend, noise, same

from chb.figlib import FULL, figure


@figure("t6-02-error-against-step", size=(FULL, 3.4), kind="graph",
        alt="A graph of the error of a rate in percent against the step from 0 to 60 percent of conversion. The noise falls like "
            "one over the step, from 28 to 2 percent. The bend rises slowly at first and then fast to 18 percent. The sum has its "
            "lowest place at a step of 30 percent with 5.6 percent. A grey line marks 8 percent.")
def views(c):
    page(c, FULL, 3.4)
    at = plot(c, (1.4, 1.75, 12.6, 7.1), (0, 60), (0, 30), (0, 10, 20, 30, 40, 50, 60), (0, 5, 10, 15, 20, 25, 30), "conversion in the step, percent", "error of the rate, percent")
    no, be = lambda x: 100 * noise(x / 100), lambda x: -100 * bend(x / 100, 2)
    both = lambda x: math.hypot(no(x), be(x))
    best = min(range(50, 600), key=lambda i: both(i / 10)) / 10
    assert abs(best - 30) < 1
    same(both(best), 5.6, 1)
    c.segment(at(0, 8), at(60, 8), color=GREY, width=1.0)
    curve(c, at, no, 100 * math.sqrt(2) / 30, 60, colour=TANK, dash="dashed", width=1.5)
    curve(c, at, be, 1, 60, colour=WRONG, width=1.5, dash="dotted")
    curve(c, at, both, 4.75, 60, colour="ink", width=1.9)
    mark(c, *at(best, both(best)))
    words(c, *at(43.5, 1.3), "noise (dashed)", pos="right", colour=TANK)
    words(c, *at(33, 1.4), "bend (dotted)", pos="center", colour=WRONG)
    words(c, *at(30, 11.0), "both together")
    says(c, 13.2, 0.35, "computed for order 2 and an error of 0.01")
