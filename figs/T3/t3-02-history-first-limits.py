"""T3, Chapter 2, fig:hzx-history-first-limits. The first limits for the air at work on a line of years."""

from _t3 import MARK, MASS, page, words
from _t3_02 import axis
from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("t3-02-history-first-limits", size=(FULL, 2.6), kind="story",
        alt="A line of years from 1880 to 1950 with four marks. 1883, Max Gruber, carbon monoxide, one limit. 1921, an office for "
            "mines, 33 substances. 1945, Warren Cook, 132 chemicals on one list. 1946, the first list of the hygienists.")
def views(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (1880, 1950), (0, 1), box=(0.9, 2.9, 12.6, 5.9))
    axis(c, 0.7, 12.9, 2.9, [(f(k, 0)[0], str(k) if k % 20 == 0 else "") for k in range(1880, 1951, 10)])
    E = [(1883, 5.6, ["1883", "Max Gruber:", "one gas,", "one limit"], 1.75, 1), (1921, 5.6, ["1921", "an office", "for mines:", "33 substances"], 7.75, 1),
         (1945, 5.6, ["1945", "Warren Cook:", "132 chemicals", "on one list"], 11.6, 1), (1946, 1.1, ["1946", "the first list", "of the hygienists"], 11.6, 0)]
    for year, y, t, x, up in E:
        p = f(year, 0)
        c.circle(tuple(p), 0.09, fill=MASS, color=MASS, layer=MARK)
        c.segment((p[0], p[1]), (x, 4.75 if up else 1.65), color=MASS, width=0.8)
        words(c, x, y, t, line=0.42)
