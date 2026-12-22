"""F1, Chapter 13, fig:num-tangent-jump. Two tangents for ethanoic acid, from 3 mmol/L: each one ends closer to the root."""

from _f1_13 import FROM_3, MINUS, PLUS, ROOT, ROOT_Q, quad, quad_slope

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-13-tangent-jump", size=(FULL, 3.0), kind="graph",
        alt="A curve that rises ever more steeply and crosses the level line at 1.31. From the point of the curve above 3.00 a straight tangent "
            "goes down and meets the level line at 1.78. From the point of the curve above 1.78 a second tangent goes down and meets it at 1.37, close to the root.")
def tangent_jump(c):
    f = ph.Frame(c, (0, 3.4), (-2, 8), box=(0, 0, 15, 7.2))
    f.axes("x", r"\mathrm{plus\ less\ minus}", "mmol/L", "", xticks=(0, 1, 2, 3), yticks=(), over=0.2)
    c.path([f(0, 0), f(3.4, 0)], width=0.8)
    c.curve(f.fn(quad, 0, 3.12), color="ink", width=1.9)
    for i, col in ((0, PLUS), (1, MINUS)):
        a, b = FROM_3[i], FROM_3[i + 1]
        assert abs(quad(a) - quad_slope(a) * (a - b)) < 1e-9
        c.path([f(a, 0), f(a, quad(a))], color=col, width=0.8, dash="dashed")
        c.path([f(b, 0), f(a, quad(a))], color=col, width=1.4)
        c.points([f(a, quad(a))], color=col, r=3)
        c.points([f(a, 0), f(b, 0)], color=col, r=2.4)
    c.points([f(ROOT_Q, 0)], color=ROOT, r=3)
    c.text(f(3.0, -0.1), "start", pos="below", gap=5, color=PLUS)
    c.text(f(1.80, -0.1), "1.78", pos="below", gap=5, color=PLUS)
    c.text(f(1.41, -0.1), "1.37", pos="below", gap=5, color=MINUS)
    c.text(f(1.25, 0.1), "root", pos="above", gap=4, color=ROOT)
    c.text(f(2.32, 3.9), "first tangent", pos="left", gap=8, color=PLUS)
    c.view(-0.6, 17.2, -0.8, 8.0)
