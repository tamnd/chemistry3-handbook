"""O1, Chapter 8, fig:sub-check-way. Three sets of made-up data for the check questions: the constant against the partner, and the product."""

from _o1_08 import IN, page, tint, words

from chb.figlib import FULL, figure

SETS = (("A", (3.0, 3.1, 2.9, 3.0), "56 of 100 molecules turned"), ("B", (0.0, 1.0, 2.1, 3.0), "100 of 100 molecules turned"), ("C", (1.0, 1.7, 2.3, 3.0), "85 of 100 molecules turned"))


@figure("o1-08-check-which-way", size=(FULL, 2.3), kind="graph",
        alt="Three small graphs of the constant against the amount of the partner from 0 to 0.3 mol/L. A: four points at the same height, 3. B: a line from 0 to 3. C: a line from 1 to 3. "
            "Below: in A 56 of 100 molecules of the product are turned, in B 100, in C 85.")
def check_which_way(c):
    page(c, FULL, 2.3)
    for i, (letter, ks, say) in enumerate(SETS):
        x0, y0 = 0.95 + 4.4 * i, 1.75
        X, Y = lambda n, x0=x0: x0 + 1.0 * n, lambda k: y0 + 0.85 * k
        c.segment((x0, y0), (x0 + 3.3, y0), color="ink", width=0.8)
        c.segment((x0, y0), (x0, y0 + 3.2), color="ink", width=0.8)
        for n in range(4):
            c.segment((X(n), y0), (X(n), y0 - 0.08), color="ink", width=0.7)
            c.text((X(n), y0 - 0.35), ("0", "0.1", "0.2", "0.3")[n])
            c.segment((x0, Y(n)), (x0 - 0.08, Y(n)), color="ink", width=0.7)
            c.text((x0 - 0.15, Y(n)), "$%d$" % n, pos="left")
        c.path([(X(0), Y(ks[0])), (X(3), Y(ks[3]))], color=tint(IN, 0.5), width=1.0)
        for n, k in enumerate(ks):
            c.circle((X(n), Y(k)), 0.1, fill=IN, color=None)
        words(c, x0 + 1.5, 5.4, letter)
        words(c, x0 + 1.5, 0.9, "partner in mol/L", "mutedtext")
        words(c, x0 + 1.5, 0.35, say)
