"""F3, Chapter 7, fig:rep-mean-of-hidden-zeros. Ten simulated results near zero, and their mean when the negative ones are hidden."""

import random

from _f3_07 import GOOD, MEAN, RANGE, READ, mean

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TRUE, U = 0.3, 0.4
rng = random.Random("nothing-62")                 # the first game with three means close to the averages 0.30, 0.35 and 0.46
TEN = [round(rng.gauss(TRUE, U), 2) for _ in range(10)]
ZERO = [max(x, 0.0) for x in TEN]
LEFT = [x for x in TEN if x > 0]
assert len(LEFT) == 8 and [round(mean(v), 2) for v in (TEN, ZERO, LEFT)] == [0.31, 0.36, 0.45]


@figure("f3-07-mean-of-hidden-zeros", size=(FULL, 2.6), aspect="auto", panels=3, cols=3, kind="graph",
        alt="Three graphs of ten results between minus 0.4 and 1.0 milligrams per litre with the true content 0.3 as a line. With all ten "
            "the mean is 0.31. With the two negative results written as zero it is 0.36. Without them it is 0.45.")
def mean_of_hidden_zeros(cs):
    for i, (c, words, colour) in enumerate(((cs[0], "as found", GOOD), (cs[1], "written as zero", RANGE), (cs[2], "left out", MEAN))):
        f = ph.Frame(c, (0.2, 11.8), (-0.5, 1.12))
        f.axes("", "", xticks=[], yticks=[-0.5, 0, 0.5, 1.0], yticklabels=["−0.5", "0", "0.5", "1.0"], over=(0.1, 0.05), grid=False, xat=0)
        c.path([f(0.2, TRUE), f(11.8, TRUE)], color="ink", width=0.7)
        for k, x in enumerate(TEN, 1):
            hidden = x < 0
            if hidden and i == 1:
                c.point(f(k, 0), color=colour, r=2.4)
            if hidden and i > 0:
                c.point(f(k, x), color="muted", r=2.4, hollow=True)
            else:
                c.point(f(k, x), color=READ, r=2.4)
        m = mean((TEN, ZERO, LEFT)[i])
        c.path([f(0.2, m), f(11.8, m)], color=colour, width=1.6, dash="dashed")
        c.text(f(0.2, 1.3), words, pos="right", gap=0)
        c.text(f(11.8, -0.68), f"mean {m:.2f}", pos="left", gap=0, color=colour)
