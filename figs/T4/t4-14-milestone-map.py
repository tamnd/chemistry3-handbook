"""T4, Chapter 14, fig:rtk-milestone-map. The map for part 2 of the milestone: three lines, and the field between them is left to the reader.

The sides are our own round numbers: at least 15 percent of ammonia at equilibrium (model of _t4_numbers), the rate at 400 °C, and 300 bar for the steel.
"""

from _t4_14 import FULL, GREY, LINE, MASS, WRONG, figure, graph, page, words
from _t4_numbers import ammonia, root

assert round(100 * ammonia(400, 101.325), 1) == 23.3


def needs(celsius):
    """The pressure in bar at which 15 percent of the gas is ammonia at equilibrium."""
    return root(lambda p: ammonia(celsius, p) - 0.15, 1, 2000)


@figure("t4-14-milestone-map", size=(FULL, 3.3), kind="graph",
        alt="A map to fill in, with the temperature from 300 to 600 degrees Celsius to the right and the pressure from 0 to 400 bar upwards, on a fine grid. A curve rises to the right, from 53 bar at 400 degrees over 105 bar at 450 to 192 bar at 500: above it at least 15 percent of the gas is ammonia at equilibrium. An upright line stands at 400 degrees, where the rate is 29 percent of that at 450. A level line stands at 300 bar for the steel. No field is shaded.")
def views(c):
    page(c, FULL, 3.3)
    box = (1.4, 1.2, 9.8, 7.3)
    f = graph(c, box, (300, 600), (0, 400), (300, 350, 400, 450, 500, 550, 600), (0, 100, 200, 300, 400), "temperature, °C", "pressure, bar")
    for t in range(310, 600, 10):
        c.segment(tuple(f(t, 0))[:2], tuple(f(t, 400))[:2], color=GREY, width=0.7 if t % 50 == 0 else 0.25)
    for p in range(20, 401, 20):
        c.segment(tuple(f(300, p))[:2], tuple(f(600, p))[:2], color=GREY, width=0.7 if p % 100 == 0 else 0.25)
    c.path([tuple(f(t, needs(t)))[:2] for t in range(300, 581, 4) if needs(t) <= 400], color=MASS, width=2.4)
    c.segment(tuple(f(400, 0))[:2], tuple(f(400, 400))[:2], color=LINE, width=2.4)
    c.segment(tuple(f(300, 300))[:2], tuple(f(600, 300))[:2], color=WRONG, width=2.4)
    words(c, 10.1, 5.82, ["steel: above this line", "it costs too much"], pos="right", colour=WRONG)
    words(c, 10.1, 4.0, ["at equilibrium 15 percent", "of ammonia, and more", "above the curve"], pos="right", colour=MASS)
    words(c, 10.1, 2.2, ["rate: left of the upright", "line it is too slow"], pos="right", colour=LINE)
