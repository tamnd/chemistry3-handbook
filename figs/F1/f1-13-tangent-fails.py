"""F1, Chapter 13, fig:num-tangent-fails. The balance of ethanoic acid as a cubic, and three starts close together with three ends."""

from _f1_13 import FOURTH, MINUS, PLUS, ROOT, cubic, cubic_slope, newton

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

STARTS = (0.5, 0.7, 1.0)
FIRST = [newton(cubic, cubic_slope, s, 1)[1] for s in STARTS]
ENDS = [newton(cubic, cubic_slope, s, 40)[-1] for s in STARTS]
LOW = 0.7553
assert [f"{x:.2f}" for x in FIRST] == ["-0.26", "-2.85", "1.56"] and abs(cubic_slope(LOW)) < 1e-3
assert abs(ENDS[0]) < 1e-9 and f"{ENDS[1]:.3f} {ENDS[2]:.3f}" == "-1.327 1.310"


@figure("f1-13-tangent-fails", size=(FULL, 3.2), kind="graph",
        alt="A curve that comes from below, crosses the level line at -1.33, has a top, crosses at zero, has its lowest point at 0.76 and crosses again at 1.31. "
            "Three straight tangents: from 0.5 one goes left to -0.26, from 0.7 an almost level one goes left to -2.85, and from 1.0 one goes right to 1.56.")
def tangent_fails(c):
    f = ph.Frame(c, (-3.0, 2.0), (-1.5, 1.7), box=(0, 0, 16, 7.6))
    f.axes("x", "", "mmol/L", "", xticks=(-3, -2, -1, 0, 1, 2), yticks=(), over=0.2)
    c.path([f(-3.0, 0), f(2.0, 0)], width=0.8)
    c.curve(f.fn(cubic, -1.65, 1.72), color="ink", width=1.9)
    for s, b, col in zip(STARTS, FIRST, (PLUS, FOURTH, MINUS)):
        c.path([f(b, 0), f(s, cubic(s))], color=col, width=1.4)
        c.points([f(s, cubic(s)), f(b, 0)], color=col, r=2.8)
    c.points([f(1.3096, 0)], color=ROOT, r=3.4)
    for x in (0, -1.327):
        c.points([f(x, 0)], color="ink", r=2.6, hollow=True)
    c.text(f(0.52, -0.58), "0.5", pos="right", gap=0, color=PLUS)
    c.text(f(0.68, -1.0), "0.7", pos="below", gap=4, color=FOURTH)
    c.text(f(1.02, -0.75), "1.0", pos="right", gap=5, color=MINUS)
    c.text(f(-0.42, 0.05), "\u22120.26", pos="above", gap=4, color=PLUS)
    c.text(f(-2.80, 0.05), "\u22122.85", pos="above", gap=4, color=FOURTH)
    c.text(f(1.62, 0.05), "1.56", pos="above", gap=4, color=MINUS)
    c.text(f(1.13, 0.05), "root", pos="above", gap=4, color=ROOT)
    c.view(-0.4, 17.9, -0.8, 8.2)
