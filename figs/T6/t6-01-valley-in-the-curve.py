"""T6, Chapter 1, section 5. The curve of a reaction that makes its own helper has a valley."""

from _t6 import REAL, TANK, TUBE, block, curve, mark, page, plot, root, says, under, words
from _t6_01 import BEST, FULL, OWN, figure, same, tank_need, tube_need

H = 3.1


@figure("t6-01-valley-in-the-curve", size=(FULL, H), kind="graph",
        alt="The curve of c zero over r for a reaction that makes its own helper. It falls steeply from above, has its lowest value of 4.0 at 50 percent, and rises again. For half conversion the blue rectangle of the tank has the area 2.0 and the orange area of the tube, which goes high up at the left, has 4.6.")
def way(c):
    page(c, FULL, H)
    top = 14
    at = plot(c, (1.6, 1.4, 9.6, 6.7), (0, 1), (0, top), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 4, 8, 12), "conversion", r"$c_0/r$, in units of $1/(kC)$")
    start = root(lambda x: OWN(x) - top, 0.001, 0.4)
    under(c, at, lambda x: min(OWN(x), top), 0, 0.5, TUBE, share=0.6, n=300)
    block(c, at, 0, 0.5, OWN(0.5), TANK, share=0.6, width=1.8)
    curve(c, at, OWN, start, 0.922, colour=REAL, width=2.2, n=300)
    mark(c, *at(BEST, OWN(BEST)), "ink")
    same(tank_need(OWN, 0.5), 1.98, 2)
    same(tube_need(OWN, 0.5), 4.62, 2)
    words(c, *at(0.25, 1.9), ["tank to half:", "2.0"], colour=TANK)
    words(c, *at(0.52, 9.3), ["tube to half:", "the block and the", "whole hill on it, 4.6"], colour=TUBE)
    words(c, *at(0.5, 13.0), "this side begins at 100", colour=REAL)
    c.arrow(at(0.265, 13.0), at(0.09, 13.3), width=1.0, color="mutedtext")
    c.segment(at(0.3, 9.0), at(0.11, 7.6), color=TUBE, width=0.8)
    words(c, *at(BEST + 0.02, 3.1), "the fastest mixture", pos="right")
    says(c, 13.3, 7.4, "computed, invented reaction")
