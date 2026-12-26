"""M1, Chapter 9, fig:cop-check-is-it-different. Two measurements of each pair, as crosses with their 95 percent ranges, from the table of Gupta and others 2025."""

from _m1_09 import GREY, ONE, TWO, dot, graph, page, words
from chb.figlib import FULL, figure


def crosshair(c, f, x, dx, y, dy, kind, colour):
    c.segment(f(x - dx, y), f(x + dx, y), color=colour, width=1.5)
    c.segment(f(x, y - dy), f(x, y + dy), color=colour, width=1.5)
    dot(c, f(x, y), kind, colour)


@figure("m1-09-check-is-it-different", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Two graphs with one ratio to the right and the other upwards, each with two crosses for two measurements. Left, with butyl acrylate, the crosses overlap. Right, with methyl methacrylate, they are far from each other.")
def check_is_it_different(c):
    page(c, FULL, 3.1)
    for x0, wide, ticks, title, new, old in ((1.5, 1.0, [0, 0.5, 1.0], "pair 1: with butyl acrylate", (0.68, 0.11, 0.68, 0.14), (0.59, 0.03, 0.76, 0.08)), (8.3, 4.5, [0, 1, 2, 3, 4], "pair 2: with methyl methacrylate", (3.53, 0.55, 0.38, 0.10), (1.33, 0.09, 0.71, 0.11))):
        f = graph(c, (0, wide), (0, 1), (x0, 2.1, x0 + 4.7, 6.0), ticks, [0, 0.5, 1], "ratio of the other monomer", "ratio of the itaconate")
        crosshair(c, f, *new, "circle", ONE)
        crosshair(c, f, *old, "square", TWO)
        words(c, x0 - 0.1, 7.35, title, pos="right", colour=GREY)
    dot(c, (3.0, 0.5), colour=ONE)
    words(c, 3.3, 0.5, "70 °C, 2025", pos="right", colour=ONE)
    dot(c, (7.6, 0.5), "square", TWO)
    words(c, 7.9, 0.5, "50 °C, an earlier work", pos="right", colour=TWO)
