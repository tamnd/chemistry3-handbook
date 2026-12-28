"""T6, Chapter 1, opening. One litre of a pot and one litre of pipe, with the same stream."""

from _t6 import LINE, TANK, TUBE, page, panel, says, words
from _t6_01 import FULL, figure, hundred, tank_x, tube_x
from _vessels import coil, tank

H = 3.55
POT, PIPE_ = round(100 * tank_x(2)), round(100 * tube_x(2))
assert (POT, PIPE_) == (67, 86)


@figure("t6-01-opening-pot-and-pipe", size=(FULL, H), kind="drawing",
        alt="Two rows. Above, a stream goes through a stirred pot of one litre, and of a hundred molecules in the outlet 67 have reacted. Below, the same stream goes through one litre of thin pipe that is laid in bends, and of a hundred molecules in its outlet 86 have reacted.")
def way(c):
    page(c, FULL, H)
    words(c, 11.75, 8.6, "a hundred at the outlet", colour="mutedtext")
    panel(c, 0.1, 4.55, 9.6, 8.9, None, TANK)
    panel(c, 0.1, 0.1, 9.6, 4.4, None, TUBE)
    t = tank(c, 5.0, 5.1, w=2.3, h=2.1, reach=1.5)
    words(c, 2.0, 6.0, ["a pot", "one litre"], colour=TANK)
    a, b = coil(c, 3.2, 3.35, w=3.6, turns=4, gap=0.62, thick=9)
    c.arrow((1.3, a[1]), (3.05, a[1]), width=1.3)
    c.arrow((3.05, b[1]), (1.5, b[1]), width=1.3)
    words(c, 8.25, 2.42, ["a pipe", "one litre"], colour=TUBE)
    c.path([(t["out"][0] + 0.1, t["out"][1]), (10.2, t["out"][1])], color=LINE, width=0.8, dash="dotted")
    hundred(c, 10.5, 5.5, POT)
    words(c, 11.7, 5.1, f"{POT} have reacted", colour=TANK)
    hundred(c, 10.5, 1.05, PIPE_)
    words(c, 11.7, 0.65, f"{PIPE_} have reacted", colour=TUBE)
    says(c, 9.4, 0.4, "computed, first order")
