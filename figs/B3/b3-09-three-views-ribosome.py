"""B3, Chapter 9, fig:rbs-three-views. Grains in a cell, one machine on its message, and a line of numbers."""

import random

from _b3 import EDGE, GREY, page, tint
from _b3_01 import lines, panel, words
from _b3_09 import ONE, TWO, small
from chb.figlib import FULL, figure


@figure("b3-09-three-views-ribosome", size=(FULL, 2.55), aspect="auto", kind="three-views",
        alt="Three panels. A piece of a cell with many dark grains and some lines. A ribosome with two transfer RNAs, a message and a short chain. A small calculation: 110 amino acids divided by 20 in a second is 5.5 seconds.")
def three_views(c):
    page(c, FULL, 2.55)
    for k, title in enumerate(("in the electron microscope", "the molecule", "on paper")):
        panel(c, 0.1 + 4.5 * k, 0.15, 4.45 + 4.5 * k, 6.33, GREY, 0.97)
        words(c, 2.28 + 4.5 * k, 5.95, title)
    c.rounded_rect(0.45, 1.75, 4.1, 5.55, 0.1, fill="#E5E7EB", color=EDGE, width=0.9)
    pick = random.Random(9)
    for j in range(3):
        y = 2.35 + 1.25 * j
        c.path([(0.55 + 0.32 * k, y + 0.09 * pick.uniform(-1, 1)) for k in range(12)], color="#9CA3AF", width=3.0, smooth=True)
        for k in range(11):
            for d in (-0.19, 0.19):
                c.circle((0.65 + 0.32 * k + pick.uniform(-0.05, 0.05), y + d + pick.uniform(-0.04, 0.04)), 0.07, fill="#374151", color=None)
    for _ in range(26):
        c.circle((pick.uniform(0.6, 3.95), 1.95 + pick.choice((0, 1.07, 2.32)) + pick.uniform(-0.05, 0.16) + 0.95 * (pick.random() < 0)), 0.07, fill="#374151", color=None)
    lines(c, 2.28, 1.25, ("dark grains of about", "20 nm, by the thousand"))
    small(c, 6.78, 2.75, 0.68, {"P": ONE, "A": TWO}, [GREY, ONE, TWO], chains=[("P", [ONE, GREY, GREY]), ("A", [TWO])])
    lines(c, 6.78, 1.25, ("two halves, a message", "and transfer RNAs"))
    for k, t in enumerate(("110 amino acids", "20 in a second")):
        words(c, 11.28, 4.9 - 0.55 * k, t)
    c.segment((9.9, 3.98), (12.65, 3.98), color=EDGE, width=0.9)
    words(c, 11.28, 3.5, "$110 / 20 = 5.5\\ \\mathrm{s}$")
    lines(c, 11.28, 1.25, ("the time for one chain", "of the insulin gene"))
    _ = tint
