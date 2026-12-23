"""S13, Chapter 6, fig:tea-lab-strips. A finished strip of paper: the first eight prices of silicon, the steps and the fence."""

from _s13 import page
from _s13_06 import PRICES, WOOD, eV, fence_after

from chb.figlib import FULL, figure, tint

SI = [float(eV(v)) for v in PRICES["Si"][:8]]
K, LEAP = fence_after(SI)
assert K == 4 and f"{LEAP:.1f}" == "3.7"


@figure("s13-06-lab-strips", size=(FULL, 1.6), kind="drawing",
        alt="A long strip of paper with the first eight prices of silicon: 8.15, 16.3, 33.5, 45.1, 167, 205, 247 and 304 electronvolts. "
            "Between them stand the steps 2.0, 2.1, 1.3, 3.7, 1.2, 1.2 and 1.2. A fence stands at 3.7, after the fourth price. At the end "
            "of the strip stands 4 outer electrons.")
def strip(c):
    page(c, FULL, 1.6)
    x0, w, y0, y1 = 0.25, 1.33, 1.1, 2.7
    end = x0 + 8 * w
    c.path([(x0, y0), (13.1, y0), (13.1, y1), (x0, y1)], closed=True, color="ink", width=0.9, fill=tint("#CA8A04", 0.88))
    for k, v in enumerate(SI):
        c.label((x0 + (k + 0.5) * w, y0 + 0.5), eV(v), pos="center", tick=True)
        if k:
            leap = k == K
            c.label((x0 + k * w, y1 - 0.38 if not leap else y1 + 0.35), f"{v / SI[k - 1]:.1f}", pos="center", size="footnotesize", tick=True,
                    color=WOOD if leap else "mutedtext")
    x = x0 + K * w
    c.segment((x, y0 - 0.25), (x, y1 + 0.1), color=WOOD, width=2.2)
    for y in (y0 + 0.35, y1 - 0.45):
        c.segment((x - 0.16, y), (x + 0.16, y), color=WOOD, width=1.6)
    c.text(((end + 13.1) / 2, y0 + 1.05), "4 outer", pos="center", size="footnotesize")
    c.text(((end + 13.1) / 2, y0 + 0.6), "electrons", pos="center", size="footnotesize")
    c.text((x0 + 0.05, 3.55), "small: each price divided by the one before", pos="right", gap=0, size="footnotesize", color="mutedtext")
    c.text((x + 0.35, 0.55), "the fence stands at the largest step", pos="right", gap=0, size="footnotesize", color=WOOD)
