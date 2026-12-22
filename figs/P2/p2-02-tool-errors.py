"""P2, Chapter 2, fig:sol-tool-errors. The errors of the vinegar lab as squares: areas add, lengths do not."""

import math

from _p2_02 import MARK, tint

from chb.figlib import FULL, figure

ERRORS = (("sodium hydroxide", 100 * 0.0005 / 0.1000), ("burette", 100 * 0.05 / 20.87), ("pipette", 100 * 0.06 / 25.00),
          ("vinegar", 100 * 0.02 / 10.00), ("flask", 100 * 0.1 / 100.0))
SUM = math.sqrt(sum(e * e for _, e in ERRORS))
assert [round(e, 2) for _, e in ERRORS] == [0.5, 0.24, 0.24, 0.2, 0.1] and round(SUM, 2) == 0.64
SCATTER = 0.12
assert round(math.hypot(SUM, SCATTER), 2) == 0.66 and round(0.5 ** 2 / SUM ** 2, 1) == 0.6
UNIT = 7.0                                       # side of a square for one percent


@figure("p2-02-tool-errors", size=(FULL, 1.75), kind="graph",
        alt="Five squares whose sides are the errors in percent: sodium hydroxide 0.5, burette 0.24, pipette 0.24, vinegar "
            "0.2, flask 0.1. The sixth square, after an equals sign, has the area of the five together and the side 0.64. "
            "Six tenths of it come from the sodium hydroxide.")
def tool_errors(c):
    x = 0.0
    for k, (name, e) in enumerate((*ERRORS, ("together", SUM))):
        s, slot = UNIT * e, max(UNIT * e, 2.9)
        left = x + (slot - s) / 2
        c.path([(left, 0), (left + s, 0), (left + s, s), (left, s)], closed=True, width=0.6,
               fill=tint(MARK, 0.1 if k == 5 else 0.55))
        c.text((x + slot / 2, s + 0.4), f"{e:.2f}" if k else "0.5")
        c.text((x + slot / 2, -0.55), name)
        x += slot
        if k < 5:
            c.text((x + 0.5, 0.5), "=" if k == 4 else "+")
            x += 1.0
