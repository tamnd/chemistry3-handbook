"""F1, Chapter 12, fig:apx-gap. The gap between the curve and its tangent grows with the square of the time."""

from _f1_12 import EXACT, MORE, SHORT, bound, curve, gap, line

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-12-gap", size=(FULL, 2.8), kind="graph",
        alt="Two graphs. In the first, the exponential and its tangent up to 100 days, with an upright bar between them at 40 days, 0.019 high, and at "
            "80 days, 0.071 high. In the second, the bars alone for every tenth day, enlarged. They grow faster and faster, and a dashed curve, the "
            "square, runs a little above their tops.")
def gap_grows(c):
    f = ph.Frame(c, (0, 100), (0.4, 1.0), box=(0, 0, 8.6, 8.4))
    f.axes("t", "", r"\mathrm{d}", "", xticks=(0, 40, 80), yticks=(0.4, 0.6, 0.8, 1), over=0.3)
    c.curve(f.fn(curve, 0, 100), color=EXACT, width=1.7)
    c.curve(f.fn(line, 0, 100), color=SHORT, width=1.5)
    for t in (40, 80):
        c.segment(f(t, line(t)), f(t, curve(t)), color=MORE, width=3.2)
    c.label(f(80, curve(80)), f"{gap(80):.3f}", pos="above right", gap=2, color=MORE)
    c.label(f(40, curve(40)), f"{gap(40):.3f}", pos="above right", gap=2, color=MORE)
    c.text((0.3, 9.0), "(a) share that is left", pos="right", gap=0)
    g = ph.Frame(c, (0, 105), (0, 0.13), box=(12.4, 0, 21.4, 8.4))
    g.axes("t", "", r"\mathrm{d}", "", xticks=(0, 40, 80), yticks=(0, 0.05, 0.1), over=0.3)
    for t in range(10, 101, 10):
        c.segment(g(t, 0), g(t, gap(t)), color=MORE, width=3.2)
    c.curve(g.fn(bound, 0, 100), color="ink", width=1.0, dash="dashed")
    c.label(g(72, bound(72)), r"\frac{(kt)^2}{2}", pos="above left", gap=3)
    c.text((12.7, 9.0), "(b) the gap", pos="right", gap=0)
