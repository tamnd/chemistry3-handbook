"""A2, Chapter 4, fig:frg-opening. One piece of each broken vase was weighed: crosses over five weights, and nobody saw the vase."""

from _a2_04 import CLAY, FULL, GREY, ION, PAPER, figure, page, words

COUNT = {290: 15, 430: 27, 570: 45, 710: 3, 860: 10}      # invented for this page, 100 vases
SHARDS = (((0.3, 0.9), (1.0, 0.75), (1.25, 1.3), (0.55, 1.45)), ((1.5, 0.7), (2.3, 0.85), (1.95, 1.4), (1.6, 1.25)),
          ((0.75, 1.75), (1.45, 1.6), (1.6, 2.1), (1.1, 2.35)), ((2.55, 0.75), (3.2, 0.7), (3.35, 1.2), (2.8, 1.35)),
          ((2.0, 1.65), (2.7, 1.6), (2.6, 2.1), (2.2, 2.2)))

COLOURS = "real"


@figure("a2-04-opening-vase", size=(FULL, 3.0), aspect="auto", kind="story",
        alt="At the left a shelf hangs askew over a heap of shards. In the middle a list: over the weights 290, 430, 570, 710 and 860 "
            "grams stand piles of crosses, one for each vase, with 15, 27, 45, 3 and 10 crosses. At the right an empty dashed frame "
            "with a question mark stands for the vase that nobody saw.")
def opening(c):
    page(c, FULL, 3.0)
    c.polygon([(0.25, 5.3), (3.35, 4.35), (3.42, 4.57), (0.32, 5.52)], color="#78350F", width=0.9, fill="#A16207")
    for x, y in ((0.75, 5.27), (2.9, 4.6)):
        c.segment((x, y), (x, y + 0.75), color=GREY, width=1.0)
    for pts in SHARDS:
        c.polygon(pts, color="#78350F", width=0.9, fill=CLAY)
    c.segment((0.1, 0.6), (3.5, 0.6), color="ink", width=0.8)
    words(c, 1.8, 0.25, "one piece of each")
    words(c, 1.8, 6.9, "the shelf")
    c.rounded_rect(3.95, 0.1, 10.85, 7.15, 0.12, color=GREY, width=0.8, fill=PAPER)
    words(c, 7.4, 6.8, "the list")
    at = lambda g: 4.75 + (g - 290) / 570 * 5.35
    c.segment((4.1, 1.35), (10.7, 1.35), color="ink", width=0.7)
    for g, n in COUNT.items():
        for k in range(n):
            x, y, r = at(g) + 0.22 * (k % 5 - 2), 1.62 + 0.5 * (k // 5), 0.085
            c.segment((x - r, y - r), (x + r, y + r), color=ION, width=1.2)
            c.segment((x - r, y + r), (x + r, y - r), color=ION, width=1.2)
        c.tick((at(g), 1.35), (0, 1), length=5)
        words(c, at(g), 0.98, f"{g} g")
    words(c, 7.4, 0.45, "weight of the piece")
    c.rounded_rect(11.35, 1.35, 13.25, 6.0, 0.3, color=GREY, width=1.2, dash="dashed")
    words(c, 12.3, 3.7, "?", size="LARGE")
    words(c, 12.3, 0.98, "860 g")
    words(c, 12.3, 0.45, "the whole vase")
