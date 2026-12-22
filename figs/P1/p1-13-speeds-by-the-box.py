"""P1, Chapter 13, fig:gas-speeds-by-the-box. How 1000 molecules of nitrogen share the speeds at 300 K, by the curve of
Maxwell. The moving figure speeds-by-the-box draws the same bars at other temperatures."""

from _p1_13 import AIR, PUSH, tint
from _p1_13_speed import MASS, curve, faster, mean

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

T, MARK_AT, M = 300, 1000, MASS["N2"]
BARS = [1000 * (faster(100 * k, M, T) - faster(100 * (k + 1), M, T)) for k in range(20)]
assert round(1000 * faster(MARK_AT, M, T)) == 11 and round(mean(M, T)) == 476
assert max(range(20), key=lambda k: BARS[k]) == 4 and round(BARS[4]) == 193 and round(BARS[0]) == 10


@figure("p1-13-speeds-by-the-box", size=(FULL, 2.5), kind="graph",
        alt="Bars for 1000 molecules of nitrogen at 300 kelvin, one for each 100 metres per second. The highest bar, "
            "from 400 to 500 metres per second, has 193 molecules. The first bar has 10. Beyond 1000 metres per second "
            "there are 11, in another colour. A smooth curve goes over the bars.")
def speeds_by_the_box(c):
    f = ph.Frame(c, (0, 2000), (0, 250), box=(0, 0, 15, 5.4))
    f.axes("v", "", "m/s", "", [0, 500, 1000, 1500, 2000], [0, 50, 100, 150, 200, 250], grid=False)
    for k, n in enumerate(BARS):
        c.polygon(list(f.pts([100 * k, 100 * k + 100, 100 * k + 100, 100 * k], [0, 0, n, n])), width=0.6,
                  fill=tint(PUSH, 0.3) if 100 * k >= MARK_AT else tint(AIR, 0.65))
    f.curve(lambda v: 1e5 * curve(v, M, T), 0, 2000, color=AIR, width=1.3)
    c.text(f(0, 272), "molecules out of 1000", pos="right")
    c.arrow(f(1210, 50), f(1070, 11), color=PUSH, width=1.1)
    c.text(f(1420, 62), "11 are faster than 1000 m/s", color=PUSH)
