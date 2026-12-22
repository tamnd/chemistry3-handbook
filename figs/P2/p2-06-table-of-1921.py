"""P2, Chapter 6, fig:fas-table-of-1921. How to read a table of 1921: a part of run 26, typed again, with marks."""

import math

import numpy as np
from _p2_06 import MARK, N2O5, PI_26, _run26

from chb.figlib import BACK, FULL, figure, tint

ROWS = [3, 4, 5, 6, 8, 9, 10, 38, np.inf]              # min
T = list(_run26["t_min"])
TABLE = [[_run26[k][T.index(t)] for k in ("t_min", "P_mmHg", "rise_mmHg", "p_mmHg", "k_e3_per_min")] for t in ROWS]
WRONG = "#8E2430"
# the start pressure is the pentoxide of the start, 331.3 mmHg, so the rise is the pressure less 331.3
RISE = {t: round(row[1] - PI_26, 1) for t, row in zip(ROWS, TABLE, strict=True)}
assert [t for t, row in zip(ROWS, TABLE, strict=True) if math.isfinite(t) and abs(RISE[t] - row[2]) > 0.01] == [9]
assert RISE[9] == 208.5 and TABLE[5][1:3] == [539.8, 207.7] and round(539.0 - PI_26, 1) == 207.7
K4 = 1000 * math.log((PI_26 - TABLE[0][3]) / (PI_26 - TABLE[1][3]))                  # over one minute
assert abs(K4 - TABLE[1][4]) < 0.3                     # the printed 89.5 comes from the rows of 3 and 4 min
XS = (2.0, 6.6, 11.6, 16.8, 21.8)                      # the right ends of the numbers, less one half


@figure("p2-06-table-of-1921", size=(FULL, 3.5), kind="drawing",
        alt="A part of a table of 1921, typed again, for run 26 at 55 degrees Celsius. The columns are the time, the "
            "pressure, its rise, the N2O5 that has reacted, and 1000 k. Marks show that one k comes from two rows, "
            "that the last row gives all the N2O5, 331.3 millimetres of mercury, and that 539.8 at 9 minutes is a "
            "misprint: less 331.3 it gives 208.5, but the table has 207.7.")
def table_of_1921(c):
    head = (("time", "min"), ("pressure", "mmHg"), ("rise", "mmHg"), ("reacted", "mmHg"), ("1000 $k$", "1/min"))
    for x, (word, unit) in zip(XS, head, strict=True):
        c.text((x, 2.7), "\\strut " + word, pos="center")
        c.text((x, 1.4), "\\strut " + unit, pos="center", color="muted")
    n = len(ROWS)

    def y(i):
        return -1.5 * i - (0.0 if i < 7 else 1.0 if i < 8 else 1.4)
    for h in (3.8, 0.8, y(n - 1) - 0.95):
        c.segment((-0.2, h), (24.0, h), width=1.0 if h != 0.8 else 0.6)
    c.path([(14.4, y(n - 1) - 0.75), (19.2, y(n - 1) - 0.75), (19.2, 0.6), (14.4, 0.6)], closed=True, color=None,
           fill=tint(N2O5, 0.82), layer=BACK)
    for i, row in enumerate(TABLE):
        for j, (x, v) in enumerate(zip(XS, row, strict=True)):
            if not np.isnan(v):
                c.label((x, y(i)), r"\infty" if np.isinf(v) else f"{v:.0f}" if j == 0 else f"{v:.1f}", pos="center")
    for x in XS[:4]:
        c.label((x, (y(6) + y(7)) / 2), r"\cdots", pos="center", color="muted")
    # one k comes from two rows
    c.path([(24.2, y(0)), (24.8, y(0)), (24.8, y(1)), (24.2, y(1))], color=MARK, width=1.0)
    c.text((25.0, y(0) + 0.1), "one $k$ comes from", pos="right", color=MARK, gap=3)
    c.text((25.0, y(1) + 0.1), "3 min and 4 min", pos="right", color=MARK, gap=3)
    # the misprint
    i = ROWS.index(9)
    c.path([(XS[1] + 2.1 * math.cos(a), y(i) + 0.82 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 73)],
           color=WRONG, width=1.3)
    c.text((25.0, y(i) + 1.6), "a misprint:", pos="right", color=WRONG, gap=3)
    c.label((25.0, y(i) + 0.1), "539.8 - 331.3 = 208.5", pos="right", color=WRONG, gap=3)
    c.text((25.0, y(i) - 1.4), "the table has 207.7", pos="right", color=WRONG, gap=3)
    # the last row
    c.path([(14.6, y(n - 1) - 0.7), (19.0, y(n - 1) - 0.7), (19.0, y(n - 1) + 0.7), (14.6, y(n - 1) + 0.7)], closed=True,
           color=N2O5, width=1.1)
    c.segment((19.0, y(n - 1)), (25.0, y(n - 1)), color=N2O5, width=0.8)
    c.text((25.0, y(n - 1)), "all the N$_2$O$_5$", pos="right", color=N2O5, gap=3)
