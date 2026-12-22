"""F2, Chapter 9, fig:tlc-water-climbs-paper. Fibres of paper and the water between them."""

import math

from _f2_09 import EDGE, WATER, page, tint

from chb.figlib import WIDE, figure


def fibre(x, y0, y1, phase, amp, n=40):
    return [(x + amp * math.sin(phase + 1.1 * (y0 + (y1 - y0) * i / n)), y0 + (y1 - y0) * i / n) for i in range(n + 1)]


@figure("f2-09-water-climbs-paper", size=(WIDE, 2.5), kind="drawing",
        alt="Six thick fibres stand side by side. Water fills the gaps between them up to different heights, highest in the narrow gaps. In each gap the surface of the water is hollow, "
            "since the water climbs a little at both fibres.")
def water_climbs_paper(c):
    page(c, WIDE, 2.5)
    xs = (0.9, 2.3, 3.3, 4.7, 5.5, 6.9)
    phases = (0.2, 1.4, 0.7, 2.3, 1.6, 0.4)
    top = (2.6, 4.3, 2.9, 5.0, 3.0)
    r = 0.24
    lines = [fibre(x, 0.2, 6.1, ph, 0.16) for x, ph in zip(xs, phases, strict=True)]
    for a, b, t in zip(lines, lines[1:], top, strict=False):
        left = [q for q in a if q[1] <= t]
        right = [q for q in b if q[1] <= t]
        x0, x1 = left[-1][0] + r, right[-1][0] - r
        gap = x1 - x0
        bow = [(x0 + gap * i / 16, t + 0.5 * gap * (4 * (i / 16 - 0.5) ** 2) ** 1.2 - 0.12) for i in range(17)]
        c.path([*left, *bow, *reversed(right)], closed=True, color=None, fill=tint(WATER, 0.68))
        c.path(bow, color=WATER, width=1.1)
        m = (x0 + x1) / 2
        c.path([(m, t - 1.3), (m, t - 0.55)], color=WATER, width=1.0, arrow="->")
    for line in lines:
        c.path([(x - r, y) for x, y in line] + [(x + r, y) for x, y in reversed(line)], closed=True, fill="#EFE3C4", color=EDGE, width=0.8)
    for y, q, words in ((5.5, (lines[5][36][0] + r, 5.5), "fibre of the paper"), (3.6, None, "narrow gap:"), (3.15, None, "the water climbs high"), (1.2, (6.2, 1.2), "water")):
        if q:
            c.segment((7.75, y), q, color="muted", width=0.6)
        c.text((7.8, y), words, pos="right", gap=0, size="footnotesize")
