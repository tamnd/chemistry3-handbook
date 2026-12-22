"""F1, Chapter 11, fig:cha-drown. Ten heads at the start, and what is expected after them."""

import math

from _f1_11 import HEAVY, LIGHT, MARK

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

TOTAL = [10 * 10 ** (i / 20) for i in range(61)]           # 10 to 10,000 throws


@figure("f1-11-drown", size=(FULL, 2.2), aspect="auto", panels=2, share=False, kind="graph",
        alt="Two graphs over the number of throws, from 10 to 10,000 on a logarithmic axis. Left: heads minus half stays on a flat line at 5. Right: "
            "the share of heads falls from 1 at 10 throws to 0.55 at 100 and to 0.5005 at 10,000.")
def drown(a, b):
    ticks = {"xticks": (1, 2, 3, 4), "xticklabels": ("10", "100", "1,000", "10,000")}
    a.caption = "heads minus half"
    pl.plot_frame(a, 1, 4, 0, 8, x=r"\text{throws}", y="", yticks=(0, 5), **ticks)
    a.segment((1, 5), (4, 5), color=HEAVY, width=1.8)
    b.caption = "share of heads"
    pl.plot_frame(b, 1, 4, 0.4, 1, x=r"\text{throws}", y="", yticks=(0.5, 0.75, 1), **ticks)
    share = [(10 + (n - 10) / 2) / n for n in TOTAL]
    assert share[0] == 1 and math.isclose(share[20], 0.55) and round(100 * 5010 / 10010, 2) == 50.05
    b.segment((1, 0.5), (4, 0.5), color=MARK, width=1.0, dash="dashed")
    b.path([(math.log10(n), s) for n, s in zip(TOTAL, share, strict=True)], color=LIGHT, width=1.8)
