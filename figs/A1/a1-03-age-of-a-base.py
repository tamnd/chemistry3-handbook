"""A1, Chapter 3, fig:std-age. An open bottle with one litre of base. The two answers day by day, from diffusion through the neck."""

import math

from _a1_03 import BASE, GAS, INDICATOR, STRUT, bottle, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

D, WIDE, LONG = 1.6e-5, 0.02, 0.05       # m2/s for carbon dioxide in air, and the neck in metres
AIR = 425e-6 * 101325 / 8.314462 / 298.15                  # mol/m3 of carbon dioxide outside
DAY = 1000 * D * math.pi * WIDE ** 2 / 4 * AIR / LONG * 86400      # mmol in a day
AMOUNT = 100.6                           # mmol of base in one litre
assert round(DAY, 2) == 0.15 and round(100 * 30 * DAY / AMOUNT, 1) == 4.5


@figure("a1-03-age-of-a-base", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Left, an open bottle with one litre of base, and molecules of carbon dioxide above its neck. Right, the found base in percent of the first day, for 60 days. The indicator near pH 4 "
            "stays at 100 percent, the one at pH 8.3 falls in a line to 95.5 percent at 30 days and 91 percent at 60 days.")
def age(c):
    page(c, FULL, 2.4)
    bottle(c, 1.75, 0.35, 2.3, 3.6, ("base", "1 L"), fill="#F6E3CC", full=0.85, cap=False)
    for x, y in ((0.75, 5.2), (1.7, 5.5), (2.7, 5.1), (1.75, 4.6), (1.72, 3.6), (1.85, 3.15)):
        for d in (-0.13, 0, 0.13):
            c.circle((x + d, y), 0.075, n=16, fill="#3F3F46" if d == 0 else "#D62828", color="#27272A", width=0.4)
    c.arrow((2.5, 4.6), (2.5, 3.6), color=GAS, width=1.6)
    f = ph.Frame(c, (0, 62), (90, 101), box=(4.6, 1.05, 12.95, 5.35))
    f.axes("", "", "", "", xticks=(0, 10, 20, 30, 40, 50, 60), yticks=(90, 92, 94, 96, 98, 100), grid=True)
    c.curve(f.pts([0, 60], [100, 100]), color=BASE, width=2.2)
    c.curve(f.pts([0, 60], [100, 100 - 6000 * DAY / AMOUNT]), color=INDICATOR, width=2.2, dash="dashed")
    p, q = f(30, 100 - 3000 * DAY / AMOUNT), f(30, 100)
    c.arrow(q, p, color="ink", width=1.0, both=True)
    c.text((p[0] + 0.08, (p[1] + q[1]) / 2), STRUT + "4.5 \\%", pos="right")
    c.text(f(10, 100) + (0, 0.02), STRUT + "indicator near pH 4", pos="above right", color=BASE)
    c.text(f(1, 93), STRUT + "indicator at pH 8.3", pos="right", color=INDICATOR)
    c.text((4.75, 5.72), STRUT + "base, \\% of the first day", pos="right", color="mutedtext")
    c.text((12.95, 0.28), STRUT + "days without a stopper", pos="left", color="mutedtext")
