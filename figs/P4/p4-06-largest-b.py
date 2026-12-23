"""P4, Chapter 6, fig:nev-largest-b. The most of B against the ratio of the constants, and 1/r."""

from _p4_06 import GREY, HIDDEN, WIDE, frame, lg, page, top

from chb.figlib import figure


@figure("p4-06-largest-b", size=(WIDE, 2.7), kind="graph",
        alt="The most of B in percent of the start against the ratio of the constants, both axes logarithmic. The curve falls from 25 percent at the "
            "ratio 2 to 0.95 percent at 100. A broken line for one over the ratio lies above it and comes closer: 10 against 7.7 at the ratio 10.")
def largest(c):
    page(c, WIDE, 2.7)
    f = frame(c, (0, 3), (-1, 2), (1.35, 0.9, 9.2, 6.0))
    f.axes("k_2/k_1", "\\text{most of B}", "", "\\%", xticks=range(4), xticklabels=["1", "10", "100", "1000"], yticks=range(-1, 3),
           yticklabels=["0.1", "1", "10", "100"], over=0.3)
    f.curve(lambda u: lg(100 * top(10 ** u)), 0.0005, 3, color=HIDDEN)
    c.path([f(0, 2), f(3, -1)], color=GREY, width=0.8, dash="dashed")
    for r, words, pos in ((2, "25", "below left"), (10, "7.7", "below left"), (100, "0.95", "below left")):
        c.point(f(lg(r), lg(100 * top(r))), color=HIDDEN, r=2.3)
        c.label(f(lg(r), lg(100 * top(r))), words, pos=pos, gap=4, color=HIDDEN, tick=True)
    c.label(f(0.9, 1.1), "1/r", pos="above right", gap=4, color=GREY)
