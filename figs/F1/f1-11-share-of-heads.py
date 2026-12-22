"""F1, Chapter 11, fig:cha-share-of-heads. Ten thousand throws in a row: the number of heads runs away from half, the share towards it."""

import math

from _f1_11 import HEAVY, LIGHT, MARK
from _f1_11c import surplus

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl

N, STEP = 10000, 50


@figure("f1-11-share-of-heads", size=(FULL, 2.4), aspect="auto", panels=2, share=False, kind="graph",
        alt="Two graphs over 0 to 10,000 throws. Left: heads minus half of the throws. The line wanders between 19 above and 70 below, and the band "
            "around zero gets wider. Right: the share of heads. The line starts far from one half and runs close to it, and the band gets "
            "narrower.")
def share_of_heads(a, b):
    line = surplus(1, N)
    assert (line[100], line[1000], line[N]) == (-7, 15, -57) and max(map(abs, line)) < 100
    ends = [surplus(run, N)[-1] for run in range(1, 200)]               # the rule against the exact spread of 50
    assert abs(sum(ends) / len(ends)) < 3 * 50 / len(ends) ** 0.5 and 44 < (sum(x * x for x in ends) / len(ends)) ** 0.5 < 56
    ks = range(0, N + 1, STEP)
    a.caption = "heads minus half"
    pl.plot_frame(a, 0, N, -100, 100, x=r"\text{throws}", y="", xticks=(0, 5000, 10000), xticklabels=("0", "5,000", "10,000"), yticks=(-100, -50, 0, 50, 100))
    a.polygon([(k, math.sqrt(k) / 2) for k in ks] + [(k, -math.sqrt(k) / 2) for k in reversed(ks)], fill=tint(MARK, 0.75), color="none", width=0)
    a.segment((0, 0), (N, 0), width=0.8)
    a.path([(k, line[k]) for k in ks], color=HEAVY, width=1.1)
    b.caption = "share of heads"
    pl.plot_frame(b, 0, N, 0.4, 0.6, x=r"\text{throws}", y="", xticks=(0, 5000, 10000), xticklabels=("0", "5,000", "10,000"), yticks=(0.4, 0.45, 0.5, 0.55, 0.6))
    cut = [k for k in range(25, N + 1, 25)]
    b.polygon([(k, 0.5 + 0.5 / math.sqrt(k)) for k in cut] + [(k, 0.5 - 0.5 / math.sqrt(k)) for k in reversed(cut)], fill=tint(MARK, 0.75),
              color="none", width=0)
    b.segment((0, 0.5), (N, 0.5), width=0.8)
    b.path([(k, 0.5 + line[k] / k) for k in cut if abs(line[k] / k) < 0.1], color=LIGHT, width=1.1)
