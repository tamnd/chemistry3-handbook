"""F1, Chapter 11, fig:cha-small-samples. Ten groups with 10 coins each, and ten groups with 100 coins each."""

import random

from _f1_11 import HEAVY, LIGHT, MARK

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl

SEED = 1
_RNG = random.Random(SEED)
SMALL = [sum(_RNG.random() < 0.5 for _ in range(10)) for _ in range(10)]
LARGE = [sum(_RNG.random() < 0.5 for _ in range(100)) for _ in range(10)]


@figure("f1-11-small-samples", size=(FULL, 2.3), aspect="auto", panels=2, share=False, kind="graph",
        alt=f"Two graphs with one dot for each of ten groups. Left, 10 coins each: the heads are {', '.join(map(str, SMALL))} of 10, far above and far below one half. "
            f"Right, 100 coins each: {', '.join(map(str, LARGE))} of 100, all but one within 0.09 of one half.")
def small_samples(a, b):
    assert sum(abs(k - 5) >= 2 for k in SMALL) >= 2 and all(35 <= k <= 65 for k in LARGE)
    for c, n, counts, color in ((a, 10, SMALL, HEAVY), (b, 100, LARGE, LIGHT)):
        c.caption = f"{n} coins in each group"
        s = 0.5 / n ** 0.5
        pl.plot_frame(c, 0, 11, 0, 1, x=r"\text{group}", y=r"\text{share of heads}" if n == 10 else "", xticks=(1, 5, 10), yticks=(0, 0.25, 0.5, 0.75, 1))
        c.polygon([(0, 0.5 - s), (11, 0.5 - s), (11, 0.5 + s), (0, 0.5 + s)], fill=tint(MARK, 0.75), color="none", width=0)
        c.segment((0, 0.5), (11, 0.5), width=0.8)
        for i, k in enumerate(counts):
            c.segment((i + 1, 0.5), (i + 1, k / n), color=color, width=1.0)
        c.points([(i + 1, k / n) for i, k in enumerate(counts)], color=color, r=3)
