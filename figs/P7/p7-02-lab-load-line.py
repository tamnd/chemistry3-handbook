"""P7, Chapter 2, fig:sit-lab-load-line. The current of a pile against the number of pairs, for two resistors."""

from _p7 import STRUT, page

from chb.figlib import FULL, MARK, figure
from chb.figlib import physics as ph

ONE, INSIDE = 0.90, 600.0                          # V and ohm for one pair, invented


def current(pairs, outside):
    """mA through the outer resistor."""
    return 1000 * pairs * ONE / (pairs * INSIDE + outside)


assert [round(current(n, 100), 2) for n in (1, 4)] == [1.29, 1.44] and round(current(4, 1e4), 2) == 0.29


@figure("p7-02-lab-load-line", size=(FULL, 2.6), kind="graph",
        alt="The current in milliamperes for one to eight pairs. With 100 ohm outside it is 1.29 for one pair and 1.44 for four, almost a "
            "level row of squares. With 10,000 ohm it grows from 0.08 for one pair to 0.29 for four and 0.49 for eight, almost in "
            "proportion.")
def load(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 8.5), (0, 1.6), box=(1.2, 1.15, 9.6, 5.6))
    f.axes("", "", "", "", xticks=range(9), yticks=(0, 0.5, 1.0, 1.5), over=0.15)
    c.helper(f(0, 1.5), f(8.5, 1.5))
    for outside, colour, square in ((100, "accent", False), (1e4, "ink", True)):
        f.curve(lambda n, r=outside: current(n, r), 0, 8.4, color=colour, width=0.8, dash="dotted")
        for n in range(1, 9):
            p = f(n, current(n, outside))
            if square:
                c.path([(p[0] - 0.09, p[1] - 0.09), (p[0] + 0.09, p[1] - 0.09), (p[0] + 0.09, p[1] + 0.09), (p[0] - 0.09, p[1] + 0.09)],
                       closed=True, color=colour, width=1.0, fill="white", layer=MARK)
            else:
                c.circle(p, 0.1, color=colour, width=1.1, fill="white", layer=MARK)
    c.text((9.8, f(0, 1.44)[1] - 0.12), STRUT + "100 ohm outside", pos="right", color="accent", gap=0)
    c.text((9.8, f(0, 1.62)[1] + 0.05), STRUT + "never more than this", pos="right", color="mutedtext", gap=0)
    c.text((9.8, f(0, current(8, 1e4))[1]), STRUT + "10,000 ohm outside", pos="right", gap=0)
    c.text((1.1, 5.9), STRUT + "current, mA", pos="above right", gap=0)
    c.text((5.4, 0.45), STRUT + "number of pairs")
