"""P3, Chapter 10, fig:mix-henry-line. The pressure of rare chloroform in acetone, with two straight lines."""

from _p3 import page
from _p3_10 import FIRST, HENRY, K_HENRY, P_CHLOROFORM, chloroform, lines, pl, rows_39

from chb.figlib import FULL, figure

H = 2.7


@figure("p3-10-henry-line", size=(FULL, H), kind="graph",
        alt="Pressure of chloroform over its mixture with acetone against its mole fraction, from 0 to 0.5. Raoult's line is far "
            "above the measured dots. The dots leave zero along Henry's line, whose slope is 148 millimetres of mercury, and bend "
            "up from it later.")
def henry_line(c):
    page(c, FULL, H)
    f = pl.Frame(c, (0, 0.5), (0, 150), box=(1.3, 0.9, 9.6, 6.1))
    f.axes(r"x_{\mathrm{B}}", r"p_{\mathrm{B}}", "", "mmHg", xticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5), yticks=(0, 50, 100, 150))
    f.curve(lambda x: P_CHLOROFORM * x, 0, 0.5, color="muted", dash="dashed")
    f.curve(lambda x: K_HENRY * x, 0, 0.5, color=HENRY, dash="dash dot")
    f.curve(chloroform, 0, 0.5, color=FIRST, width=0.8)
    c.points(f.pts(*zip(*[(r[0], r[1]) for r in rows_39() if r[0] < 0.5], strict=True)), r=2.4, color=FIRST)
    lines(c, f(0.5, 143) + (0.12, 0), ("Raoult's line,", "to 293 at $x = 1$"), "right", "mutedtext")
    c.text(f(0.5, 114) + (0.12, 0), "measured", pos="right", color=FIRST)
    lines(c, f(0.5, 71) + (0.12, 0), ("Henry's line,", "to 148 at $x = 1$"), "right", HENRY)
