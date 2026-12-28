"""T4, Chapter 8: the limit for a use on fields and what was measured in the heaps"""

from _t4_08 import bars, graph, GYPSUM_INK, page, RIGHT, says, tint, words, WRONG

from chb.figlib import FULL, figure

H = 2.1


@figure("t4-08-limit-and-heap", size=(FULL, H), aspect="auto", kind="graph",
        alt="One axis with becquerels of radium in each gram of gypsum, from 0 to 1.4. A line at 0.37: the limit for fields. A bar from 0.4 to 1.3: the heaps of the United States. The whole bar lies to the right of the limit.")
def f(c):
    page(c, FULL, H)
    f = graph(c, (0, 1.4), (0, 2), (0.9, 1.75, 12.7, 4.4), (0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4), (), "radium in one gram of gypsum, Bq", "")
    c.polygon([f(0, 0), f(0.37, 0), f(0.37, 2), f(0, 2)], fill=tint(RIGHT, 0.88), color=None)
    bars(c, f, 0.4, 1.3, 0.55, 1.35, GYPSUM_INK)
    words(c, f(0.85, 0)[0], f(0, 0.95)[1], "measured in heaps of the United States: 0.4 to 1.3")
    c.segment(f(0.37, 0), f(0.37, 2.15), color=WRONG, width=2.0)
    words(c, f(0.37, 0)[0], f(0, 2.4)[1], "limit: 0.37", colour=WRONG)
    words(c, f(0.185, 0)[0], f(0, 1.65)[1], ["may go", "onto a field"], colour=RIGHT)
    says(c, 13.3, 0.35, "measured")
