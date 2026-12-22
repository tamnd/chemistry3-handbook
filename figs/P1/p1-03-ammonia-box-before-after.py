"""P1, Chapter 3, fig:lim-ammonia-box. Four nitrogen and six hydrogen molecules, before and after."""

from _p1_03 import AMMONIA

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"

BEFORE = {"N2": 4, "H2": 6}
AFTER = ch.react(BEFORE, *AMMONIA)
assert AFTER == {"N2": 2, "NH3": 4}

ALT = ("Two boxes. Before: four molecules of nitrogen and six of hydrogen. After: two molecules of nitrogen and four of "
       "ammonia, and no hydrogen.")


@figure("p1-03-ammonia-box-before-after", size=(FULL, 2.0), panels=2, alt=ALT, kind="particles")
def ammonia_box(a, b):
    for c, contents, words, seed in ((a, BEFORE, "before", 4), (b, AFTER, "after", 9)):
        ch.fill(c, ch.box(c, 0, 0, 10, 5.4), contents, r=0.5, seed=seed)
        c.caption = words + ": " + " and ".join(f"{n} ${ch.tex(s)}$" for s, n in contents.items())
