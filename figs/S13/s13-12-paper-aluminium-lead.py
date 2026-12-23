"""S13, Chapter 12, fig:dec-paper-aluminium-lead. Which wall stops which radiation."""

from _s13 import electron, page
from _s13_12 import ALPHA, BETA, GAMMA, alpha, ray, tint

from chb.figlib import FULL, figure

PAPER, METAL, LEAD = 5.0, 7.5, 10.2


@figure("s13-12-paper-aluminium-lead", size=(FULL, 2.4), kind="drawing",
        alt="Three rays go from the left to the right, towards three walls: a sheet of paper, a thin layer of aluminium and a thick "
            "wall of lead. The alpha particle ends at the paper. The beta particle goes through the paper and ends in the aluminium. "
            "The gamma ray goes through the paper and the aluminium and ends in the lead.")
def walls(c):
    page(c, FULL, 2.4)
    lo, hi = 0.6, 4.9
    for x, w, colour, words in ((PAPER, 0.08, "#D6D3D1", "paper"), (METAL, 0.32, "#CBD5E1", "aluminium"), (LEAD, 1.5, "#64748B", "lead")):
        c.path([(x, lo), (x + w, lo), (x + w, hi), (x, hi)], closed=True, color="ink", width=0.7, fill=colour)
        c.text((x + w / 2, hi + 0.35), words)
    ys = 4.1, 2.75, 1.4
    alpha(c, 2.6, ys[0], 0.13)
    c.arrow((2.95, ys[0]), (PAPER - 0.04, ys[0]), color=ALPHA, width=1.5)
    electron(c, 2.6, ys[1], 0.15)
    c.arrow((2.95, ys[1]), (METAL + 0.2, ys[1]), color=BETA, width=1.5)
    ray(c, (2.6, ys[2]), (LEAD + 1.0, ys[2]), GAMMA, waves=22)
    for y, words, colour in zip(ys, ("alpha", "beta", "gamma"), (ALPHA, BETA, GAMMA), strict=True):
        c.text((1.3, y), words, color=colour)
        c.circle((0.45, y), 0.1, color="ink", fill=tint("#CA8A04", 0.3), width=0.6)
