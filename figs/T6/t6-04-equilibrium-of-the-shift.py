"""T6, Chapter 4, section 3. The equilibrium of the water-gas shift for the gas of the beds."""

# names
from _t6 import LINE, mark, page, says, words
from _t6_04 import chart, far, limit, same

from chb.figlib import FULL, figure
# end

H = 3.2


@figure("t6-04-equilibrium-of-the-shift", size=(FULL, H), kind="graph",
        alt="A falling curve in the map of temperature and conversion. At 200 degrees 99.8 percent of the carbon monoxide have reacted at equilibrium, at 300 degrees 98.8, at 400 degrees 96.3 and at 500 degrees 92.0. Below the curve the reaction runs forward. Above it, it runs back.")
def way(c):
    page(c, FULL, H)
    at = chart(c, (1.9, 1.4, 11.4, 6.9), xs=(0.86, 1.0), xx=(0.88, 0.90, 0.92, 0.94, 0.96, 0.98, 1.0), digits=2)
    limit(c, at, width=2.6)
    for t, x in ((200, 0.998), (300, 0.988), (400, 0.963), (500, 0.920)):
        same(far(t), x, 3)
        mark(c, *at(t, far(t)), LINE)
        if t > 200:
            words(c, at(t, 0)[0] + 0.12, at(t, far(t))[1] + 0.3, f"{x:.3f}", pos="right")
    c.arrow(at(290, 0.905), at(290, 0.935), color=LINE, width=1.6)
    words(c, *at(297, 0.918), "forward: more hydrogen", pos="right")
    c.arrow(at(455, 0.985), at(455, 0.962), color=LINE, width=1.6)
    words(c, *at(449, 0.985), "back", pos="left")
    says(c, 13.35, 0.4, "computed")
