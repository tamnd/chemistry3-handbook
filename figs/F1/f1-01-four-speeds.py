"""F1, Chapter 1, fig:uni-four-speeds. The speeds of nitrogen at 25 °C, with sqrt(RT/M) and three speeds that people ask for."""

import math

from _f1_01 import NUMBER, R, UNIT, WHOLE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

M = 0.0280134                                     # kg/mol, nitrogen
UNITS = math.sqrt(R * 298.15 / M)


def share(v):
    """The share of the molecules for each m/s of the range, for v in m/s."""
    x = v / UNITS
    return math.sqrt(2 / math.pi) * x * x * math.exp(-x * x / 2) / UNITS


MARKS = [(math.sqrt(2) * UNITS, "most common"), (math.sqrt(8 / math.pi) * UNITS, "mean"), (math.sqrt(3) * UNITS, "root of the mean square")]
assert round(UNITS) == 297 and [round(v) for v, _ in MARKS] == [421, 475, 515]
assert abs(sum(share(v) for v in range(4000)) - 1) < 1e-6 and max(range(2000), key=share) == 421


@figure("f1-01-four-speeds", size=(FULL, 2.9), kind="graph",
        alt="A curve with one hump over speeds from 0 to 1400 metres per second. A dashed line at 297 marks the speed that the units give. "
            "Three points on the curve mark 421, the most common speed, 475, the mean speed, and 515, the root of the mean square.")
def four_speeds(c):
    f = ph.Frame(c, (0, 1400), (0, 0.0023), box=(0, 0, 11.4, 4.9))
    f.axes("", "", xticks=[0, 200, 400, 600, 800, 1000, 1200], yticks=[])
    c.text((11.4, -0.95), "speed in m/s", pos="left", gap=0)
    c.text((0.0, 5.3), "share of the molecules", pos="right", gap=0)
    c.path([f(v, share(v)) for v in range(0, 1401, 10)], color="ink", width=1.6)
    c.segment(f(UNITS, 0), f(UNITS, 0.00208), color=UNIT, width=1.3, dash="dashed")
    x, y = f(UNITS, 0.00208)
    c.text((x - 0.1, y + 0.05), r"$\sqrt{RT/M}$, 297", pos="left", gap=0, color=UNIT)
    for (v, words), high in zip(MARKS, (0.00222, 0.00201, 0.0018), strict=True):
        x, y = f(v, share(v))
        c.segment(f(v, 0), (x, y), color=NUMBER, width=0.9)
        c.circle((x, y), 0.1, fill=WHOLE, color="none")
        at = f(690, high)
        c.segment((x + 0.13, y + 0.02), (at[0] - 0.15, at[1]), color="muted", width=0.7)
        c.text(at, f"{words}, {round(v)}", pos="right", gap=0, color=WHOLE)
