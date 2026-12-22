"""F2, Chapter 5, fig:mak-budget. What each step adds to the error of 250 mL of 0.150 mol/L sodium chloride, and all of them together."""

import math

from _f2_05 import DEEP, PUSH, WATER, tint

from chb.figlib import WIDE, figure

SHARES = [("mass, one step of 0.01 g", 100 * 0.01 / (0.150 * 0.250 * 58.44)), ("purity of the salt", 0.1), ("flask, the limit", 100 * 0.12 / 250),
          ("ring, half a millimetre", 100 * math.pi * 0.75 ** 2 * 0.05 / 250), ("beaker, after two rinses", 1.0 * (0.5 / 10.5) ** 2)]
ALL = math.sqrt(sum(s ** 2 for _, s in SHARES))
assert abs(ALL - 0.471) < 0.001 and [round(s, 3) for _, s in SHARES] == [0.456, 0.1, 0.048, 0.035, 0.002]


@figure("f2-05-budget-of-a-solution", size=(WIDE, 2.9), kind="graph",
        alt="Six bars in percent of the concentration. Mass 0.46, purity 0.1, flask 0.05, ring 0.04, beaker 0.002, and all together 0.47.")
def budget(c):
    x0, k = 4.6, 13.0
    for v in (0, 0.1, 0.2, 0.3, 0.4, 0.5):
        c.segment((x0 + k * v, -0.9), (x0 + k * v, 5.5), color="light" if v else "ink", width=0.4)
        c.text((x0 + k * v, -0.95), f"{v:g}", pos="below", size="footnotesize", tick=True)
    c.text((x0 + 0.25 * k, -1.5), "\\% of the concentration", pos="below")
    for i, (name, s) in enumerate([*SHARES, ("all together", ALL)]):
        y = 4.75 - 0.9 * i - (0.25 if i == 5 else 0)
        c.text((x0 - 0.15, y + 0.27), name, pos="left")
        c.path([(x0, y), (x0 + k * s, y), (x0 + k * s, y + 0.55), (x0, y + 0.55)], closed=True, fill=tint(PUSH, 0.55) if i in (0, 5) else DEEP, color=PUSH if i in (0, 5) else WATER, width=0.8)
        c.text((x0 + k * s + 0.1, y + 0.27), ("0.46", "0.1", "0.05", "0.04", "0.002", "0.47")[i], pos="right")
