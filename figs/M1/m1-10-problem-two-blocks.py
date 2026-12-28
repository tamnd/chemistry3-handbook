"""M1, Chapter 10: problem two blocks."""

import math

from _m1_10 import ONE, TWO, graph, page, peak, words

from chb.figlib import FULL, figure


H = 2.2


@figure("m1-10-problem-two-blocks", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two graphs of the mass against the logarithm of the chain mass. Before: one peak at 20,000 g/mol. After: a large peak at 60,000 and a small hump at 20,000.")
def before_after(c):
    page(c, FULL, H)
    marks = (10000, 20000, 60000)
    for k, what in enumerate(("first block", "after the second monomer")):
        x0 = 0.7 + 6.6 * k
        f = graph(c, (3.8, 5.1), (0, 1.1), (x0, 1.2, x0 + 5.8, 4.4), tuple(math.log10(m) for m in marks), (), "mass of the chains in g/mol", "mass" if k == 0 else "", up=0.12, xl=tuple(f"{m:,}".replace(",", "{,}") for m in marks))
        if k == 0:
            f.curve(lambda x: peak(x, 20000, 1), 3.8, 5.1, color=TWO, width=1.9, n=260)
        else:
            f.curve(lambda x: peak(x, 60000, 0.95) + peak(x, 20000, 0.05), 3.8, 5.1, color=ONE, width=1.9, n=260)
        words(c, x0 + 2.9, 5.1, what)
