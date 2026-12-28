"""T6, Chapter 5, fig:hys-flow-instead-of-feed. The same tank with a feed of 300 K, when only the flow changes."""

import math

from _t6 import LINE, MADE, REMOVED, mark, page, plot, says, words
from _t6_05 import RISE, TAU, same, speed, tag, zeros

from chb.figlib import FULL, figure

def flow(t):
    """The flow, in units of ours, that belongs to a steady temperature for a feed of 300 K."""
    x = (t - 300) / RISE
    return speed(t) * TAU * (1 - x) / x


def sees(t):
    return math.log10(flow(t))


H1, H2 = zeros(lambda t: flow(t * (1 + 1e-7)) - flow(t), 302, 418)
same(flow(H1), 0.315, 3)
same(flow(H2), 6.2, 1)
LO, HI = zeros(lambda t: flow(t) - 20, 300.02, 302)[0], zeros(lambda t: flow(t) - 0.1, 402, 419.99)[0]
LAND = zeros(lambda t: flow(t) - flow(H1), 402, 419.99)[0]


@figure("t6-05-flow-instead-of-feed", size=(FULL, 3.1), kind="graph",
        alt="The temperature of the tank against the flow, in units of our usual flow, on an axis with equal steps for equal "
            "factors. A red upper road runs from slow flows to 6.2 times the usual flow and falls down there. A blue lower road "
            "runs from fast flows down to 0.31 times the usual flow and jumps up there. A dashed piece joins the two edges.")
def views(c):
    page(c, FULL, 3.1)
    at = plot(c, (1.7, 1.4, 9.4, 6.5), (-1, math.log10(20)), (290, 440), (-1, math.log10(0.3), 0, math.log10(3), 1), (300, 340, 380, 420), "flow, our usual flow is 1", "temperature of the tank, K", tick=lambda u: f"{10 ** u:.2g}")
    def piece(t0, t1, ink, width=2.4, dash="solid"):
        c.path([at(sees(t0 + (t1 - t0) * i / 300), t0 + (t1 - t0) * i / 300) for i in range(301)], color=ink, width=width, dash=dash)
    piece(LO, H1, REMOVED)
    piece(H1, H2, LINE, 1.4, "dashed")
    piece(H2, HI, MADE)
    c.arrow(at(sees(H1), H1 + 2), at(sees(H1), LAND - 2), color=MADE, width=1.8)
    c.arrow(at(sees(H2), H2 - 2), at(sees(H2), 302), color=REMOVED, width=1.8)
    for t in (H1, H2):
        mark(c, *at(sees(t), t), "ink", r=0.09)
    tag(c, at(sees(H1), 388), ["slow flow:", "it lights"], dx=0.15, pos="right", colour=MADE)
    tag(c, at(sees(H2), 350), ["fast flow:", "it is", "blown out"], dx=0.15, pos="right", colour=REMOVED)
    words(c, 9.8, at(0, 420)[1], ["lights below", "a third of the flow"], pos="right", colour=MADE)
    words(c, 9.8, at(0, 375)[1], ["goes out above", "six times the flow"], pos="right", colour=REMOVED)
    says(c, 13.2, 0.35, "computed, an invented tank")
