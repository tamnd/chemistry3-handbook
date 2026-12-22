"""F1, Chapter 11, fig:cha-lab-results. The 25 simulated throws against the exact chances, and the share of heads as the throws are joined."""

import math

from _f1_11 import HEAVY, LIGHT, MARK
from _f1_11b import COINS20, bars
from _f1_11f import OURS

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl


@figure("f1-11-lab-results", size=(FULL, 2.5), aspect="auto", panels=2, share=False, kind="graph",
        alt="Left: bars for the expected number of 25 throws with 2 to 18 heads, up to 4.4 at 10, and dots for a simulated lab, with 7 at 9 heads, 3 at 10 and 6 at 11. Right: the share of heads "
            "against the number of throws that are joined. It starts at 55 percent, moves within a band that narrows, and ends at 49.2 percent after 25 throws.")
def lab_results(a, b):
    a.caption = "25 throws"
    pl.plot_frame(a, 1, 19, 0, 7.6, x=r"\text{heads}", y=r"\text{throws}", xticks=(5, 10, 15), yticks=(0, 2, 4, 6), grid=False)
    bars(a, [25 * x for x in COINS20[2:19]], tint(LIGHT, 0.4), first=2)
    a.points([(k, OURS.count(k)) for k in range(2, 19)], color=HEAVY, r=2.4)
    assert OURS.count(9) == 7 and OURS.count(11) == 6 and OURS.count(10) == 3
    b.caption = "throws joined"
    pl.plot_frame(b, 0, 26, 34, 66, x=r"\text{throws}", y=r"\text{heads in \%}", xticks=(1, 5, 10, 15, 20, 25), yticks=(40, 50, 60))
    edge = [(n / 4, 50 / math.sqrt(20 * n / 4)) for n in range(4, 101)]
    b.polygon([(n, 50 + s) for n, s in edge] + [(n, 50 - s) for n, s in reversed(edge)], fill=tint(MARK, 0.8), color="none", width=0)
    b.segment((0, 50), (26, 50), color="ink", width=0.7)
    share = [(n, 5 * sum(OURS[:n]) / n) for n in range(1, 26)]
    assert [round(share[n - 1][1], 1) for n in (1, 5, 25)] == [55.0, 47.0, 49.2]
    b.path(share, color=HEAVY, width=1.2)
    b.points(share, color=HEAVY, r=1.6)
