"""M3, Chapter 12, problems. A pile that is bent, once loose and once joined."""

# names
import math

from _m3 import GREY, POLYMER, page, rect, says, words

from chb.figlib import FILL, FULL, MAIN, figure, tint
# end

H = 2.7


@figure("m3-12-problem-sliding-sheets", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two piles of six sheets, each held at its left end and bent down in the same curve. In the loose pile the sheets have slid on each other, and their free ends form a slope. In the joined pile the free ends still form one straight line across the pile.")
def sliding(c):
    page(c, FULL, H)
    n, t, R, L = 6, 0.22, 4.3, 5.3
    for x, loose in ((1.5, True), (8.0, False)):
        cx, cy = x, 4.85 - R
        for i in range(n):
            r = R + t * i
            turn = L / r if loose else L / (R + t * n / 2)
            arc = lambda q, turn=turn: [(cx + q * math.sin(turn * k / 40), cy + q * math.cos(turn * k / 40)) for k in range(41)]
            c.path(arc(r) + arc(r + t - (0.03 if loose else 0.0))[::-1], closed=True, color=POLYMER, width=0.9, fill=tint(POLYMER, 0.72 if i % 2 else 0.5), layer=FILL)
        rect(c, x - 0.75, 4.55, x, 4.85 + n * t + 0.3, colour=GREY, width=1.1, fill=tint(GREY, 0.6), layer=MAIN)
        words(c, x + 2.0, 6.4, r"\textbf{loose}" if loose else r"\textbf{joined}")
    words(c, 1.1, 4.1, "held", colour="mutedtext")
    words(c, 7.6, 4.1, "held", colour="mutedtext")
    says(c, 13.35, 0.3, "drawn from the lengths of the sheets")
