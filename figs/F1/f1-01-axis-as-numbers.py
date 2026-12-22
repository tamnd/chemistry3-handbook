"""F1, Chapter 1, fig:uni-axis-as-numbers. The diffusion coefficient of water against the temperature, with one point read."""

from _f1_01 import DIFFUSION, NUMBER, WHOLE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-01-axis-as-numbers", size=(FULL, 3.1), kind="graph",
        alt="A graph with t in degrees Celsius from 0 to 100 on the horizontal axis and D divided by ten to the minus 9 square metres per second "
            "from 0 to 9 on the vertical axis. Twelve points rise in a gentle curve from 1.1 to 8.6. The point at 40 degrees is marked, and "
            "dashed lines lead to 40 on one axis and to 3.24 on the other.")
def axis_as_numbers(c):
    c.fixed = 1.0
    f = ph.Frame(c, (0, 100), (0, 9), box=(0, 0, 10.6, 5.6))
    f.axes("", "", xticks=range(0, 101, 20), yticks=range(0, 10))
    c.text((10.95, 0), r"$t/\text{°C}$", pos="right", gap=0)
    c.text((0.15, 6.05), r"$D/(10^{-9}\,\mathrm{m^2/s})$", pos="right", gap=0)
    y = DIFFUSION[40]
    c.path([f(40, 0), f(40, y), f(0, y)], color=WHOLE, width=1.3, dash="dashed")
    for t, d in DIFFUSION.items():
        c.circle(f(t, d), 0.11, fill=WHOLE if t == 40 else NUMBER, color="none")
    c.text(f(0, y), "3.24", pos="above right", gap=4, color=WHOLE)
    c.text(f(43, y), r"$D = 3.24\times10^{-9}\,\mathrm{m^2/s}$", pos="right", gap=0, color=WHOLE)
