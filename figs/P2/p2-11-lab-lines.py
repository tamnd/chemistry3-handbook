"""P2, Chapter 11, fig:ele-lab-lines. Simulated voltages of one to four cups, and two rules for the voltage and the pH."""

from _p2_11_lab import N, PH, ROW, RULE, SLOPE, hydrogen_rule, lamp

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

assert list(ROW) == [0.70, 1.44, 2.18, 2.88] and round(SLOPE, 3) == 0.721 and max(abs(ROW - SLOPE * N)) < 0.03
assert [round(PH[k], 1) for k in (1, 2, 3, 4)] == [7.0, 3.4, 2.9, 2.4]
assert [round(RULE[k], 2) for k in (1, 2, 3, 4)] == [0.47, 0.68, 0.71, 0.74]
for area, milliampere, volts in ((1.0, 0.27, 1.72), (0.5, 0.16, 1.68)):
    current, row = lamp(4, area)
    assert (round(current * 1000, 2), round(row, 2)) == (milliampere, volts)
RED = "#A3322A"


@figure("p2-11-lab-lines", size=(FULL, 2.9), kind="graph",
        alt="Two graphs. Left: simulated voltages of 0.70, 1.44, 2.18 and 2.88 volts for one to four cups lie on a line through "
            "zero, and a dashed line at 1.7 volts marks what a red lamp needs. Right: voltage against pH. Four open circles at "
            "pH 2.4, 2.9, 3.4 and 7.0 lie on a line that falls from 0.74 to 0.47 volts. A dashed level line shows a voltage "
            "that does not depend on the acid.")
def lab_lines(c):
    f = pl.Frame(c, (0, 4.4), (0, 3.2), box=(0, 0, 5.8, 4.0))
    f.axes("N", "U", "", "V", xticks=(0, 1, 2, 3, 4), yticks=(0, 1, 2, 3))
    f.curve(lambda x: SLOPE * x, 0, 4.3, color="ink", width=1.2)
    c.path([f(0, 1.7), f(4.4, 1.7)], color=RED, width=0.9, dash="dashed")
    c.text(f(0.08, 1.86), "red lamp, 1.7 V", pos="right", color=RED, gap=0)
    c.points(f.pts(N, ROW), r=2.8)
    c.text(f(4.35, 0.35), "simulated", pos="left", color="muted", gap=0)
    g = pl.Frame(c, (2, 8), (0.4, 0.85), box=(8.6, 0, 14.6, 4.0))
    g.axes(r"\mathrm{pH}", "U", "", "V", xticks=(2, 3, 4, 5, 6, 7, 8), yticks=(0.4, 0.5, 0.6, 0.7, 0.8))
    g.curve(hydrogen_rule, 2, 8, color="ink", width=1.2)
    c.path([g(2, RULE[4]), g(8, RULE[4])], color="muted", width=1.0, dash="dashed")
    for k in PH:
        c.circle(g(PH[k], RULE[k]), 0.09, width=1.0, fill="white")
    c.text(g(7.9, 0.765), "the acid has no part in it", pos="left", color="muted", gap=0)
    c.text(g(5.0, 0.675), r"$\mathrm{H^+}$ sets it,", pos="right", gap=0)
    c.text(g(5.0, 0.635), "0.059 V for each pH", pos="right", gap=0)
