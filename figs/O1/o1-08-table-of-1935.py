"""O1, Chapter 8, fig:sub-table-1935. The rates of both clocks, brought to the same amounts at 30.0 degrees."""

import numpy as np
from _o1_08 import EXCHANGE, HAND, TURNED, TURNING, page, tint, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

A, B = np.array(EXCHANGE), np.array(TURNING)
assert (round(A.mean(), 2), round(B.mean(), 2)) == (3.00, 2.88)


@figure("o1-08-table-of-1935", size=(FULL, 2.3), kind="drawing",
        alt="Two rows of points on one axis from 2 to 4. The first clock, new iodine, has five runs: 2.43, 3.04, 3.06, 3.15 and 3.32, with "
            "the mean 3.00 and a band of 0.25 on each side. The second clock, pairs, has three runs: 2.86, 2.88 and 2.89, with the mean 2.88 "
            "and a narrow band of 0.03. The second mean lies in the band of the first one.")
def table_1935(c):
    page(c, FULL, 2.3)
    f = ph.Frame(c, (2.2, 3.6), (0, 2), box=(4.3, 1.0, 12.9, 5.3))
    x = lambda v: f(v, 0)[0]
    y = lambda v: f(2.2, v)[1]
    for row, vals, mean, err, colour, name, unit in ((1.5, A, 3.00, 0.25, "ink", "First clock", "new iodine"), (0.5, B, 2.88, 0.03, TURNED, "Second clock", "pairs")):
        c.polygon([(x(mean - err), y(row - 0.36)), (x(mean + err), y(row - 0.36)), (x(mean + err), y(row + 0.36)), (x(mean - err), y(row + 0.36))],
                  fill=tint(colour, 0.85), color=None)
        c.segment((x(mean), y(row - 0.36)), (x(mean), y(row + 0.36)), color=colour, width=1.2)
        for k, v in enumerate(vals):
            c.circle((x(v), y(row) + (0.16 if k % 2 else -0.16)), 0.085, fill=colour, color="white", width=0.5)
        words(c, 0.2, y(row) + 0.45, name, colour, "right")
        words(c, 0.2, y(row) - 0.02, unit, "mutedtext", "right")
        words(c, 0.2, y(row) - 0.5, r"$%.2f \pm %.2f$" % (mean, err), colour, "right")
        words(c, x(mean), y(row + 0.36) + 0.25, "mean", colour)
    c.path([(4.3, 1.0), (12.9, 1.0)], color="ink", width=0.8)
    for v in (2.2, 2.4, 2.6, 2.8, 3.0, 3.2, 3.4, 3.6):
        c.segment((x(v), 1.0), (x(v), 0.9), color="ink", width=0.8)
        c.text((x(v), 0.62), "%.1f" % v)
    words(c, 8.6, 0.15, r"rate in $10^{-5}$ mol/(L s)", "mutedtext")
