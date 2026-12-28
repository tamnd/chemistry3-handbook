"""T6, Chapter 4, section 3. The same bed with other inlets: below some temperature it does not get going."""

# names
from _t6 import LINE, MADE, page, says, words
from _t6_04 import chart, end, reach

from chb.figlib import FULL, figure
# end

H = 3.35


@figure("t6-04-cold-bed-sleeps", size=(FULL, H), kind="graph",
        alt="Conversion at the outlet of one bed against the temperature at its inlet. The dashed line is the limit from the equilibrium: it falls slowly from 0.985 at 200 degrees to 0.915 at 400. The bed itself gives next to nothing below 225 degrees, climbs steeply between 250 and 290 degrees, touches the limit at about 295 degrees and then falls with it.")
def way(c):
    page(c, FULL, H)
    at = chart(c, (1.7, 1.4, 11.0, 7.2), ts=(200, 400), tt=(200, 225, 250, 275, 300, 325, 350, 375, 400), xlabel="temperature at the inlet, °C")
    ts = [200 + 2.5 * i for i in range(81)]
    c.path([at(t, end(t)[1]) for t in ts], color=LINE, width=1.6, dash="dashed")
    c.path([at(t, reach(t, 1.0, 600)) for t in ts], color=MADE, width=2.6)
    words(c, *at(204, 0.86), ["limit of a bed", "without end"], pos="right")
    words(c, *at(203, 0.13), "asleep", pos="right", colour=MADE)
    words(c, *at(278, 0.55), "wakes up", pos="right", colour=MADE)
    words(c, *at(318, 0.83), "too warm: the limit falls", pos="right", colour=MADE)
    says(c, 13.35, 0.4, "computed, invented speed")
