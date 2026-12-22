"""F1, Chapter 13, fig:num-gas-jump. One mole of carbon dioxide at 300 K: from the volume of the simple law to the volume at 50 bar."""

from _f1_13 import FOURTH, GAS, MINUS, PLUS, ROOT, RT, pressure, pressure_slope

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-13-gas-jump", size=(FULL, 3.0), kind="graph",
        alt="Pressure from 30 to 60 bar against the volume from 0.28 to 0.56 litres. The curve of van der Waals falls from 58 bar to 37 bar. A dashed curve, the simple "
            "law, lies above it. A level line stands at 50 bar. From 0.499 litres on the curve, at 40 bar, a tangent goes up to the left and meets the line at 0.335. "
            "From the curve there a second tangent comes back to 0.363, near the crossing at 0.364.")
def gas_jump(c):
    f = ph.Frame(c, (0.28, 0.56), (30, 62), box=(0, 0, 15, 7.4))
    f.axes("V", "p", "L", "bar", xticks=(0.3, 0.35, 0.4, 0.45, 0.5, 0.55), yticks=(30, 40, 50, 60), over=0.2)
    c.curve(f.fn(pressure, 0.283, 0.56), color="ink", width=1.9)
    c.curve(f.fn(lambda v: RT / v, RT / 62, 0.56), color=FOURTH, width=1.3, dash="dashed")
    c.path([f(0.28, 50), f(0.56, 50)], color=ROOT, width=1.0)
    for i, col in ((0, PLUS), (1, MINUS)):
        v, w = GAS[i], GAS[i + 1]
        assert abs(pressure(v) + pressure_slope(v) * (w - v) - 50) < 1e-9
        c.path([f(v, 50), f(v, pressure(v))], color=col, width=0.8, dash="dashed")
        c.path([f(v, pressure(v)), f(w, 50)], color=col, width=1.4)
        c.points([f(v, pressure(v)), f(w, 50)], color=col, r=2.8)
    c.points([f(GAS[-1], 50)], color=ROOT, r=3.4)
    c.text(f(0.499, 39.9), "start: 40.0 bar", pos="below", gap=6, color=PLUS)
    c.text(f(0.334, 49.7), "0.335", pos="below", gap=4, color=PLUS)
    c.text(f(0.37, 51.3), "0.364 L", pos="right", gap=6, color=ROOT)
    c.text(f(0.452, 56.3), "simple law", pos="right", gap=6, color=FOURTH)
    c.text(f(0.431, 47.0), "van der Waals", pos="right", gap=0)
    c.view(-1.0, 16.6, -0.9, 8.0)
