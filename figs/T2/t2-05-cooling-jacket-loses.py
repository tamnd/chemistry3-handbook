"""T2, Chapter 5, fig:cnv-cooling-jacket-loses. The wall for each litre against the volume, for tanks as high as they are wide."""

import math

from _t2 import HEAT, STILL, says, words
from _t2_05 import MARK, logs, page, tank

from chb.figlib import FULL, figure


def wall(litres):
    """The wall with the bottom in cm^2 for each litre."""
    t = (4000 * litres / math.pi) ** (1 / 3)
    return 1.25 * math.pi * t * t / litres


assert round(wall(1)) == 461 and round(wall(1000)) == 46 and round(10 / (wall(1) * 1e-4) / 500, 2) == 0.43


@figure("t2-05-cooling-jacket-loses", size=(FULL, 3.1), kind="graph",
        alt="A straight line falls on axes in powers of ten, from 1000 square centimetres for each litre at a tenth of a litre to 10 at "
            "a hundred thousand litres. Dots at 1 litre and at 1000 litres have the words 0.43 °C and 4.3 °C.")
def views(c):
    page(c, FULL, 3.1)
    g = logs(c, (1.7, 1.5, 10.2, 6.9), (-1, 5), (0.9, 3.1), "volume in L", "wall for each litre in cm²", xs=range(-1, 6), ys=(1, 2, 3))
    c.path([g(0.1, wall(0.1)), g(1e5, wall(1e5))], color=STILL, width=2.0)
    for v, t in ((1, "0.43 °C"), (1000, "4.3 °C")):
        p = g(v, wall(v))
        c.circle(p, 0.11, fill=HEAT, color="ink", width=0.7, layer=MARK)
        words(c, p[0] + 0.2, p[1] + 0.3, t, pos="right", colour=HEAT)
    tank(c, *(lambda p: (p[0] - 0.13, p[1] - 1.1))(g(1, wall(1))), 0.26, width=0.9)
    tank(c, *(lambda p: (p[0] - 0.6, p[1] - 1.85))(g(1000, wall(1000))), 1.2)
    words(c, 10.5, 6.3, "red: how much", pos="right", colour=HEAT)
    words(c, 10.5, 5.9, "colder the wall", pos="right", colour=HEAT)
    words(c, 10.5, 5.5, "must be for 10 W", pos="right", colour=HEAT)
    words(c, 10.5, 5.1, "in each litre", pos="right", colour=HEAT)
    words(c, 10.5, 3.6, "A thousand times", pos="right")
    words(c, 10.5, 3.2, "the volume, a tenth", pos="right")
    words(c, 10.5, 2.8, "of the wall for", pos="right")
    words(c, 10.5, 2.4, "each litre.", pos="right")
    says(c, 13.2, 0.35, "computed")
