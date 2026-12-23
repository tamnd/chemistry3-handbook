"""E1, Chapter 10, fig:glu-lab-paper-bridge. The test of a pair of strips with coins in a bag."""

from _e1_10 import GLUE, GLUE_EDGE, PAPER, WOOD, area, bag, page, words

from chb.figlib import FULL, MAIN, figure


@figure("e1-10-lab-paper-bridge", size=(FULL, 3.3), kind="apparatus",
        alt="Left: a strip of paper lies on a table under a heavy book, goes over the edge and hangs down. Its end is glued to the end of a second strip, and the joint stands out to the side. On the second "
            "strip a paper bag with coins hangs from two clips, a hand's breadth above a folded towel. Right: the joint enlarged, yellow glue between two strips, with an arrow up on one free end and an arrow down on the other.")
def bridge(c):
    page(c, FULL, 3.3)
    area(c, [(0.1, 6.3), (3.6, 6.3), (3.6, 5.95), (0.1, 5.95)], WOOD, "ink", 1.0)
    area(c, [(0.5, 3.0), (0.85, 3.0), (0.85, 5.95), (0.5, 5.95)], WOOD, "ink", 0.8)
    c.path([(0.7, 6.37), (3.6, 6.37), (3.76, 6.2), (3.76, 4.7)], color="#A16207", width=2.4)
    area(c, [(0.75, 6.45), (2.95, 6.45), (2.95, 7.1), (0.75, 7.1)], "#BFDBFE", "ink", 1.0, MAIN)
    c.segment((0.85, 6.56), (2.95, 6.56), color="muted", width=0.6)
    words(c, 1.85, 6.82, "book")
    c.path([(3.76, 4.75), (3.8, 4.63), (4.7, 4.63)], color="#A16207", width=2.4)
    c.segment((3.88, 4.55), (4.7, 4.55), color=GLUE_EDGE, width=2.6)
    c.path([(4.7, 4.47), (3.8, 4.47), (3.76, 4.35), (3.76, 3.4)], color="#A16207", width=2.4)
    words(c, 4.85, 4.55, "the joint", pos="right", gap=0)
    bag(c, 3.76, 2.15, 1.5, 1.1, 6)
    for s in (-1, 1):
        c.rounded_rect(3.76 + 0.17 * s - 0.07, 3.05, 3.76 + 0.17 * s + 0.07, 3.6, 0.06, color="#4B5563", width=1.2)
    words(c, 4.65, 3.3, "two clips", pos="right", gap=0)
    words(c, 3.76, 2.6, "coins")
    c.segment((0.1, 0.55), (7.2, 0.55), color="ink", width=1.2)
    for y in (0.6, 0.82):
        c.rounded_rect(2.6, y, 4.95, y + 0.2, 0.09, color="#0369A1", width=0.9, fill="#BAE6FD")
    words(c, 5.1, 0.85, "a towel", pos="right", gap=0)
    for y in (1.08, 2.12):
        c.arrow((5.35, 1.6), (5.35, y), color="muted", width=0.9)
    words(c, 5.55, 1.62, "a hand's breadth", pos="right", gap=0)
    c.rounded_rect(8.4, 1.5, 13.44, 6.9, 0.15, color="muted", width=0.8)
    words(c, 10.92, 6.5, "the joint, larger")
    x, y = 9.7, 4.0
    for s in (1, -1):
        way = [(12.7, y + 0.17 * s), (x + 0.35, y + 0.17 * s), (x + 0.1, y + 0.28 * s), (x, y + 0.55 * s), (x, y + 1.35 * s)]
        c.path(way, color="ink", width=6.4)
        c.path(way, color=PAPER, width=4.8)
        c.arrow((x, y + 1.4 * s), (x, y + 2.1 * s), color="ink", width=1.6)
    area(c, [(x + 0.42, y - 0.07), (12.7, y - 0.07), (12.7, y + 0.07), (x + 0.42, y + 0.07)], GLUE, GLUE_EDGE, 0.8, MAIN)
    words(c, 11.7, 4.75, "2 cm of glue")
    words(c, 11.7, 2.7, ["it opens here,", "from this end"])
    c.arrow((10.85, 3.05), (x + 0.5, y - 0.28), color="muted", width=0.9)
