"""T2, Chapter 10, fig:abx-opening-tower-of-rings. A washing tower, cut open."""

from _t2 import BACK, FILL, GREY, MOLECULES, WATER, page, tint, words
from _t2_10 import heap, left, random, shell, shower, wet

from chb.figlib import FULL, figure


@figure("t2-10-opening-tower-of-rings", size=(FULL, 3.5), kind="apparatus",
        alt="A tall tower, cut open and filled with small wet rings. Water sprays down from the top and leaves at the bottom. Gas "
            "enters below with 40 percent of carbon dioxide and leaves at the top with 2 percent.")
def views(c):
    page(c, FULL, 3.5)
    rng = random.Random(4)
    x0, x1 = 5.1, 7.9
    shell(c, x0, 1.0, x1, 7.9)
    c.polygon([(x0 + 0.05, 1.15), (x1 - 0.05, 1.15), (x1 - 0.05, 1.65), (x0 + 0.05, 1.65)], fill=tint(WATER, 0.6), color=None, width=0.0, layer=BACK)
    c.segment((x0 + 0.05, 2.35), (x1 - 0.05, 2.35), color="ink", width=1.6, dash="dashed")
    heap(c, rng, x0 + 0.1, 2.45, x1 - 0.1, 6.65, r=0.29)
    shower(c, x0 + 0.35, x1, 7.25)
    c.segment((x1, 7.25), (9.1, 7.25), color=WATER, width=3.0)
    c.arrow((10.4, 7.25), (9.15, 7.25), color=WATER, width=1.6)
    words(c, 10.55, 7.25, "water in", pos="right", colour=WATER)
    c.path([(6.5, 1.0), (6.5, 0.55), (10.4, 0.55)], color=WATER, width=1.6, arrow="->")
    words(c, 10.55, 0.55, "water out", pos="right", colour=WATER)
    c.path([(2.9, 2.0), (x0, 2.0)], color=GREY, width=1.8, arrow="->")
    c.path([(6.5, 7.9), (6.5, 8.5), (3.4, 8.5)], color=GREY, width=1.8, arrow="->")
    for y, t, n in ((3.0, "40 %", "gas in"), (7.5, "2 %", "gas out")):
        c.circle((2.1, y), 0.62, color="ink", width=1.4, fill="#FFFFFF", layer=FILL)
        words(c, 2.1, y, t.replace("%", r"\%"), colour=MOLECULES)
    c.segment((2.72, 3.0), (3.6, 3.0), color="ink", width=0.8)
    c.segment((3.6, 3.0), (3.6, 2.05), color="ink", width=0.8)
    c.segment((2.72, 7.5), (4.2, 7.5), color="ink", width=0.8)
    c.segment((4.2, 7.5), (4.2, 8.45), color="ink", width=0.8)
    words(c, 2.75, 2.0, "gas in", pos="left", colour=GREY)
    words(c, 3.25, 8.5, "gas out", pos="left", colour=GREY)
    words(c, 2.1, 5.25, ["the share of", "carbon dioxide"], colour=MOLECULES)
    c.arrow((9.3, 4.6), (7.75, 4.6), color=GREY, width=0.7)
    words(c, 9.45, 4.6, ["wet rings,", "and gas between them"], pos="right")
