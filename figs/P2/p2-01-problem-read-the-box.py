"""P2, Chapter 1, fig:eqp-problem-read-the-box. A box before and after a reaction, for the reader to write the equation."""

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch

ALT = ("Two boxes. Before: four molecules of nitrogen monoxide and three of oxygen. After: four molecules of nitrogen "
       "dioxide and one of oxygen.")
BEFORE = {"NO": 4, "O2": 3}
AFTER = ch.react(BEFORE, {"NO": 2, "O2": 1}, {"NO2": 2})
assert AFTER == {"NO2": 4, "O2": 1}


@figure("p2-01-problem-read-the-box", size=(WIDE, 2.0), alt=ALT, kind="particles")
def problem_read_the_box(c):
    for x, words, contents, seed in ((0, "before", BEFORE, 4), (6.9, "after", AFTER, 6)):
        ch.fill(c, ch.box(c, x, 0, x + 5.2, 4.0), contents, r=0.34, seed=seed, gap=0.4)
        c.text((x + 2.6, 4.4), words)
    c.arrow((5.45, 2.0), (6.65, 2.0), width=1.2)
