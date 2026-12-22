"""P2, Chapter 1, fig:eqp-problem-methane-box. Methane with too little oxygen, and an empty box for the reader."""

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch

ALT = "Two boxes. Before: three molecules of methane and four of oxygen. The box after the reaction is empty, with a question mark."
BEFORE = {"CH4": 3, "O2": 4}


@figure("p2-01-problem-methane-box", size=(WIDE, 2.0), alt=ALT, kind="particles")
def problem_methane_box(c):
    ch.fill(c, ch.box(c, 0, 0, 5.2, 4.0), BEFORE, r=0.32, seed=8, gap=0.35)
    ch.box(c, 6.9, 0, 12.1, 4.0)
    c.text((9.5, 2.0), "?")
    c.text((2.6, 4.4), "before")
    c.text((9.5, 4.4), "after")
    c.arrow((5.45, 2.0), (6.65, 2.0), width=1.2)
