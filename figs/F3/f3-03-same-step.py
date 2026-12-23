"""F3, Chapter 3, fig:sca-same-step. The first result against the second in steps of 0.001 percent: how often they agree."""

import math

from _f3_03 import MEAN, READ, M, S, percent

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph


def below(x):
    """The share of the bell of the rod that lies below x."""
    return (1 + math.erf((x - M) / (S * math.sqrt(2)))) / 2


# The chance of each written result, when the readings follow the bell of the rod.
CHANCE = {k: below(k + 0.5) - below(k - 0.5) for k in range(40, 96)}
AGREE = sum(p * p for p in CHANCE.values())
assert abs(sum(CHANCE.values()) - 1) < 1e-9 and round(1 / AGREE) == 11
LOW, HIGH = 61, 75
TOP = max(CHANCE.values()) ** 2


@figure("f3-03-same-step", size=(WIDE, 3.0), aspect="auto", kind="graph",
        alt="A square of small cells. Across is the first result, from 0.061 to 0.075 percent, and upwards the second. "
            "The cells are dark in the middle, where a pair is likely, and pale at the edges. The cells of the diagonal, "
            "where both results are equal, have a red frame. Together they hold one pair in eleven.")
def same_step(c):
    c.view(0, 306, 0, 216)
    a = 11.7
    x0, y0 = 40, 27
    for i in range(LOW, HIGH + 1):
        for j in range(LOW, HIGH + 1):
            p = CHANCE[i] * CHANCE[j] / TOP
            x, y = x0 + (i - LOW) * a, y0 + (j - LOW) * a
            c.polygon([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], fill=tint(READ, 0.96 - 0.9 * p), width=0.25,
                      color="#FFFFFF")
    for i in range(LOW, HIGH + 1):
        x, y = x0 + (i - LOW) * a, y0 + (i - LOW) * a
        c.polygon([(x + 0.6, y + 0.6), (x + a - 0.6, y + 0.6), (x + a - 0.6, y + a - 0.6), (x + 0.6, y + a - 0.6)],
                  width=1.1, color=MEAN)
    for t in (62, 66, 70, 74):
        c.text((x0 + (t - LOW + 0.5) * a, y0 - 8), percent(t), gap=0)
        c.text((x0 - 3, y0 + (t - LOW + 0.5) * a), percent(t), pos="left", gap=0)
    n = HIGH - LOW + 1
    c.text((x0 + n * a / 2, y0 - 20), "first result, percent", gap=0)
    c.text((x0 - 36, y0 + n * a + 8), "second result, percent", pos="right", gap=0)
    r = x0 + n * a + 10
    c.text((r, y0 + n * a - 18), "Red frames:", pos="right", gap=0, color=MEAN)
    c.text((r, y0 + n * a - 29), "both equal", pos="right", gap=0, color=MEAN)
    c.text((r, y0 + n * a - 46), "together", pos="right", gap=0)
    c.text((r, y0 + n * a - 57), "1 pair in 11", pos="right", gap=0)
    c.text((r, y0 + 58), "dark: likely", pos="right", gap=0)
    c.text((r, y0 + 47), "pale: rare", pos="right", gap=0)
