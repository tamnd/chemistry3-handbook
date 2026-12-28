"""T6, Chapter 7, section 4. E(t) of the layered flow beside that of a tube and a tank."""

from _t6 import REAL, TANK, TUBE, curve, page, plot, says, under, words
from _t6_07 import FULL, figure, layer_e, layer_f, same, tanks_e

H = 2.9
same(layer_f(1), 0.75, 9)


@figure("t6-07-layered-curve", size=(FULL, H), kind="graph",
        alt="E of t for the flow in layers. Nothing comes before one half of the space time. Then the curve jumps to four and falls, first fast and then slowly. Three quarters of the area lie before one. For comparison the curve of the tank starts at one and falls slowly, and the tube has its needle at one.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.3, 1.4, 12.4, 6.0), (0, 3), (0, 4.4), (0, 0.5, 1, 1.5, 2, 2.5, 3), (0, 1, 2, 3, 4), r"time in units of $\tau$", r"$\tau E(t)$")
    under(c, at, layer_e, 0.5, 1, REAL, share=0.7)
    c.path([at(0, 0), at(0.5, 0), at(0.5, 4)], color=REAL, width=2.2)
    curve(c, at, layer_e, 0.5, 3, colour=REAL, width=2.4)
    curve(c, at, lambda x: tanks_e(1, x), 0, 3, colour=TANK, width=1.4, dash="dashed")
    c.segment(at(1, 0), at(1, 4.2), color=TUBE, width=2.0, dash="dashed")
    words(c, *at(1.03, 4.0), "the tube", pos="right", colour=TUBE)
    words(c, *at(0.04, 1.35), "the tank", pos="right", colour=TANK)
    words(c, *at(0.75, 0.75), "75")
    words(c, *at(1.35, 2.0), ["in layers: 75 of 100 are out", "before one space time is over"], pos="right")
    c.segment(at(1.32, 1.8), at(0.82, 1.4), color=REAL, width=0.9)
    says(c, 13.3, 0.3, "computed")
