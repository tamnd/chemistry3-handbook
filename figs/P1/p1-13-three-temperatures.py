"""P1, Chapter 13, fig:gas-three-temperatures. The curve of the speeds in nitrogen at 200, 300 and 1000 K."""

from _p1_13 import AIR, MARK, PUSH
from _p1_13_speed import MASS, curve, mean, top

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

M = MASS["N2"]
LINES = ((200, MARK, "dashed"), (300, AIR, "solid"), (1000, PUSH, "solid"))
assert [round(mean(M, T)) for T, _, _ in LINES] == [389, 476, 869] and [round(top(M, T)) for T, _, _ in LINES] == [345, 422, 770]


@figure("p1-13-three-temperatures", size=(FULL, 2.6), kind="graph",
        alt="Three curves of the share of the molecules of nitrogen against their speed. At 200 kelvin the curve is high "
            "and narrow with its top at 345 metres per second. At 300 kelvin the top is at 422. At 1000 kelvin the "
            "curve is low and wide with its top at 770, and reaches far beyond 1500.")
def three_temperatures(c):
    f = ph.Frame(c, (0, 2000), (0, 2.6), box=(0, 0, 15, 5.4))
    f.axes("v", "", "m/s", "", [0, 500, 1000, 1500, 2000], [0, 1, 2], grid=False)
    for T, colour, dash in LINES:
        f.curve(lambda v, T=T: 1000 * curve(v, M, T), 0, 2000, color=colour, dash=dash, width=1.4)
        x, y = mean(M, T), 1000 * curve(mean(M, T), M, T)
        c.point(f(x, y), color=colour, r=2.4)
    for (v, y), (T, colour, _) in zip(((395, 2.52), (545, 1.93), (1060, 0.98)), LINES, strict=True):
        c.text(f(v, y), f"{T} K", color=colour, pos="right")
    c.text(f(0, 2.86), "share of the molecules for each m/s, in thousandths", pos="right")
