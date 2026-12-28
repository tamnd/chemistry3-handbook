"""T6, Chapter 8, Section 2. A row of 1.6 tanks between one tank and two."""

from _t6 import TANK, curve, page, plot, says, words
from _t6_08 import BAG, FULL, figure, tanks_e

H = 2.75


@figure("t6-08-half-a-tank", size=(FULL, H), kind="graph",
        alt="Three curves with the same mean. One tank starts at one and falls. Two tanks start at zero and rise slowly to a low hill. The row of 1.6 tanks starts at zero too, climbs steeply, has its top earlier and a little higher, and then lies between the two.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.75, 11.2, 5.4), (0, 2.5), (0, 1.05), (0, 0.5, 1, 1.5, 2, 2.5), (0, 0.5, 1), "time in units of the mean", "$\\tau E$")
    curve(c, at, lambda x: tanks_e(1, x), 0, 2.5, TANK, width=1.6, dash="dashed")
    curve(c, at, lambda x: tanks_e(2, x), 0, 2.5, TANK, width=1.6)
    curve(c, at, lambda x: tanks_e(1.6, x), 0, 2.5, BAG, width=2.6, n=400)
    words(c, 2.35, 5.2, "1 tank", pos="right", colour=TANK)
    x, y = at(0.62, tanks_e(1.6, 0.62))
    c.segment((x, y + 0.08), (x + 0.75, y + 0.85), color=BAG, width=0.9)
    words(c, x + 0.85, y + 0.95, "1.6 tanks", pos="right", colour=BAG)
    x, y = at(1.05, tanks_e(2, 1.05))
    c.segment((x, y + 0.08), (x + 0.75, y + 0.65), color=TANK, width=0.9)
    words(c, x + 0.85, y + 0.75, "2 tanks", pos="right", colour=TANK)
    says(c, 13.3, 0.3, "computed, all three with the same mean")
