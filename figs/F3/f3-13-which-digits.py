"""F3, Chapter 13, fig:con-which-digits. What it costs to cut the gas constant, beside three kinds of work."""

import math

from _f3_13 import FIXED, READ, tint
from _f3_13c import CUTS

from chb.figlib import BACK, FULL, figure

WORK = [(1e-2, "kitchen"), (1e-3, "good glass"), (1e-4, "good balance")]


@figure("f3-13-which-digits", size=(FULL, 2.3), kind="graph",
        alt="Bars on a scale where each step is a factor of ten. The gas constant cut to 8 is wrong by 4 percent, to 8.3 by 0.17 percent, to 8.31 by 0.05 percent, "
            "to 8.314 by 6 parts in a hundred thousand and to 8.3145 by 5 parts in a million. Lines mark 1 percent for kitchen work, 0.1 percent for good glass and "
            "0.01 percent for a good balance.")
def which_digits(c):
    x0, u = 1.9, 2.0                                                        # x0 is 1e-6
    for t, word in enumerate(("1 in a million", "", "0.01 percent", "0.1 percent", "1 percent")):
        c.path([(x0 + u * t, 0.4), (x0 + u * t, 4.35)], color="light", width=0.4, layer=BACK)
        if word:
            c.text((x0 + u * t, 0.05), word, pos="center", size="footnotesize")
    c.segment((x0, 0.4), (x0 + 5.3 * u, 0.4), width=0.7)
    for i, (digits, cost) in enumerate(CUTS):
        y, end = 4.0 - 0.75 * i, x0 + u * (math.log10(cost) + 6)
        c.text((0.2, y), digits, pos="right", gap=0)
        c.polygon([(x0, y - 0.22), (end, y - 0.22), (end, y + 0.22), (x0, y + 0.22)], fill=tint(READ, 0.35), color=READ, width=0.8)
    for limit, name in WORK:
        x = x0 + u * (math.log10(limit) + 6)
        c.path([(x, 0.4), (x, 4.6)], color=FIXED, width=1.0, dash="dashed")
        c.text((x, 4.85), name, pos="center", color=FIXED)
    c.text((x0 + 2 * u, -0.5), "relative error from cutting the digits", pos="center")
