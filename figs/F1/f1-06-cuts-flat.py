"""F1, Chapter 6, fig:var-cuts-flat. The two cuts of the surface as graphs of Chapter 4, each with its tangent at the point."""

from _f1_06 import HOLD_T, HOLD_V, P0, SLOPE_T, SLOPE_V, T0, V0, p

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-06-cuts-flat", size=(FULL, 2.15), kind="graph",
        alt="Two graphs of the pressure of one mole of gas. Left: at 20 litres the pressure rises along a straight line from 0.83 "
            "bar at 200 kelvin to 1.66 bar at 400 kelvin, with the slope 4.16 millibar per kelvin. Right: at 300 kelvin the "
            "pressure falls along a bent curve from 2.49 bar at 10 litres to 0.83 bar at 30 litres. The tangent at 20 litres has "
            "the slope minus 62.4 millibar per litre.")
def cuts_flat(c):
    f = ph.Frame(c, (200, 400), (0, 3), box=(0, 0, 5.6, 3.9))
    f.axes("T", "p", "K", "bar", xticks=(200, 300, 400), yticks=(0, 1, 2, 3))
    f.curve(lambda t: p(t, V0), 200, 400, color=HOLD_V, width=1.6)
    f.point(T0, P0)
    c.text(f(300, 2.45), "$V$ = 20 L, held", pos="center", color=HOLD_V)
    c.text(f(312, 0.55), f"{SLOPE_T:.2f} mbar/K", pos="center", color=HOLD_V)
    g = ph.Frame(c, (10, 30), (0, 3), box=(8.0, 0, 13.6, 3.9))
    g.axes("V", "p", "L", "bar", xticks=(10, 20, 30), yticks=(0, 1, 2, 3))
    g.curve(lambda v: p(T0, v), 10, 30, color=HOLD_T, width=1.6)
    k = SLOPE_V / 1000
    c.segment(g(13, P0 - 7 * k), g(27, P0 + 7 * k), width=0.9, dash="dashed")
    g.point(V0, P0)
    c.text(g(22.5, 2.45), "$T$ = 300 K, held", pos="center", color=HOLD_T)
    c.text(g(17.4, 0.45), f"−{-SLOPE_V:.1f} mbar/L", pos="center", color=HOLD_T)
    assert (round(p(200, V0), 2), round(p(400, V0), 2), round(p(T0, 10), 2), round(p(T0, 30), 2)) == (0.83, 1.66, 2.49, 0.83)
