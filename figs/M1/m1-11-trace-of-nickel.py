"""M1, Chapter 11, fig:tac-nickel. Three steps of a story from the lecture of Ziegler: a growth that stopped, a trace of metal in the flask, and the question that turned the trouble into a tool."""

from _m1_11 import GREY, ONE, RIGHT, WRONG, lines, page, panel, tint, turned, words
from chb.figlib import FULL, figure


@figure("m1-11-trace-of-nickel", size=(FULL, 2.9), aspect="auto", kind="story",
        alt="Three panels. Left: a long chain in grey dashes is expected, but only two linked beads came. Middle: a flask with one tiny red dot. Right: a grid of open circles with metals to try, one of them full.")
def trace_of_nickel(c):
    page(c, FULL, 2.9)
    for k, title in enumerate(("1. The growth stops", "2. A trace is found", "3. The question is turned")):
        panel(c, 0.1 + 4.45 * k, 0.15, 4.4 + 4.45 * k, 6.5, k=0.97)
        words(c, 0.2 + 4.45 * k, 6.95, title, pos="right")
    for j in range(8):
        c.circle((0.65 + 0.45 * j, 4.9), 0.13, fill="white", color=GREY, width=0.9)
    words(c, 2.25, 5.6, "what they wanted", colour=GREY)
    c.segment((1.95, 3.0), (2.5, 3.0), color="ink", width=1.4)
    for x in (1.95, 2.5):
        c.circle((x, 3.0), 0.17, fill=ONE, color=ONE, width=0.6)
    words(c, 2.25, 3.65, "what came")
    lines(c, 2.25, 1.6, ("two units,", "and the end"), colour=GREY)
    c.path([(6.25, 5.7), (6.25, 4.4), (5.35, 2.7), (5.55, 2.35), (7.85, 2.35), (8.05, 2.7), (7.15, 4.4), (7.15, 5.7)], color=GREY, width=1.4)
    c.path([(5.75, 3.4), (5.35, 2.7), (5.55, 2.35), (7.85, 2.35), (8.05, 2.7), (7.65, 3.4)], closed=True, fill=tint(ONE, 0.85), color=ONE, width=0.8)
    c.circle((6.95, 2.8), 0.07, fill=WRONG, color=WRONG, width=0.4)
    c.arrow((7.75, 4.55), (7.02, 2.95), color=WRONG, width=0.9)
    words(c, 7.85, 4.85, "nickel", colour=WRONG)
    lines(c, 6.7, 1.6, ("a tiny trace of it", "stopped the chain"), colour=GREY)
    for i in range(6):
        for j in range(4):
            hit = (i, j) == (1, 1)
            c.circle((9.65 + 0.62 * i, 5.75 - 0.62 * j), 0.2, fill=RIGHT if hit else "white", color=RIGHT if hit else GREY, width=1.0)
    lines(c, 11.2, 2.75, ("Which other metals do it?", "One after the other. One of", "them did the opposite: the", "chain grew and grew."), colour=GREY)
