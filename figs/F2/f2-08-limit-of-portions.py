"""F2, Chapter 8, fig:dis-limit. The share that stays in the water when 90 mL are used in n equal parts, K = 3, 100 mL of water."""

import math

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

E = 3 * 90 / 100
LEFT = {n: 100 * (1 + E / n) ** -n for n in range(1, 11)}
assert [round(LEFT[n], 1) for n in (1, 2, 3, 5)] == [27.0, 18.1, 14.6, 11.5]
FLOOR = 100 * math.exp(-E)
assert round(FLOOR, 1) == 6.7 and round(LEFT[10], 1) == 9.2


@figure("f2-08-limit-of-portions", size=(WIDE, 2.5), kind="graph",
        alt="Points that fall from 27.0 percent for one part to 18.1 for two, 14.6 for three, 11.5 for five and 9.2 for ten. A dashed line at 6.7 percent is the floor.")
def limit(c):
    f = ph.Frame(c, (0, 10.8), (0, 31), box=(0, 0, 8.4, 4.4))
    f.axes("", "", "", "", xticks=(1, 2, 3, 5, 10), yticks=(0, 10, 20, 30), xticklabels=("1", "2", "3", "5", "10"), yticklabels=("0", "10", "20", "30"))
    c.text(f(0, 31) + (0.2, 0.25), "left in the water, \\%", pos="right")
    c.text(f(10.8, 0) + (0, -0.75), "number of equal parts", pos="left")
    c.helper(f(0, FLOOR), f(10.8, FLOOR))
    c.text(f(10.8, FLOOR) + (0, -0.05), "endless parts: 6.7", pos="below left")
    for n, y in LEFT.items():
        c.circle(f(n, y), 0.11, fill="series1", color="series1")
        if n in (1, 2, 3, 5, 10):
            c.text(f(n, y), f"{y:.1f}", pos="above right" if n < 3 else "above", size="footnotesize")
