"""P4, Chapter 1, fig:rat-error-rate-goes-up-when-less. 64 molecules of A with a half-life of one minute, at three moments."""

import random

from _p4_01 import FORMED, FULL, USED, page

from chb.figlib import figure

N = 64
ORDER = list(range(N))
random.Random(11).shuffle(ORDER)
DONE = [N - N // 2 ** m for m in range(4)]             # 0, 32, 48, 56
assert DONE == [0, 32, 48, 56]


@figure("p4-01-error-rate-goes-up-when-less", size=(FULL, 2.45), kind="particles",
        alt="Three boxes with 64 places after 1, 2 and 3 minutes. Rings are A, pale dots are P that was there before, and dark dots are P from "
            "the last minute. The rows below read: P in all 32, 48, 56, and new P in this minute 32, 16, 8.")
def less(c):
    page(c, FULL, 2.45)
    for m in (1, 2, 3):
        x0, y0 = 4.3 + 3.2 * (m - 1), 1.75
        c.path([(x0 - 0.12, y0 - 0.12), (x0 + 2.72, y0 - 0.12), (x0 + 2.72, y0 + 3.0 + 0.12), (x0 - 0.12, y0 + 3.12)], closed=True, width=0.8)
        for n, place in enumerate(ORDER):
            x, y = x0 + 0.17 + 0.323 * (place % 8), y0 + 0.17 + 0.38 * (place // 8)
            if n < DONE[m - 1]:
                c.circle((x, y), 0.115, n=30, color=FORMED, width=0.7, fill="#F1D3B8")
            elif n < DONE[m]:
                c.circle((x, y), 0.115, n=30, color=FORMED, width=0.7, fill=FORMED)
            else:
                c.circle((x, y), 0.115, n=30, color=USED, width=0.9, fill="white")
        c.text((x0 + 1.3, 5.35), ("after 1 min", "after 2 min", "after 3 min")[m - 1], pos="center")
        c.label((x0 + 1.3, 1.1), str(DONE[m]), pos="center", tick=True)
        c.label((x0 + 1.3, 0.45), str(DONE[m] - DONE[m - 1]), pos="center", color=FORMED, tick=True)
    for y, colour, fill, words in ((4.2, USED, "white", "A"), (3.6, FORMED, "#F1D3B8", "P from before"), (3.0, FORMED, FORMED, "P of this minute")):
        c.circle((0.2, y), 0.115, n=30, color=colour, width=0.9, fill=fill)
        (c.label if words == "A" else c.text)((0.5, y), "\\text{A}" if words == "A" else words, pos="right", gap=0)
    c.text((0.05, 1.1), "P in all", pos="right", gap=0)
    c.text((0.05, 0.45), "new in this minute", pos="right", gap=0, color=FORMED)
