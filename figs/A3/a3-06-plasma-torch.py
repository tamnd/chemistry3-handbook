"""A3, Chapter 6, fig:flm-torch-fig. A plasma torch, cut open: three tubes, a coil, the flow of argon and the fog."""

from _a3 import ANALYTE, page, tint
from _a3_06 import STEEL, words

from chb.figlib import WIDE, figure

H = 3.4
X = 4.6


@figure("a3-06-plasma-torch", size=(WIDE, H), kind="apparatus",
        alt="Three tubes inside each other, cut open and open at the top. The turns of a coil lie on both sides of the outer tube near its end. A bright plasma stands in the opening. "
            "Blue points of the fog rise through the innermost tube into the middle of the plasma. Two arrows show argon that flows up along the outer wall.")
def torch(c):
    page(c, WIDE, H)
    side = [(0.25, 4.05), (1.05, 4.0), (1.3, 4.7), (1.15, 5.6), (0.7, 6.8), (0.25, 8.0)]
    c.path([(X + a, b) for a, b in side] + [(X - a, b) for a, b in reversed(side)] + [(X + side[0][0], side[0][1])], closed=True, smooth=True, fill=tint("#86198F", 0.75), color="#86198F", width=1.0)
    c.path([(X + 0.55 * a, 4.3 + 0.62 * (b - 4.05)) for a, b in side] + [(X - 0.55 * a, 4.3 + 0.62 * (b - 4.05)) for a, b in reversed(side)], closed=True, smooth=True, fill=tint("#86198F", 0.92), color=None)
    for r, top in ((1.6, 5.4), (1.15, 3.55), (0.22, 3.35)):
        for s in (-1, 1):
            c.segment((X + s * r, 0.8), (X + s * r, top), color=STEEL, width=2.2)
    for s in (-1, 1):
        for y in (4.15, 4.6, 5.05):
            c.circle((X + s * 1.92, y), 0.17, n=32, fill=tint("#B45309", 0.4), color="#B45309", width=1.0)
        c.arrow((X + s * 1.38, 1.4), (X + s * 1.38, 3.9), color="#0F6868", width=1.3)
    for k in range(17):
        c.circle((X + 0.09 * (-1) ** k * ((k * 0.62) % 1), 1.0 + 0.36 * k), 0.055, n=12, fill=ANALYTE, color=ANALYTE, width=0.4)
    words(c, X, 0.35, "fog of the sample", color=ANALYTE)
    words(c, 6.9, 7.3, "plasma", pos="right", color="#86198F")
    c.segment((6.8, 7.3), (X + 0.6, 6.9), color="#86198F", width=0.6)
    words(c, 6.9, 5.6, "coil", pos="right", color="#B45309")
    c.segment((6.8, 5.55), (X + 2.05, 5.15), color="#B45309", width=0.6)
    words(c, 6.9, 3.2, "argon along the wall", "keeps the quartz cool", pos="right", color="#0F6868")
    c.segment((6.8, 3.1), (X + 1.42, 2.7), color="#0F6868", width=0.6)
    words(c, 6.9, 1.6, "three tubes of quartz", pos="right", color="mutedtext")
    c.segment((6.8, 1.6), (X + 1.65, 1.6), color="muted", width=0.6)
