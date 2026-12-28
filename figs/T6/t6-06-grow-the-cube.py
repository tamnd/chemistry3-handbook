"""T6, Chapter 6, fig:rwy-grow-the-cube. Heat made and heat that the wall takes for each litre, against the edge of a cube."""

from _t6 import MADE, REMOVED, curve, page, plot, says, words
from _t6_06 import hoop, same, takes

from chb.figlib import FULL, figure


@figure("t6-06-grow-the-cube", size=(FULL, 3.0), kind="graph",
        alt="A graph against the edge of a cube from 5 to 100 centimetres. The heat made in each litre is a flat red line at 10 "
            "watts. The blue curve is what the wall takes from each litre when the content is 20 degrees warmer. It falls from 24 "
            "watts at 5 centimetres through 12 at 10 centimetres to 1.2 at 100 centimetres and crosses the red line at 12 "
            "centimetres.")
def views(c):
    page(c, FULL, 3.0)
    at = plot(c, (1.5, 1.6, 9.4, 6.2), (0, 100), (0, 25), (0, 20, 40, 60, 80, 100), (0, 5, 10, 15, 20, 25), "edge of the cube, cm", "for each litre, W")
    f = lambda a: 20 * takes(a)
    curve(c, at, f, 4.85, 100, colour=REMOVED, width=2.2, n=300)
    c.path([at(0, 10), at(100, 10)], color=MADE, width=2.4)
    words(c, at(62, 10)[0], at(0, 10)[1] + 0.3, "heat made", colour=MADE)
    words(c, at(70, 0)[0], at(0, 3.6)[1] + 0.1, "what the wall takes", colour=REMOVED)
    hoop(c, at(12, 10))
    same(f(12), 10, 6)
    same(f(100), 1.2, 6)
    words(c, 9.8, 5.4, ["Left of the ring", "20 degrees are", "more than enough."], pos="right", gap=0)
    words(c, 9.8, 3.4, ["Right of it, they", "do not suffice."], pos="right", gap=0)
    says(c, 13.2, 0.35, "computed, a cube in still air, content 20 K warmer")
