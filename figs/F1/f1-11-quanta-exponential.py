"""F1, Chapter 11, fig:cha-quanta-exponential. Three crowds of 1000 places, poor, middling and rich in packets: three straight lines."""

import math

from _f1_11 import HEAVY, LIGHT, MARK
from _f1_11b import bars
from _f1_11d import one_place

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

CROWDS = ((3000, HEAVY, 0.75, "3"), (1000, LIGHT, 0.5, "1"), (333, MARK, 0.25, r"\tfrac13"))


@figure("f1-11-quanta-exponential", size=(FULL, 2.5), aspect="auto", panels=2, share=False, kind="graph",
        alt="Left: bars for 1000 packets on 1000 places: 50, 25, 12.5 percent and so on, each half as high as the one before. Right: the same on a "
            "logarithmic axis, with a crowd that has 3 packets for each place and one with a third of a packet. Each crowd gives a straight row of "
            "points, and the richer crowd falls less steeply.")
def quanta_exponential(a, b):
    a.caption = "one packet for each place"
    pl.plot_frame(a, -0.7, 8.7, 0, 55, x=r"\text{packets}", y=r"\text{places in \%}", xticks=range(0, 9, 2), yticks=(0, 25, 50))
    bars(a, [100 * x for x in one_place(1000, 1000, 8)], LIGHT)
    b.caption = "three crowds, logarithmic axis"
    pl.plot_frame(b, -0.4, 11.2, -3, 0.15, x=r"\text{packets}", y=r"\text{places in \%}", xticks=range(0, 11, 2), yticks=(-3, -2, -1, 0),
                  yticklabels=("0.1", "1", "10", "100"))
    for packets, color, x, words in CROWDS:
        p = one_place(1000, packets, 10)
        assert all(abs(p[j + 1] / p[j] - x) < 0.005 for j in range(9)) and abs(p[0] - (1 - x)) < 0.002
        pts = [(j, math.log10(q)) for j, q in enumerate(p) if math.log10(q) > -3]
        b.segment((0, math.log10(1 - x)), (pts[-1][0], math.log10((1 - x) * x ** pts[-1][0])), color=color, width=1.0)
        for q in pts:
            b.point(q, color=color)
        b.label(pts[-1], words, pos="right", color=color, gap=5)
