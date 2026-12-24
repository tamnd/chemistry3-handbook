"""F5, Chapter 10, for a question: the scatter of an answer against the number of trials."""

import math

from _f5_10 import CHOSEN, Frame, page

from chb.figlib import WIDE, figure


@figure("f5-10-check-trials", size=(WIDE, 2.4), kind="graph",
        alt="A falling curve of the scatter against the number of trials, on a grid. One dot is marked, at 100 trials and 0.4. The curve goes on to the right "
            "to 2000 trials without a mark.")
def trials(c):
    page(c, WIDE, 2.4)
    f = Frame(c, (0.95, 1.05, 10.5, 5.4), (0, 2000), (0, 0.6), range(0, 2001, 400), (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6), xlabel="trials", ylabel="scatter", grid=True,
              ynames=("0", "0.1", "0.2", "0.3", "0.4", "0.5", "0.6"))
    assert 4 / math.sqrt(1600) == 0.1
    f.function(lambda n: 4 / math.sqrt(n), 45, 2000, n=300, color=CHOSEN, width=1.8)
    c.circle(f(100, 0.4), 0.1, n=20, color=CHOSEN, width=0.8, fill=CHOSEN)
