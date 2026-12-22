"""P2, Chapter 4, fig:why-wide-strips. The data lab: the same area cut into six strips and into 28."""

from _p2_04 import ICE_HEIGHTS, WATER, WIDE_ROWS, ZERO_C, cp_ice, strips

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl


@figure("p2-04-wide-strips", size=(FULL, 2.7), panels=2, aspect="auto", share=True, kind="graph",
        alt="Two graphs of the heat capacity of ice divided by the temperature, from 0 to 273 kelvin. On the left the area is "
            "cut into six wide strips with straight sloping tops. The first top runs well below the curve and leaves a dark "
            "piece out; the sum is 36.86. On the right there are 28 narrow strips, their tops follow the curve, and the sum "
            "is 37.95.")
def wide_strips(*panels):
    curve = [(0, 0)] + [(t, cp_ice(t) / t) for t in range(1, 274)]
    for c, rows, words in zip(panels, (WIDE_ROWS, ICE_HEIGHTS), ("6 strips", "28 strips"), strict=True):
        pl.plot_frame(c, 0, 290, 0, 0.18, x="T", y="C_{p,\\mathrm{m}}/T", xunit="K", yunit="J/(mol\\,K^2)",
                      xticks=(0, 100, 200), yticks=(0, 0.05, 0.10, 0.15), yticklabels=("0", "0.05", "0.10", "0.15"), grid=False)
        c.polygon([*curve, (ZERO_C, 0)], fill=WATER, color=None)
        for (a, u), (b, v) in zip(rows, rows[1:], strict=False):
            c.polygon([(a, 0), (a, u), (b, v), (b, 0)], fill=tint(WATER, 0.75), color="white", width=0.6)
        c.path(curve, color=WATER, width=1.2)
        c.segment((0, 0), (285, 0), width=0.7)
        for t, h in rows:
            c.point((t, h), size=1.6 if len(rows) > 9 else 2.6, color="ink")
        c.caption = f"{words}, {strips(rows):.2f} J/(mol K)"
