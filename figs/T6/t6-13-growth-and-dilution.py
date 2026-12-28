"""T6, Chapter 13, section 4. Where growth meets the flow."""

from _t6 import GREY, LINE, TANK, WRONG, curve, mark, page, plot, says, words
from _t6_13 import LIVE, growth, left
from _vessels import tank

from chb.figlib import FULL, figure

H = 2.7


@figure("t6-13-growth-and-dilution", size=(FULL, H), kind="graph",
        alt="The growth rate against the leftover food. The curve rises steeply and bends over to a ceiling at 0.50 per hour. A level blue line at 0.40 per hour meets it at 0.40 grams per litre: there the tank is steady. Left of the point the cells are carried off, right of it they become more. A dashed line at 0.55 lies above the ceiling and never meets the curve.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.35, 10.0, 5.6), (0, 1.4), (0, 0.6), (0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4), (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6), "food left in the tank, g/L", "rate, 1/h", grid=True)
    curve(c, at, growth, 0, 1.4, colour=LIVE, width=2.4)
    c.segment(at(0, 0.4), at(1.4, 0.4), color=TANK, width=1.8)
    c.segment(at(0, 0.55), at(1.4, 0.55), color=WRONG, width=1.6, dash="dashed")
    mark(c, *at(0.4, 0.4), "ink", r=0.11)
    c.segment(at(0.4, 0), at(0.4, 0.4), color=GREY, width=1.0, dash="dotted")
    words(c, 10.15, at(0, growth(1.4))[1], "growth of the cells", pos="right", colour=LIVE)
    words(c, 10.15, at(0, 0.4)[1], "flow 0.40: steady", pos="right", colour=TANK)
    words(c, 10.15, at(0, 0.55)[1] + 0.06, "flow 0.55: washout", pos="right", colour=WRONG)
    c.arrow(at(0.12, 0.13), at(0.3, 0.13), color=LINE, width=1.4)
    c.arrow(at(0.85, 0.25), at(0.5, 0.25), color=LINE, width=1.4)
    words(c, *at(0.92, 0.25), ["more cells:", "the food falls"], pos="right")
    words(c, *at(0.44, 0.13), "fewer cells: the food rises", pos="right")
    says(c, 13.35, 0.2, "model with invented cells")
