"""F3, Chapter 10, fig:odd-not-the-sample. Ten bags of sand, one with a grain of gold (made up)."""

import math

from _f3_10 import FAR, farthest, limit, mean, median, near, stdev, tint

from chb.figlib import FULL, figure

GOLD = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0.3]
assert median(GOLD) == 0 and near(mean(GOLD), 0.03, 9) and farthest(GOLD) > limit(10) and near(stdev(GOLD) / math.sqrt(10), 0.03, 9)


@figure("f3-10-not-the-sample", size=(FULL, 1.5), kind="drawing",
        alt="Ten sand bags in a row. Under nine of them stands 0, and under the tenth, which has a yellow grain, 0.3 grams. Below: the median "
            "is 0, the mean is 0.03 grams for each bag.")
def not_the_sample(c):
    sand = "#D9C6A0"
    for k, g in enumerate(GOLD):
        x = 1.32 * k
        c.polygon([(x + 0.02, 0.0), (x + 1.0, 0.0), (x + 1.08, 0.5), (x + 0.92, 1.05), (x + 0.66, 1.25), (x + 0.36, 1.25), (x + 0.1, 1.05), (x - 0.06, 0.5)],
                  fill=sand, color="#7A6235", width=0.8)
        c.polygon([(x + 0.36, 1.25), (x + 0.66, 1.25), (x + 0.8, 1.55), (x + 0.22, 1.55)], fill=tint(sand, 0.4), color="#7A6235", width=0.8)
        c.segment((x + 0.32, 1.25), (x + 0.7, 1.25), color="#7A6235", width=1.6)
        if g:
            c.polygon([(x + 0.4, 0.45), (x + 0.55, 0.4), (x + 0.68, 0.5), (x + 0.62, 0.66), (x + 0.45, 0.65)], fill="#F2C230", color="#7A5A00", width=0.8)
        c.text((x + 0.51, -0.4), "0.3 g" if g else "0", pos="center", color=FAR if g else "ink", gap=0)
    c.text((6.45, -1.05), "median 0 g, mean 0.03 g for each bag", pos="center", gap=0)
