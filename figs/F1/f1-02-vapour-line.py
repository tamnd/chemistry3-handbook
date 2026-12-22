"""F1, Chapter 2, fig:lgs-vapour-line. The logarithm of the vapour pressure of water against 1/T, with the best line."""

from _f1_02 import GREEN, INVERSE, LN_P, RED, V_HEIGHT, V_SLOPE, WARM

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-02-vapour-line", size=(FULL, 2.9), kind="graph",
        alt="Six points on a falling straight line. The axis below is 1000 kelvin divided by T, from 2.6 to 3.5, and the axis on the left is ln of the "
            "pressure in pascals, from 7 to 12. The points have their temperatures: 100 degrees on the left at the top, 20 on the right "
            "at the bottom. A triangle at the line shows a fall of 2.58 for a step of 0.5.")
def vapour_line(c):
    f = ph.Frame(c, (2.6, 3.5), (7, 12), box=(0, 0, 17.0, 9.2))
    f.axes(r"1{,}000\,\mathrm{K}/T", r"\ln (p/\mathrm{Pa})", "", "", xticks=(2.6, 2.8, 3.0, 3.2, 3.4), yticks=(7, 8, 9, 10, 11, 12), over=0.3)

    def line(x):
        return V_HEIGHT + V_SLOPE * x
    c.path([f(2.62, line(2.62)), f(3.46, line(3.46))], color=GREEN, width=1.6)
    a, b = 2.75, 3.25
    assert round(line(a) - line(b), 2) == 2.58
    c.path([f(a, line(a)), f(a, line(b)), f(b, line(b))], color=RED, width=1.0)
    c.label(f(a, (line(a) + line(b)) / 2), "-2.58", pos="left", gap=4, color=RED)
    c.label(f((a + b) / 2, line(b)), "0.5", pos="below", gap=3, color=RED)
    c.label(f(3.08, 11.2), r"\frac{-2.58}{0.5} \times 1{,}000\,\mathrm{K} = -5{,}160\,\mathrm{K}", pos="right", gap=0, color=RED)
    c.points(f.pts(INVERSE, LN_P), color="ink", r=3)
    for t, x, y in zip(WARM, INVERSE, LN_P, strict=True):
        c.text(f(x, y), f"{t} °C", pos="above right", gap=4)
