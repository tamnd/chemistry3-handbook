"""P2, Chapter 4, fig:why-ways-against-split. The number of ways of each split of 4, 20 and 100 particles.

The still picture of interactive/ways-against-split.
"""

import math

from _p2_04 import W_100

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl

BIG = {4: "6", 20: r"184{,}756", 100: rf"{W_100 / 1e29:.1f} \times 10^{{29}}"}


@figure("p2-04-ways-against-split", size=(FULL, 2.35), panels=3, aspect="auto", share=False, kind="graph",
        alt="Three bar charts of the number of ways against the particles in the left half. With 4 particles the bars are "
            "1, 4, 6, 4, 1. With 20 particles the bars form a hill around 10 with 184,756 ways at the top. With 100 "
            "particles they form a narrow peak around 50 with 1.0 times 10 to the 29 ways at the top.")
def ways_against_split(*panels):
    for c, n in zip(panels, (4, 20, 100), strict=True):
        w = [math.comb(n, k) for k in range(n + 1)]
        top = max(w)
        step = n / 2 if n > 4 else 1
        ticks = [i * step for i in range(int(n / step) + 1)]
        pl.plot_frame(c, -0.04 * n - 0.5, 1.04 * n + 0.5, 0, 1.18, x="", y="", xticks=ticks, yticks=(), grid=False)
        half = 0.4 if n < 100 else 0.5
        for k, v in enumerate(w):
            if v / top > 0.002:
                c.polygon([(k - half, 0), (k + half, 0), (k + half, v / top), (k - half, v / top)],
                          fill=tint("accent", 0.35), color="accent", width=0.5 if n < 100 else 0.2)
        c.label((n / 2, 1.0), BIG[n], pos="above", gap=3)
        c.caption = f"{n} particles"
