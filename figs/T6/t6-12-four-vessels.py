"""T6, Chapter 12, Section 12.4. Four ways to bring a gas and a liquid together."""

from _t6 import GREY, LINE, TANK, page, rect, says, tint, words
from _t6_12 import bubble, crowd, liquid

from chb.figlib import FILL, FULL, MAIN, figure

H = 3.0


@figure("t6-12-four-vessels", size=(FULL, H), kind="apparatus",
        alt="Four vessels cut open. A stirred tank with a stirrer and bubbles in the liquid. A tall bubble column with bubbles that rise by themselves. A packed column with small rings, liquid that trickles down over them and gas that rises. A spray tower with drops that fall through a gas.")
def way(c):
    page(c, FULL, H)
    for x, name in ((1.75, "stirred tank"), (5.15, "bubble column"), (8.4, "packed column"), (11.7, "spray")):
        words(c, x, 7.25, name)
    c.segment((6.75, 0.9), (6.75, 7.4), color=GREY, width=0.8, dash="dashed")
    words(c, 3.4, 0.72, "The gas is in pieces.")
    words(c, 10.05, 0.72, "The liquid is in pieces.")
    # the stirred tank
    liquid(c, 0.45, 1.6, 3.05, 4.6, share=0.8)
    c.path([(0.45, 5.2), (0.45, 1.6), (3.05, 1.6), (3.05, 5.2)], color=LINE, width=1.8)
    c.segment((1.75, 6.4), (1.75, 2.35), color=LINE, width=1.8)
    for s in (-1, 1):
        rect(c, 1.75 + s * 0.12, 2.2, 1.75 + s * 0.7, 2.5, colour=LINE, width=0.9, fill=tint(GREY, 0.4))
    c.path([(1.45, 6.2), (1.63, 6.1), (1.87, 6.1), (2.05, 6.2)], color=LINE, width=1.0, arrow="->")
    for x, y, r in crowd([0.09] * 22, 0.5, 2.6, 1.6, 4.5, seed=3) + crowd([0.09] * 22, 1.9, 2.6, 3.0, 4.5, seed=8):
        bubble(c, x, y, r, width=0.7, shine=False)
    c.arrow((1.75, 1.1), (1.75, 1.95), color=GREY, width=1.6)
    # the bubble column
    liquid(c, 4.45, 1.6, 5.85, 6.1, share=0.8)
    c.path([(4.45, 6.6), (4.45, 1.6), (5.85, 1.6), (5.85, 6.6)], color=LINE, width=1.8)
    for x, y, r in crowd([0.16] * 14 + [0.11] * 26, 4.5, 1.75, 5.8, 6.0, seed=6):
        bubble(c, x, y, r, width=0.8, shine=False)
    c.arrow((5.15, 1.0), (5.15, 1.55), color=GREY, width=1.6)
    # the packed column
    c.path([(7.7, 1.6), (7.7, 6.6)], color=LINE, width=1.8)
    c.path([(9.1, 1.6), (9.1, 6.6)], color=LINE, width=1.8)
    for x, y, r in [(7.89 + 0.34 * i + 0.0, 2.3 + 0.35 * j, 0.165) for j in range(10) for i in range(4)]:
        c.circle((x, y), r, fill=tint(TANK, 0.6), color=TANK, width=1.6, layer=FILL)
        c.circle((x, y), 0.55 * r, fill="#ffffff", color=LINE, width=0.7, layer=MAIN)
    for x in (7.95, 8.25, 8.55, 8.85):
        c.segment((x, 6.35), (x, 5.95), color=TANK, width=1.3)
    c.segment((7.85, 6.4), (8.95, 6.4), color=TANK, width=2.4)
    c.arrow((8.15, 1.35), (8.15, 2.0), color=GREY, width=1.6)
    c.arrow((8.75, 2.0), (8.75, 1.35), color=TANK, width=1.6)
    # the spray
    c.path([(10.9, 1.6), (10.9, 6.6)], color=LINE, width=1.8)
    c.path([(12.5, 1.6), (12.5, 6.6)], color=LINE, width=1.8)
    c.polygon([(11.55, 6.55), (11.85, 6.55), (12.0, 6.15), (11.4, 6.15)], fill=tint(GREY, 0.4), color=LINE, width=0.9)
    for x, y, r in crowd([0.05] * 90, 11.0, 2.0, 12.4, 6.0, seed=12, gap=1.4):
        c.circle((x, y), r, fill=TANK, color=TANK, width=0.4, layer=MAIN)
    c.arrow((11.35, 1.35), (11.35, 2.0), color=GREY, width=1.6)
    c.arrow((12.05, 2.0), (12.05, 1.35), color=TANK, width=1.6)
    c.arrow((0.25, 0.2), (0.85, 0.2), color=GREY, width=1.6)
    words(c, 1.0, 0.2, "gas", pos="right")
    c.arrow((1.9, 0.2), (2.5, 0.2), color=TANK, width=1.6)
    words(c, 2.65, 0.2, "liquid", pos="right")
    says(c, 13.35, 0.2, "model drawings, not to scale")
