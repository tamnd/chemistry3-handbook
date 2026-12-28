"""T6, Chapter 4, section 6. For each conversion the temperature with the highest rate: a line below the equilibrium curve."""

# names
from _t6 import MADE, RIGHT, mark, page, says, words
from _t6_04 import FIRST_T, FIRST_X, RISE, best, chart, limit, rate, same, warm_where

from chb.figlib import FULL, figure
# end

H = 3.45


@figure("t6-04-best-road", size=(FULL, H), kind="graph",
        alt="The enlarged top of the map, conversion 0.90 to 1. The dark curve is the equilibrium. Left of it runs a green line, the temperature of the highest rate: 487 degrees at 0.90, 394 at 0.95, 262 at 0.99. At the crossing at 415 degrees the first bed stands on the dark curve, far from the green line.")
def way(c):
    page(c, FULL, H)
    at = chart(c, (1.9, 1.4, 10.4, 7.5), ts=(200, 550), xs=(0.90, 1.0), tt=(200, 250, 300, 350, 400, 450, 500, 550), xx=(0.90, 0.92, 0.94, 0.96, 0.98, 1.0), digits=2)
    limit(c, at, 200, warm_where(0.90), width=2.0)
    xs = [0.90 + 0.0965 * i / 60 for i in range(61)]
    c.path([at(best(x), x) for x in xs if best(x) >= 200], color=RIGHT, width=2.8)
    for x, t in ((0.90, 487), (0.95, 394), (0.99, 262)):
        same(best(x), t, 0)
        assert rate(best(x), x) > max(rate(best(x) - 4, x), rate(best(x) + 4, x))
        mark(c, *at(best(x), x), RIGHT, r=0.09)
        words(c, at(best(x), x)[0] - 0.2, at(0, x)[1] - (0.02 if x > 0.9 else -0.28), f"{t} °C", pos="left", colour=RIGHT)
    c.path([at(300 + RISE * 0.90, 0.90), at(FIRST_T, FIRST_X)], color=MADE, width=1.6)
    mark(c, *at(FIRST_T, FIRST_X), "ink")
    words(c, *at(450, 0.965), ["equilibrium:", "the rate is zero"], pos="right")
    words(c, *at(205, 0.932), ["the best", "temperature"], pos="right", colour=RIGHT)
    words(c, *at(404, 0.912), "first bed", pos="left", colour=MADE)
    says(c, 13.35, 0.4, "computed, invented speed")
