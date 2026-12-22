"""F1, Chapter 7, fig:req-prob-field. Three slope fields without their equations, for exr:req-fields."""

from _f1_07 import field

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

RULES = (lambda t, c: 0.6 - 0.2 * c, lambda t, c: 0.8 - 0.2 * t, lambda t, c: -0.25 * c)
assert abs(RULES[0](0, 3)) < 1e-12 and abs(RULES[1](4, 1)) < 1e-12 and RULES[2](5, 0) == 0


@figure("f1-07-prob-field", size=(FULL, 2.5), kind="graph",
        alt="Three slope fields a, b and c, with the concentration from 0 to 5 mol/L against the time from 0 to 10 hours. In a the lines are level at 3, rise below and fall above. "
            "In b all lines of one column are parallel, level at 4 hours, rising before and falling after. In c the lines are level at 0 and fall more steeply the higher they are.")
def prob_field(c):
    for i, rule in enumerate(RULES):
        x = 7.1 * i
        f = ph.Frame(c, (0, 10), (0, 5.4), box=(x, 0, x + 4.9, 5.0))
        f.axes("t", "", "h", "", xticks=(0, 5, 10), yticks=(0, 1, 2, 3, 4, 5), over=0.2)
        field(c, f, rule, [0.75 + 1.05 * j for j in range(9)], [0.5 * j for j in range(11)], length=0.4, width=1.0)
        c.label((x + 0.2, 5.9), r"c\ (\mathrm{mol/L})", pos="right", gap=0)
        c.text((x + 2.45, -1.6), f"({'abc'[i]})", pos="center")
    c.view(-0.9, 20.8, -1.9, 6.3)
