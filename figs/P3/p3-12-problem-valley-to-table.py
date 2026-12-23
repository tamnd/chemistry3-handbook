"""P3, Chapter 12, fig:ext-problem-valley-to-table. The road from N2O4 to NO2 at 25 °C and 1 bar."""

import math

from _p3_12 import GIBBS, RT, page, ph, xln

from chb.figlib import FULL, figure

COLOURS = "real"


def g(x):
    """One mole of N2O4 with x mol reacted: 1 - x of N2O4 and 2x of NO2 in 1 + x mol."""
    return x * 4.73 + RT * (xln(1 - x) + xln(2 * x) - (1 + x) * math.log(1 + x))


assert [round(g(k / 10), 3) for k in (1, 2, 5, 10)] == [-0.82, -0.947, -0.002, 4.73]
assert abs(min(range(1001), key=lambda k: g(k / 1000)) - 189) <= 1


@figure("p3-12-problem-valley-to-table", size=(FULL, 3.4), kind="graph",
        alt="A curve of the Gibbs energy against the extent from 0 to 1 mol. It starts at 0, falls to a lowest value of about minus 0.95 kJ near 0.19 mol, crosses "
            "zero at 0.5 mol, and climbs to 4.7 kJ at 1 mol.")
def valley_to_table(c):
    page(c, FULL, 3.4)
    f = ph.Frame(c, (0, 1), (-1.5, 5), box=(1.5, 0.95, 10.9, 7.7))
    f.axes("\\xi", "G_\\mathrm{sys}", "mol", "kJ", xticks=[k / 10 for k in range(11)], yticks=[-1.5 + 0.5 * k for k in range(14)],
           yticklabels=["" if k % 2 == 0 else f"{-1.5 + 0.5 * k:.0f}".replace("-", "−") for k in range(14)],
           xticklabels=["0", "", "0.2", "", "0.4", "", "0.6", "", "0.8", "", "1"])
    c.segment(f(0, 0), f(1, 0), width=0.7)
    f.curve(g, 0, 1, color=GIBBS, width=1.9, n=400)
