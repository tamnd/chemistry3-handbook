"""T6, Chapter 13, section 5. Twenty chains from each vessel."""

import math

from _t6 import LINE, REAL, TANK, page, says, words
from _vessels import batch, tank

from chb.figlib import FULL, MARK, figure

H = 2.75

ORDER = (7, 15, 2, 11, 19, 5, 0, 13, 9, 17, 3, 12, 6, 18, 1, 10, 16, 4, 14, 8)


@figure("t6-13-chains-in-a-batch-and-a-tank", size=(FULL, H), kind="drawing",
        alt="Forty chains drawn as horizontal lines. The twenty from a batch are nearly equal, between 82 and 118 units. The twenty from a tank run from 2 to more than 300 units, many short and a few long. The mean is 100 in both cases.")
def draw(c):
    page(c, FULL, H)
    batch = [82, 86, 89, 91, 93, 95, 96, 98, 99, 100, 100, 101, 103, 104, 105, 107, 109, 111, 113, 118]
    tank = [round(math.log(1 - (i + 0.5) / 20) / math.log(100 / 101)) for i in range(20)]
    for x0, title, sizes, col in ((0.7, "a batch", batch, REAL), (5.0, "a tank", tank, TANK)):
        words(c, x0 + 1.05, 6.5, title, colour=col)
        for k, n in enumerate(sizes):
            y = 6.0 - 0.215 * (ORDER[k])
            c.segment((x0, y), (x0 + 0.021 * n, y), color=col, width=2.2)
            c.circle((x0, y), 0.05, fill=col, color=col, width=0.4, layer=MARK)
        c.segment((x0 + 2.1, 1.6), (x0 + 2.1, 6.25), color=LINE, width=1.0, dash="dashed")
        c.path([(x0, 1.45), (x0 + (2.9 if x0 < 2 else 8.1), 1.45)], width=1.0, arrow="->")
        for n in (0, 100) if x0 < 2 else (0, 100, 200, 300):
            c.segment((x0 + 0.021 * n, 1.37), (x0 + 0.021 * n, 1.45), width=0.8)
            words(c, x0 + 0.021 * n, 1.12, str(n))
        words(c, x0 + (1.5 if x0 < 2 else 4.0), 0.68, "units in the chain", colour="mutedtext")
    says(c, 13.35, 0.2, "drawn from the two laws, mean 100")
