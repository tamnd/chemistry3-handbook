"""P3, Chapter 5, fig:low-check-stairs. The entropy of an invented substance."""

import math

from _p3_05 import ENTROPY, curve, draw, page, physics, top, words

from chb.figlib import FULL, figure


@figure("p3-05-check-stairs", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Entropy against temperature from 0 to 400 K for an invented substance. The curve starts at zero and climbs to 70 at 150 K, jumps to 110, climbs to 170 at 300 K, jumps to 260 and climbs slowly on.")
def stairs(c):
    page(c, FULL, 3.0)
    f = physics.Frame(c, (0, 400), (0, 300), box=(1.1, 1.1, 13.0, 6.7))
    f.axes("", "", "", "", xticks=range(0, 401, 50), yticks=(0, 50, 100, 150, 200, 250, 300))
    b = 70.0 ** 3                                                 # crystal: C = k T^3/(T^3 + b)
    k = 70 * 3 / math.log((150.0 ** 3 + b) / b)
    solid = curve(lambda T: k / 3 * math.log((T ** 3 + b) / b), 0, 150)
    liquid = curve(lambda T: 110 + 60 / math.log(2) * math.log(T / 150), 150, 300)
    gas = curve(lambda T: 260 + 70 * math.log(T / 300), 300, 395)
    assert round(solid[-1][1]) == 70 and round(liquid[-1][1]) == 170
    draw(c, f, [*solid, *liquid, *gas], ENTROPY, 2.0)
    top(c, 7.3, r"$S_\mathrm{m}$ \strut in J/(mol K)")
    words(c, 7.1, 0.35, "temperature in K")
