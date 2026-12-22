"""F1, Chapter 6, fig:var-prob-one-percent. The curve of the pressure at 300 K and its tangent at 20 L."""

from _f1_06 import HOLD_T, P0, SLOPE_V, T0, TILE, V0, p

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def flat(v):
    return P0 + SLOPE_V / 1000 * (v - V0)


# The straight step is too large by the share dV/V of the true one.
for dv in (0.1, 0.2, 1.0, 2.0):
    assert abs((flat(V0 + dv) - P0) / (p(T0, V0 + dv) - P0) - 1 - dv / V0) < 1e-12


@figure("f1-06-prob-one-percent", size=(WIDE, 2.5), kind="graph",
        alt="The pressure of one mole of gas at 300 kelvin over the volume from 14 to 30 litres, a curve that hangs like a chain. A "
            "straight line touches it at 20 litres. On both sides of this point the line lies below the curve.")
def one_percent(c):
    f = ph.Frame(c, (12, 30), (0.5, 2.0), box=(0, 0, 8.6, 4.6))
    f.axes("", "", "", "", xticks=(15, 20, 25, 30), yticks=(0.5, 1.0, 1.5, 2.0), grid=False)
    c.curve([f(v, p(T0, v)) for v in (13 + 0.2 * i for i in range(86))], color=HOLD_T, width=1.9)
    c.segment(f(13, flat(13)), f(30, flat(30)), color=TILE, width=1.4)
    c.point(f(V0, P0), r=2.6)
    c.text(f(27.6, p(T0, 27.6)), "the gas at 300 K", pos="above", color=HOLD_T, gap=5)
    c.text(f(25.2, flat(25.2)), "the flat tile", pos="below left", color=TILE, gap=3)
    c.text((4.3, -0.95), "volume (L)", pos="center")
    c.text((0.0, 5.05), "pressure (bar)", pos="center")
