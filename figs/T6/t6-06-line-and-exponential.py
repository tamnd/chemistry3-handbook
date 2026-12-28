"""T6, Chapter 6, fig:rwy-line-and-exponential. The heat made and the heat removed for the cube of 10 cm: two crossings."""

from _t6 import MADE, REMOVED, page, says, words
from _t6_06 import SMALL, blue, crossings, fast, heats, hoop, red, same

from chb.figlib import FULL, figure


@figure("t6-06-line-and-exponential", size=(FULL, 3.0), kind="graph",
        alt="A graph of heat for each litre against the temperature of the mixture from 295 to 335 kelvins. A red curve starts near "
            "1 watt at 300 kelvins and gets steeper and steeper. A blue wavy straight line starts at zero at 300 kelvins and climbs "
            "by 0.6 watts for each kelvin. They cross at 302 kelvins and at 330 kelvins. Between the crossings the blue line is "
            "above.")
def views(c):
    page(c, FULL, 3.0)
    at = heats(c, (1.5, 1.6, 9.2, 6.2), top=20, yy=(0, 5, 10, 15, 20))
    red(c, at, 295, 335, top=20)
    blue(c, at, SMALL, top=20)
    p, q = crossings(SMALL)
    same(p, 302.1, 1)
    same(q, 329.5, 1)
    hoop(c, at(p, fast(p)))
    hoop(c, at(q, fast(q)))
    words(c, at(299.2, 0)[0], at(0, 4.4)[1], ["302 K,", "it stays"], pos="center")
    words(c, at(314.5, 0)[0], at(0, 15.6)[1], "what the wall takes", colour=REMOVED, pos="center")
    words(c, at(326, 0)[0] + 0.1, at(0, 6.6)[1], "heat made", colour=MADE, pos="right")
    words(c, 9.7, 5.7, ["330 K: above this", "point the red", "line wins."], pos="right", gap=0)
    words(c, 9.7, 3.5, ["Between the rings", "the wall wins, and", "the vessel cools."], pos="right", gap=0)
    says(c, 13.2, 0.35, "computed, an invented mixture in a cube of 10 cm")
