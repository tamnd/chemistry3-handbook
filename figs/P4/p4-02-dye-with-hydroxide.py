"""P4, Chapter 2, fig:fad-dye-with-hydroxide. The three constants at 21 °C with a line and a power, from 0 to 0.05 mol/L."""

from _p4_02 import FOOT, FORMED, FORWARD, FULL, K21, OH, dots, frame, line21, page, power21

from chb.figlib import figure


@figure("p4-02-dye-with-hydroxide", size=(FULL, 2.4), kind="graph",
        alt="The constant against the hydroxide from 0 to 0.05 mol/L. Three points at 0.008, 0.016 and 0.024 lie on a straight line with a foot at 0.063 "
            "and also close to a curve from zero. Left of the points and on the right of them the two part.")
def three(c):
    page(c, FULL, 2.4)
    f = frame(c, (0, 0.05), (0, 0.6), (1.2, 0.9, 10.2, 5.3))
    f.axes("[\\mathrm{OH^-}]_0", "k'", "mol/L", "1/min", xticks=(0, 0.01, 0.02, 0.03, 0.04, 0.05), yticks=(0, 0.2, 0.4, 0.6), over=0.2)
    f.curve(line21, 0, 0.05, color=FORWARD, width=1.4)
    xs = [0.05 * (k / 80) ** 2 for k in range(81)]
    c.path([f(x, power21(x) if x else 0) for x in xs], color=FORMED, width=1.4, dash="dashed")
    dots(c, f, OH, K21, color="ink", r=2.4)
    c.text(f(0, FOOT), "0.063", pos="left", gap=3, tick=True, color=FORWARD)
    c.text(f(0.045, line21(0.045)), "a line with a foot", pos="above left", gap=4, color=FORWARD)
    c.text(f(0.045, power21(0.045)), "a power", pos="below right", gap=4, color=FORMED)
